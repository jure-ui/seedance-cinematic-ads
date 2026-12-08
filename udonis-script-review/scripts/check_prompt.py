#!/usr/bin/env python3
"""Mechanical checks for prompt blocks written with the Udonis creative mentor skill.

Usage:
  python3 check_prompt.py reply.txt
  python3 check_prompt.py reply.txt --script approved_script.txt

FAIL = must fix before sending.  WARN = a human (or the AI) must look at it.
Exit code 1 if anything fails.

It checks what a machine can check: the block fields, a cost on every block, a
GATE line that asks for permission, model limits, reference tags, locked script
lines, sound instructions, praise words, rule IDs. Whether the shot is the right
shot, and whether anyone really said yes, is still a human call.
"""
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ID_RE = r"\b([CHSPETVGM]\d{1,2})\b"
REQUIRED = ["MODEL:", "SETTINGS:", "ATTACH:", "COST:", "PROMPT:", "TEXT IN EDIT:", "IF IT FAILS:", "WHY:"]
FIELD_RE = r"(?m)^(MODEL:|SETTINGS:|ATTACH:|COST:|PROMPT:|TEXT IN EDIT:|IF IT FAILS:|WHY:|GATE\b)"
LIMITS = {"seedance": (4, 30), "happywan": (2, 45)}
PRAISE = ["masterpiece", "stunning", "breathtaking", "epic", "award-winning",
          "award winning", "8k", "best quality", "trending on", "ultra hd"]
MAX_BLOCKS = 6
WORDS_PER_SECOND = 3.0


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
    m = re.search(rf"(?m)^{re.escape(label)}", block)
    if not m:
        return None
    rest = block[m.end():]
    nxt = re.search(FIELD_RE, rest)
    return rest[: nxt.start()] if nxt else rest


def norm(s):
    s = s.lower().replace("’", "'").replace("‘", "'")
    return re.sub(r"[^a-z0-9' ]+", " ", s).split()


def tags(text):
    return {f"{k.lower()} {n}" for k, n in re.findall(r"@?\b(Image|Video|Audio)\s?(\d+)", text, re.I)}


def quoted(text):
    out = re.findall(r"[\"“]([^\"”\n]{3,})[\"”]", text)
    return [q for q in out if "[" not in q]


LABELS = ["MODEL", "SETTINGS", "ATTACH", "COST", "PROMPT", "TEXT IN EDIT", "IF IT FAILS", "WHY"]
DURATION_RE = r"(\d+(?:\.\d+)?)\s*(?:s\b|sec\b|secs\b|seconds?\b)"


def check(text, script=None):
    fails, warns = [], []
    # labels written as "Model:" or "Cost:" count, but are reported once
    loose = re.findall(r"(?m)^(?:%s)\s*:" % "|".join(l.title() for l in LABELS), text)
    if not re.search(r"(?im)^\W*from the handbook\s*:", text):
        warns.append("no \"From the handbook:\" line: name one or two library items that fit this request (Step 4)")
    text = re.sub(r"(?mi)^(%s)\s*:" % "|".join(LABELS), lambda m: m.group(1).upper() + ":", text)
    if loose:
        warns.append("field labels are not in capitals (MODEL:, SETTINGS:, ATTACH:, COST: ...)")
    ids = known_ids()
    if "—" in text:
        fails.append("em dash found")
    if ids:
        unknown = sorted(set(re.findall(ID_RE, text)) - ids)
        if unknown:
            fails.append(f"rule IDs that do not exist in the handbook: {', '.join(unknown)}")

    parts = re.split(r"(?m)^(?=CLIP\b|ASSET\b|EDIT\b|MUSIC\b)", text)
    blocks = [p for p in parts if re.search(r"(?m)^PROMPT:", p)]
    if not blocks:
        # a reply that stops at a gate before any prompt block (plan and budget, a take, a keeper)
        gate = re.search(r"(?m)^\W{0,3}GATE\b.*$", text)
        if not gate:
            fails.append("no prompt block and no GATE line found (a block starts with CLIP, ASSET, EDIT or MUSIC and has "
                         "a PROMPT: field; a gate line starts with GATE)")
            return fails, warns
        if not re.search(r"\d[\d.,]*\s*(credits?|units?|cr\b)|[$€]\s?\d", text, re.I) and "upload" not in gate.group(0).lower():
            fails.append("the reply asks for a yes but shows no cost (G2)")
        elif not re.search(r"estimate|quote", text, re.I) and "upload" not in gate.group(0).lower():
            warns.append("the cost does not say whether it is an estimate or a quote (G2)")
        tail = [l for l in text.strip().splitlines() if l.strip()][-3:]
        if not any(re.match(r"\W{0,3}GATE\b", l) for l in tail):
            warns.append("the reply does not end at its GATE line")
        if len(re.findall(r"(?m)^\W{0,3}GATE\b.*\btake\b", text)) > 1:
            fails.append("more than one take is put up for approval in one reply (G3)")
        if re.search(r"\bI('ve| have) (generated|submitted|rendered|sent the job)|\b(is|are) (now )?(generating|rendering)\b", text, re.I):
            warns.append("the reply reads as if something was generated; check that a yes came first (G3)")
        return fails, warns
    gates = [m.start() for m in re.finditer(r"(?m)^\W{0,3}GATE\b", text)]
    if not gates:
        fails.append("no GATE line: the reply shows prompts but never asks for permission (G2, G3)")
    else:
        tail = [l for l in text.strip().splitlines() if l.strip()][-3:]
        if not any(re.match(r"\W{0,3}GATE\b", l) for l in tail):
            warns.append("the reply does not end at its GATE line")
    if len(blocks) > MAX_BLOCKS:
        warns.append(f"{len(blocks)} prompt blocks in one reply (maximum is {MAX_BLOCKS})")
    script_words = " ".join(norm(script)) if script else None

    for i, b in enumerate(blocks, 1):
        name = (b.strip().splitlines() or ["?"])[0][:50]
        tag = f"block {i} ({name})"
        missing = [f for f in REQUIRED if not re.search(rf"(?m)^{re.escape(f)}", b)]
        first = re.search(FIELD_RE, b)
        header = b[: first.start()] if first else ""
        if "SETTINGS:" in missing and re.search(DURATION_RE, header):
            missing.remove("SETTINGS:")
            warns.append(f"{tag}: length, aspect and quality are not on one SETTINGS: line")
        if missing:
            fails.append(f"{tag}: missing {', '.join(missing)}")
        model = (section(b, "MODEL:") or "").lower().replace(" ", "")
        settings = section(b, "SETTINGS:") or header
        attach = section(b, "ATTACH:") or ""
        prompt = section(b, "PROMPT:") or ""
        why = section(b, "WHY:") or ""
        cost = section(b, "COST:")
        if cost is not None:
            if not re.search(r"\d", cost):
                fails.append(f"{tag}: COST has no number (G2)")
            elif not re.search(r"estimate|quote", cost, re.I):
                warns.append(f"{tag}: COST does not say whether it is an estimate or a quote (G2)")
        video = b.lstrip().startswith("CLIP") or b.lstrip().startswith("EDIT")

        key = "seedance" if "seedance" in model else "happywan" if "happywan" in model else None
        if video and not key:
            warns.append(f"{tag}: MODEL is not Seedance 2.5 or HappyWan, limits not checked")
        dur = re.search(DURATION_RE, settings)
        seconds = float(dur.group(1)) if dur else None
        if video and seconds is None:
            fails.append(f"{tag}: SETTINGS has no length in seconds")
        if key and seconds is not None:
            lo, hi = LIMITS[key]
            if not lo <= seconds <= hi:
                fails.append(f"{tag}: {seconds:g} s is outside the {lo} to {hi} s range of the model")
            elif seconds > 18:
                warns.append(f"{tag}: {seconds:g} s in one generation; complex shots drift after about 18 s (G13)")

        used, listed = tags(prompt), tags(attach)
        if used - listed:
            fails.append(f"{tag}: prompt uses references not listed in ATTACH: {', '.join(sorted(used - listed))}")
        if listed - used:
            warns.append(f"{tag}: attached but never given a job in the prompt: {', '.join(sorted(listed - used))}")

        low = prompt.lower()
        bad = [w for w in PRAISE if re.search(rf"\b{re.escape(w)}\b", low)]
        if bad:
            fails.append(f"{tag}: praise words the model cannot act on: {', '.join(bad)} (G18)")
        if video:
            if "music" not in low:
                fails.append(f"{tag}: music is not decided; describe it or write 'No music' (G17)")
            if "subtitle" not in low and "edit" not in name.lower():
                warns.append(f"{tag}: subtitles are not excluded (G17)")
            if seconds and seconds >= 8 and not re.search(r"\d+(?:\.\d+)?\s*(?:-|to)\s*\d+(?:\.\d+)?\s*s", low):
                warns.append(f"{tag}: no timed beats in a clip of {seconds:g} s (G13)")
        if re.search(r"\$\s?\d|\b\d{3}[-.\s]\d{3}[-.\s]\d{4}\b", prompt):
            warns.append(f"{tag}: a price or phone number is inside the prompt; exact text belongs in TEXT IN EDIT (E5)")

        lines = quoted(prompt)
        spoken = sum(len(norm(q)) for q in lines)
        if seconds and spoken / seconds > WORDS_PER_SECOND:
            warns.append(f"{tag}: {spoken} spoken words in {seconds:g} s; split the clip or it will rush (G16)")
        if script_words is not None:
            for q in lines:
                if len(norm(q)) >= 3 and " ".join(norm(q)) not in script_words:
                    fails.append(f"{tag}: spoken line is not in the script word for word: \"{q[:60]}\"")

        if not re.search(r"\bG\d{1,2}\b", why):
            fails.append(f"{tag}: WHY cites no prompting rule (G)")
        bare = [m for m in re.findall(ID_RE, why) if not re.search(rf"\b{m}\b\s*:", why)]
        if bare:
            warns.append(f"{tag}: rule IDs in WHY without what they decided: {', '.join(sorted(set(bare)))}")
    return fails, warns


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    text = pathlib.Path(argv[1]).read_text(encoding="utf-8")
    script = None
    if "--script" in argv:
        script = pathlib.Path(argv[argv.index("--script") + 1]).read_text(encoding="utf-8")
    fails, warns = check(text, script)
    for f in fails:
        print("FAIL  " + f)
    for w in warns:
        print("WARN  " + w)
    print(f"\n{len(fails)} fail, {len(warns)} warn")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
