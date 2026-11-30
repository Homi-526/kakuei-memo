import json, pathlib, sys
here = pathlib.Path(__file__).resolve().parent
qs = json.loads((here/"questions.json").read_text(encoding="utf-8"))
syl = json.loads((here/"syllabus.json").read_text(encoding="utf-8"))
bad = 0
for c, ch in enumerate(qs):
    lines = [l for l in (here/f"notes/ch{c+1}.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
    assert len(lines) == len(ch["q"]), (c, len(lines))
    for i, l in enumerate(lines):
        p = l.split("|")
        if len(p) != 6 or int(p[0]) != i+1: print("format", c+1, l[:40]); bad += 1; continue
        sec, why = p[1], p[2:]
        if sec not in syl or syl[sec]["ch"] != c+1: print("sec", c+1, i+1, sec); bad += 1
        a = ch["q"][i][2]
        dash = [k for k, w in enumerate(why) if w == "-"]
        if dash != [a]: print("answer-slot", c+1, i+1, dash, a); bad += 1
print("problems:", bad)
