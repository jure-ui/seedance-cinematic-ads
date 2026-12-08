#!/usr/bin/env python3
"""Mechanical checks for a reply written with the Udonis creative mentor skill.

Usage:
  python3 check_review.py reply.txt
  python3 check_review.py reply.txt --source original_scripts.txt

FAIL = must fix before sending.  WARN = a human (or the AI) must look at it.
Exit code 1 if anything fails.

It checks only what a machine can check: format, rule IDs, the bonus rule,
hedge words, "click", em dashes, invented numbers, lazy batches. Whether the
hook is good is still a human call (see tests/README.md).
"""
import pathlib
import re
import statistics
import sys

HERE = pathlib.Path(__file__).resolve().parent
ID_RE = r"\b([CHSPETVGM]\d{1,2})\b"
HEDGES = ["may", "might", "could", "possibly", "potentially", "perhaps",
          "up to", "can be", "can come", "as little as", "as much as",
          "typically", "usually", "often", "sometimes", "generally",
          "in some cases", "in most cases"]
REQUIRED = ["VERDICT:", "OLD HOOK:", "NEW HOOK", "ALT HOOKS", "FIXES", "WHY:"]
FIELD_RE = r"(?m)^(VERDICT:|OLD HOOK:|NEW HOOK|ALT HOOKS|FIXES|WHY:|REWRITE)"


def known_ids():
    ids = set()
    for folder in (HERE.parent / "knowledge", HERE.parent / "references"):
        if folder.is_dir():
            for f in folder.glob("*.md"):
                ids |= set(re.findall(r"(?m)^\*\*([A-Z]\d{1,2}) · ", f.read_text(encoding="utf-8")))
    skill = HERE.parent / "SKILL.md"
    if not ids and skill.exists():
        ids |= set(re.findall(r"(?m)^- ([A-Z]\d{1,2}) · ", skill.read_text(encoding="utf-8")))
    return ids


def section(block, label):
    """Text of one field: from its label to the next field label."""
    m = re.search(rf"(?m)^{re.escape(label)}", block)
    if not m:
        return None
    rest = block[m.end():]
    nxt = re.search(FIELD_RE, rest)
    return rest[: nxt.start()] if nxt else rest


def copy_lines(text):
    """Lines that are new ad copy (what the viewer hears or reads)."""
    out = []
    for line in text.splitlines():
        s = line.strip()
        if re.match(r"^(VO:|TEXT:|NEW:|\d\))", s):
            out.append(re.sub(r"\([^)]*\b[CHSPETVGM]\d{1,2}\b[^)]*\)", "", s))
    return out


def spoken(line):
    """Only the words the viewer hears or reads: the quoted parts if there are any."""
    q = re.findall(r'["\u201c]([^"\u201d]*)["\u201d]', line)
    return " ".join(q) if q else re.sub(r"^(VO:|TEXT:|NEW:|\d\))", "", line.strip())


STRONG = ["lie", "lies", "scam", "rip-off", "ripoff"]
BOLD_HOOKS = {"H11", "H15", "H16", "C19"}


def norm(s):
    return re.sub(r"[^a-z0-9 ]", "", s.lower()).strip()


def check(text, source=None):
    fails, warns = [], []
    if not re.search(r"(?im)^\W*from the handbook\s*:", text):
        warns.append("no \"From the handbook:\" line: name one or two library items that fit this request (Step 4)")
    text = "\n".join(l for l in text.splitlines() if not l.strip().startswith("```"))
    ids = known_ids()

    # ---- whole reply ----
    if "—" in text:
        fails.append("em dash found (not allowed anywhere)")
    if ids:
        unknown = sorted(set(re.findall(ID_RE, text)) - ids)
        if unknown:
            fails.append(f"rule IDs that do not exist in the handbook: {', '.join(unknown)}")
    for line in text.splitlines():
        if re.search(r"bonus", line, re.I) and re.search(
                r"\$\s?\d|\b\d[\d,.]*\s?(k\b|dollars|bucks|usd)", line, re.I):
            fails.append(f"incentive given an amount (client rule V7): {line.strip()[:90]}")
    copy = [spoken(l) for l in copy_lines(text)]
    for line in copy:
        if re.search(r"\bclick", line, re.I):
            fails.append(f'"click" in new copy, use "tap": {line[:90]}')
    src = source.lower() if source else None
    for line in copy:
        low = line.lower()
        for h in HEDGES:
            if re.search(rf"\b{re.escape(h)}\b", low):
                msg = f'hedge "{h}" in new copy: {line[:90]}'
                if src is None:
                    warns.append(msg + "  (no --source given, check it was in the original)")
                elif not re.search(rf"\b{re.escape(h)}\b", src):
                    fails.append(msg + "  (not in the original: softened)")
                else:
                    warns.append(f'hedge "{h}" kept from the original, make it direct unless compliance needs it: {line[:80]}')
    if src is not None:
        src_nums = set(re.findall(r"\d+", src))
        for line in copy:
            for n in set(re.findall(r"\d[\d,]*", re.sub(r"\[[^\]]*\]", "", line))) - src_nums:
                warns.append(f"number {n} is not in the original scripts: {line[:90]}")

    # ---- per review block ----
    blocks = [b for b in re.split(r"(?m)^(?=VERDICT:)", text) if b.startswith("VERDICT:")]
    if not blocks:
        return fails, warns, 0
    hooks = []
    for i, b in enumerate(blocks, 1):
        tag = f"script {i}: "
        for lab in REQUIRED:
            if section(b, lab) is None:
                fails.append(tag + f"missing {lab.rstrip(':')}")
        new = section(b, "NEW HOOK") or ""
        for layer in ("VISUAL:", "VO:", "TEXT:"):
            if section(b, "NEW HOOK") is not None and not re.search(rf"(?m)^\s*{layer}", new):
                fails.append(tag + f"NEW HOOK has no {layer.rstrip(':')} layer")
        old = section(b, "OLD HOOK:") or ""
        vo = re.search(r"(?m)^\s*VO:(.*)$", new)
        if vo:
            hooks.append((i, norm(vo.group(1))))
            if norm(vo.group(1)) and norm(vo.group(1)) == norm(old):
                fails.append(tag + "NEW HOOK line is the same as OLD HOOK")
        why = section(b, "WHY:")
        if why is not None:
            why = why.split("\n\n")[0]
            cited = list(re.finditer(ID_RE, why))
            if not cited:
                fails.append(tag + "WHY cites no rule ID")
            for k, m in enumerate(cited):
                end = cited[k + 1].start() if k + 1 < len(cited) else len(why)
                after = why[m.end():end]
                if not after.lstrip().startswith(":") or len(re.findall(r"[A-Za-z']+", after)) < 3:
                    fails.append(tag + f"WHY cites {m.group(1)} without saying what it changed "
                                       f'(write "{m.group(1)}: what changed")')
        # strong words kept
        block_copy = " ".join(spoken(l) for l in copy_lines(b)).lower()
        for wd in STRONG:
            if re.search(rf"\b{wd}\b", old.lower()) and not re.search(r"\b(lie|lies|lying|scam|rip-?off)\b", block_copy):
                fails.append(tag + f'the original hook says "{wd}" and no new line does (strong word softened)')
                break
        # hook variety
        alts = section(b, "ALT HOOKS") or ""
        alt_ids = re.findall(r"\(([CHSPETVGM]\d{1,2})\b", alts)
        if len(alt_ids) >= 2 and len(set(alt_ids)) < len(alt_ids):
            warns.append(tag + "the ALT HOOKS use the same technique")
        why_ids = set(re.findall(ID_RE, why or ""))
        if section(b, "ALT HOOKS") is not None and not (BOLD_HOOKS & (set(alt_ids) | why_ids)):
            warns.append(tag + "none of the hooks is a mirror, below-zero, negative or contradiction hook (H15, H11, H16, C19)")
        fixes = section(b, "FIXES")
        for line in (fixes or "").splitlines():
            m = re.match(r'^\s*NEW:\s*["\u201c].*["\u201d](.*)$', line)
            if m and len(re.findall(r"[A-Za-z']+", m.group(1))) > 3:
                fails.append(tag + f"NEW line has production notes after the copy, move them to NOTE or WHY: {line.strip()[:80]}")
        if fixes is not None and not (re.search(r"(?m)^\s*OLD:", fixes) and re.search(r"(?m)^\s*NEW:", fixes)):
            fails.append(tag + "FIXES has no OLD: / NEW: pair")

    # ---- batch quality ----
    if len(blocks) > 10:
        warns.append(f"{len(blocks)} scripts in one reply (limit is 10)")
    if len(blocks) >= 3:
        med = statistics.median(len(b) for b in blocks)
        for i, b in enumerate(blocks, 1):
            if len(b) < 0.6 * med:
                warns.append(f"script {i} is much shorter than the others ({len(b)} vs median {int(med)} characters)")
    seen = {}
    for i, h in hooks:
        if h and h in seen:
            warns.append(f"scripts {seen[h]} and {i} have the same NEW HOOK line")
        seen.setdefault(h, i)
    return fails, warns, len(blocks)


def main(argv):
    if len(argv) < 2 or argv[1] in ("-h", "--help"):
        print(__doc__)
        return 2
    source = None
    if "--source" in argv:
        source = pathlib.Path(argv[argv.index("--source") + 1]).read_text(encoding="utf-8")
    text = pathlib.Path(argv[1]).read_text(encoding="utf-8")
    fails, warns, n = check(text, source)
    kind = f"{n} review block(s)" if n else "chat reply (no review blocks, format checks skipped)"
    print(f"Checked {argv[1]}: {kind}")
    for f in fails:
        print("  FAIL  " + f)
    for w in warns:
        print("  WARN  " + w)
    print("RESULT: " + ("FAIL" if fails else "PASS") + f"  ({len(fails)} fail, {len(warns)} warn)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
