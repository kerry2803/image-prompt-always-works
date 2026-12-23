import os

LINE1 = "Eye-level candid, subject off-centre just after rain, flat daylight, its reflection smeared across cracked wet pavement in front, unposed"
LINE2 = "Its reflection smeared across cracked wet pavement in front"
ENTRY = LINE1 + "\n" + LINE2

def main():
    assert len(LINE1) <= 140, len(LINE1)
    for word in ("stunning", "beautiful", "realistic", "8k"):
        assert word not in ENTRY.lower()
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY
    assert written.count("\n") == 1
    assert len(written.split("\n")[0]) == 137

if __name__ == "__main__":
    main()
