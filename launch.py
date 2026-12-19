"""Fill a prompt template from an area record, or refuse when a limit is reached.

usage: python launch.py <review|fix|redesign> <AREA.md> <out_prompt.md> KEY=value ...

A value that starts with @ is read from that file, for example
FINDING_TEXT_AND_STEPS=@findings.txt

Exit code 0 = prompt written. Exit code 2 = refused, with the reason on stderr.
"""

import os
import re
import sys

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "templates")
MAX_ROUNDS = 3
MAX_PATCHES = 2
FIELDS = [
    "REVISION",
    "REAL_SIZE",
    "SIZE_CHECK",
    "BAR_EXTRA_LINES",
    "REPORTED_LIST",
    "PROMISES",
    "WEAK_PARTS",
    "ROUNDS",
    "OPEN_BLOCKERS",
    "TO_VERIFY",
    "BACKLOG",
    "INBOX",
    "INVARIANT_TEST_CMD",
    "TEST_CMD",
    "SAFETY_RULES",
    "NEXT_ACTION",
]
NEEDED = {
    "review": [
        "PROJECT",
        "AREA_NAME",
        "AREA_FILE",
        "PATHS",
        "BASE",
        "REVISION",
        "ANGLE",
        "ROLE",
        "SAFETY_RULES",
        "PRIOR_OPEN_ITEMS",
        "OUT_FILE",
        "OUT_OF_SCOPE_LIST",
    ],
    "fix": [
        "AREA_NAME",
        "AREA_FILE",
        "FINDING_TEXT_AND_STEPS",
        "SAFETY_RULES",
        "INBOX_FILE",
        "INVARIANT_TEST_CMD",
        "BASE",
        "TEST_CMD",
        "REPORT_FILE",
    ],
    "redesign": [
        "WEAK_PART",
        "AREA_NAME",
        "AREA_FILE",
        "PATCH_COUNT",
        "FINDING_TEXT_AND_STEPS",
        "SAFETY_RULES",
        "STATE_TABLE_FILE",
        "INVARIANT_TEST_CMD",
        "TEST_CMD",
        "REPORT_FILE",
    ],
}


def refuse(msg):
    sys.stderr.write("REFUSED: " + msg + "\n")
    sys.exit(2)


def parse_area(path):
    out, key = {}, None
    for line in open(path, encoding="utf-8"):
        m = re.match(r"^([A-Z_]+)(?: \([^)]*\))?:\s?(.*)$", line.rstrip("\n"))
        if m and m.group(1) in FIELDS:
            key = m.group(1)
            out[key] = m.group(2)
        elif key and not line.startswith("# "):
            out[key] += "\n" + line.rstrip("\n")
    return {k: v.strip() for k, v in out.items()}


def main():
    if len(sys.argv) < 4 or sys.argv[1] not in NEEDED:
        refuse(__doc__)
    kind, area_file, out = sys.argv[1], sys.argv[2], sys.argv[3]
    area = parse_area(area_file)
    slots = set(re.findall(r"<[a-z][^>]*>", open(os.path.join(HERE, "area.md"), encoding="utf-8").read())) - {
        "<n>"
    }
    for f in FIELDS:
        v = area.get(f, "")
        if not v or any(sl in v for sl in slots) or re.search(r"<n>", v):
            refuse(f"AREA field {f} is empty or still a template slot")
    promises = re.findall(r"^P\d+ .+\| *EVIDENCE: *\S", area["PROMISES"], re.M)
    if not 3 <= len(promises) <= 10:
        refuse(f"need 3 to 10 promises each with EVIDENCE, found {len(promises)}")
    m = re.match(r"\d+", area["ROUNDS"])
    if not m:
        refuse("ROUNDS must start with a number, for example: 0 of 3 | RESTARTED: no")
    rounds = int(m.group())
    restarted = "yes" in area["ROUNDS"].split("RESTARTED:")[-1].split("|")[0]
    if rounds >= MAX_ROUNDS and kind != "redesign":
        refuse(
            f"{MAX_ROUNDS} rounds reached"
            + (
                " and already restarted once: a person decides now"
                if restarted
                else ": restart once only with a written reason"
            )
        )

    vals = {
        "AREA_FILE": area_file,
        "REVISION": area["REVISION"],
        "REAL_SIZE": area["REAL_SIZE"],
        "REPORTED_LIST": area["REPORTED_LIST"],
        "BAR_EXTRA_LINES": area["BAR_EXTRA_LINES"],
        "SAFETY_RULES": area["SAFETY_RULES"],
        "INVARIANT_TEST_CMD": area["INVARIANT_TEST_CMD"],
        "TEST_CMD": area["TEST_CMD"],
        "INBOX_FILE": area["INBOX"].split()[0],
    }
    head = re.search(r"^# AREA: *(.+?)(?: {2,}\(|$)", open(area_file, encoding="utf-8").read(), re.M)
    if head:
        vals["AREA_NAME"] = head.group(1).strip()
    if vals["INVARIANT_TEST_CMD"].startswith("none yet"):
        # fix.md tells the agent to write these tests first, so "Run ..." must point at the new tests
        what = vals["INVARIANT_TEST_CMD"].split(":", 2)[-1].strip()
        vals["INVARIANT_TEST_CMD"] = "none yet"
        vals["INVARIANT_NOTE"] = what
    for kv in sys.argv[4:]:
        if "=" not in kv:
            refuse(f"expected KEY=value, got: {kv}")
        k, v = kv.split("=", 1)
        if v.startswith("@"):
            v = open(v[1:], encoding="utf-8").read().strip()
        vals[k] = v

    if kind == "fix":
        # a fix job may not touch a weak part that already has 2 patches or its redesign
        for part, p in re.findall(r"(\S+) patches=(\d+)", area["WEAK_PARTS"]):
            if int(p) >= MAX_PATCHES and re.search(
                r"\b" + re.escape(part) + r"\b", vals.get("FINDING_TEXT_AND_STEPS", "")
            ):
                refuse(f"weak part {part} has {p} patches: redesign, not fix")
    if kind == "redesign":
        part = vals.get("WEAK_PART", "")
        m = re.search(re.escape(part) + r" patches=(\d+) redesigns=(\d+)", area["WEAK_PARTS"])
        if not m:
            refuse(f"weak part {part} not in WEAK_PARTS")
        if int(m.group(2)) >= 1 and "STAGE2" not in vals:
            refuse(f"{part} already had its one redesign: a person decides now")
        vals.setdefault("PATCH_COUNT", m.group(1))

    missing = [k for k in NEEDED[kind] if not vals.get(k)]
    if missing:
        refuse("missing values: " + ", ".join(missing))
    text = open(os.path.join(HERE, kind + ".md"), encoding="utf-8").read()
    # one pass, so a key name inside a value is never replaced
    keys = "|".join(sorted(map(re.escape, vals), key=len, reverse=True))
    text = re.sub(rf"\b({keys})\b", lambda m: vals[m.group(1)], text)
    if "INVARIANT_NOTE" in vals:
        text = text.replace("Run none yet and", "Run the invariant tests you wrote first and")
        text = text.replace(
            'If none yet is "none yet"',
            "There is no invariant test yet (wanted: " + vals["INVARIANT_NOTE"] + ")",
        )
        text = text.replace("plus none yet and", "plus the invariant tests and")
    open(out, "w", encoding="utf-8", newline="").write(text)
    print("OK", out)


if __name__ == "__main__":
    main()
