#!/usr/bin/env python3
"""Static checks for the shrincs-review skill (stdlib only).

1. Relative markdown links in SKILL.md, README.md, EVAL.md and references/*.md resolve.
2. EVAL.md '## Scenario N' headings are numbered 1..N consecutively.
3. SKILL.md core stays within its size budget (warn at +10%, fail at +25% words).
4. Protocol sections cited in SKILL.md and references/*.md exist in the protocol
   text the skill targets (skipped with a warning if it cannot be fetched).

Exit code 1 if any check fails.
"""
import json
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINK_FILES = ["SKILL.md", "README.md", "EVAL.md"] + sorted(
    str(p.relative_to(ROOT)) for p in (ROOT / "references").glob("*.md")
)
CITE_FILES = ["SKILL.md"] + [f for f in LINK_FILES if f.startswith("references/")]
API = "https://shrincs.review/api/v1/protocol/"

# Size budget for the SKILL.md core, in words (whole file, as `wc -w`).
# The core is loaded into every agent's context on every run, so it must not
# grow unnoticed. New rules should replace old ones: when adding a rule, drop,
# merge or move to references/ something of similar size. Only raise this
# baseline deliberately, in a PR that explains why the extra context is worth it.
CORE_WORD_BUDGET = 1322
CORE_WARN_RATIO = 1.10
CORE_FAIL_RATIO = 1.25

errors = []


def fail(msg):
    errors.append(msg)
    print(f"ERROR: {msg}")


def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


def strip_fences(text):
    """Blank out fenced code blocks, keeping line numbers."""
    out, fenced = [], False
    for line in text.split("\n"):
        if line.lstrip().startswith("```"):
            fenced = not fenced
            out.append("")
        else:
            out.append("" if fenced else line)
    return out


# --- 1. relative links -------------------------------------------------------
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")


def check_links():
    for rel in LINK_FILES:
        base = (ROOT / rel).parent
        for n, line in enumerate(strip_fences(read(rel)), 1):
            for target in LINK_RE.findall(line):
                if re.match(r"^([a-z][a-z0-9+.-]*:|#|//)", target, re.I):
                    continue
                path = target.split("#", 1)[0].split("?", 1)[0]
                if path and not (base / path).exists():
                    fail(f"{rel}:{n}: link target '{target}' does not exist")


# --- 2. EVAL scenario numbering ----------------------------------------------
def check_scenarios():
    nums = [int(m.group(1)) for m in re.finditer(r"^## Scenario (\d+)\b", read("EVAL.md"), re.M)]
    if not nums:
        fail("EVAL.md: no '## Scenario N' headings found")
        return
    expected = list(range(1, len(nums) + 1))
    if nums != expected:
        fail(f"EVAL.md: scenario headings are {nums}, expected consecutive {expected}")


# --- 3. size budget ----------------------------------------------------------
def check_size():
    words = len(read("SKILL.md").split())
    warn_at = int(CORE_WORD_BUDGET * CORE_WARN_RATIO)
    fail_at = int(CORE_WORD_BUDGET * CORE_FAIL_RATIO)
    if words > fail_at:
        fail(f"SKILL.md has {words} words, over the hard limit {fail_at} "
             f"(budget {CORE_WORD_BUDGET} +25%); replace old rules instead of adding, or move text to references/")
    elif words > warn_at:
        print(f"WARNING: SKILL.md has {words} words, over {warn_at} (budget {CORE_WORD_BUDGET} +10%); "
              "new rules should replace old ones.")
    else:
        print(f"SKILL.md size OK: {words} words (budget {CORE_WORD_BUDGET}, warn at {warn_at}, fail at {fail_at}).")


# --- 4. protocol citations ---------------------------------------------------
def front_matter_protocol():
    m = re.search(r"^protocol:\s*['\"]?([0-9][0-9.]*)['\"]?\s*$", read("SKILL.md"), re.M)
    return m.group(1) if m else None


def fetch_protocol(version):
    req = urllib.request.Request(API + version, headers={"User-Agent": "shrincs-review-skill-checks"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)["text"]


def parse_sections(text):
    nums, ids, letters, subnums = set(), set(), {}, {}
    current = None
    current_letter = None
    for line in text.split("\n"):
        m = re.match(r"^(\d+(?:\.\d+)+) ([a-z])(?:\s+[A-Z]|$)", line)
        if m:
            current = m.group(1)
            current_letter = m.group(2)
            nums.add(current)
            letters.setdefault(current, set()).add(current_letter)
            continue
        m = re.match(r"^\s*(\d+(?:\.\d+)+)\s", line)
        if m:
            current = m.group(1)
            current_letter = None
            nums.add(current)
            continue
        m = re.match(r"^\s*([AF]\d+)\.", line)
        if m:
            ids.add(m.group(1))
            continue
        m = re.match(r"^\s+([a-z])\.\s", line)
        if m and current:
            current_letter = m.group(1)
            letters.setdefault(current, set()).add(current_letter)
            continue
        m = re.match(r"^\s+(\d+)\.\s+[A-Z]", line)
        if m and current and current_letter:
            subnums.setdefault((current, current_letter), set()).add(m.group(1))
    return nums, ids, letters, subnums


CITE_PATTERNS = [
    ("num", re.compile(r"\bprotocol (\d+(?:\.\d+)+)(?!\.\d)")),
    ("num", re.compile(r"§ ?(\d+(?:\.\d+)+)")),
    ("num", re.compile(r"\((\d+\.\d+)\)")),
    ("id", re.compile(r"(?<![\w.])([AF]\d+)(?![\w.]*\d)\b")),
    ("letter", re.compile(r"(?<![\w.])(\d+\.\d+) ([a-z])\b(?![-'])")),
    ("subnum", re.compile(r"(?<![\w.])(\d+\.\d+) ([a-z]) (\d+)\b")),
]


def check_citations():
    version = front_matter_protocol()
    if not version:
        print("WARNING: no protocol: field in SKILL.md front matter; skipping citation check.")
        return
    try:
        text = fetch_protocol(version)
    except Exception as e:  # network, HTTP, JSON
        print(f"WARNING: could not fetch protocol {version} ({e}); skipping citation check.")
        return
    nums, ids, letters, subnums = parse_sections(text)
    if not nums or not ids:
        print("WARNING: protocol text had no recognisable sections; skipping citation check.")
        return
    for rel in CITE_FILES:
        for n, line in enumerate(strip_fences(read(rel)), 1):
            if line.startswith("protocol:") or line.startswith("version:"):
                continue
            for kind, rx in CITE_PATTERNS:
                for m in rx.finditer(line):
                    ref = m.group(1)
                    if kind == "num" and ref not in nums:
                        fail(f"{rel}:{n}: cites protocol section {ref}, not found in protocol {version}")
                    elif kind == "id" and ref not in ids:
                        fail(f"{rel}:{n}: cites protocol item {ref}, not found in protocol {version}")
                    elif kind == "letter":
                        if ref not in nums:
                            fail(f"{rel}:{n}: cites protocol section {ref} (item {m.group(2)}), section not found in protocol {version}")
                        elif ref in letters and m.group(2) not in letters[ref]:
                            fail(f"{rel}:{n}: cites item {ref} {m.group(2)}, but section {ref} has items {sorted(letters[ref])}")
                    elif kind == "subnum":
                        key = (ref, m.group(2))
                        if key in subnums and m.group(3) not in subnums[key]:
                            fail(f"{rel}:{n}: cites item {ref} {m.group(2)} {m.group(3)}, but {ref} {m.group(2)} has items {sorted(subnums[key])}")
    print(f"Checked protocol citations against protocol {version} "
          f"({len(nums)} sections, {len(ids)} A/F items).")


def main():
    check_links()
    check_scenarios()
    check_size()
    check_citations()
    if errors:
        print(f"\n{len(errors)} problem(s) found.")
        return 1
    print("All skill checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
