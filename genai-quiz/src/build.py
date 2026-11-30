# 組み立て：src/app.html に問題データを埋め込み、index.html（PWA版）を作る
import json, sys, pathlib
here = pathlib.Path(__file__).resolve().parent
root = here.parent
body = (here / "app.html").read_text(encoding="utf-8")
data = (here / "questions.json").read_text(encoding="utf-8").strip()
body = body.replace("/*DATA*/", data)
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
