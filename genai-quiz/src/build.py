# 組み立て：src/app.html に問題データを埋め込み、index.html（PWA版）を作る
import json, sys, pathlib
here = pathlib.Path(__file__).resolve().parent
root = here.parent
body = (here / "app.html").read_text(encoding="utf-8")
qs = json.loads((here / "questions.json").read_text(encoding="utf-8"))
syl = json.loads((here / "syllabus.json").read_text(encoding="utf-8"))
# 各問題に [シラバス項目, 選択肢ごとの解説, 詳しい解説] を足す（notes/chN.txt：番号|項目|A|B|C|D、正解は "-"）
for c, ch in enumerate(qs):
    lines = [l for l in (here / f"notes/ch{c+1}.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
    assert len(lines) == len(ch["q"])
    for q, l in zip(ch["q"], lines):
        f = l.split("|")
        why = ["" if w == "-" else w for w in f[2:]]
        assert f[1] in syl and why[q[2]] == "" and all(why[k] for k in range(4) if k != q[2])
        q[4:] = [f[1], why]
    # 詳しい解説（notes/chN_detail.txt：番号|本文）
    det = [l.split("|", 1) for l in (here / f"notes/ch{c+1}_detail.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
    assert [int(n) for n, _ in det] == list(range(1, len(ch["q"]) + 1)), c
    for q, (_, t) in zip(ch["q"], det):
        assert len(t) > 80
        q.append(t)
dump = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
body = body.replace("/*DATA*/", dump(qs)).replace("/*SYLLABUS*/", dump(syl))
pwa = """if ("serviceWorker" in navigator && location.protocol === "https:") { navigator.serviceWorker.register("sw.js").catch(() => {}); }"""
head = """<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="apple-mobile-web-app-title" content="生成AI一問一答">
<meta name="theme-color" content="#f3f5f8" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#11151b" media="(prefers-color-scheme: dark)">
<link rel="manifest" href="manifest.webmanifest">
<link rel="apple-touch-icon" href="icon-180.png">
<style>:root{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}body{margin:0}[hidden]{display:none!important}</style>
"""
full = head + body.replace("/*PWA*/", pwa).replace("<div id=\"app\"", "</head>\n<body>\n<div id=\"app\"", 1) + "\n</body>\n</html>\n"
(root / "index.html").write_text(full, encoding="utf-8")
if len(sys.argv) > 1:
    pathlib.Path(sys.argv[1]).write_text(body.replace("/*PWA*/", ""), encoding="utf-8")
print("ok", len(full.encode()))
