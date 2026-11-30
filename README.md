# 矩形メモ帳 3.0

iPad と外付けキーボード向けの、サクラエディタ風メモ帳です。
サクラエディタのメニュー構成・キー割り当て・ツールバーアイコンをそのまま使い、矩形選択、検索・置換、Grep、アウトライン解析、変換、キーマクロなどを再現しています。
ホーム画面に追加すると、アプリのように全画面で使え、オフラインでも動きます。ダークモードは iPad の設定に合わせて切り替わります（設定 → 共通設定で固定も可）。

## ファイル

| ファイル | 役割 |
|---|---|
| index.html | 本体 |
| codemirror.js | 編集部品 CodeMirror 5.65.16（MIT、CODEMIRROR-LICENSE.txt） |
| sw.js | オフライン用 |
| manifest.webmanifest / icon-*.png | ホーム画面用の名前とアイコン |
| SAKURA-LICENSE.txt | サクラエディタのライセンス（zlib） |
| src/ | 本体の元ファイルと組み立て用スクリプト（公開には不要） |

## GitHub Pages で公開する（iPad の Safari だけでできます）

1. 「ファイル」アプリで zip をタップして展開します。
2. github.com で「＋」→「New repository」。名前を `kakuei-memo` などにし、Public で作成します。
3. 「uploading an existing file」から、展開したファイルを全部アップロードして「Commit changes」。
4. 「Settings」→「Pages」で Source を「Deploy from a branch」、Branch を `main` / `/(root)` にして「Save」。
5. 1〜2 分後に表示される `https://<ユーザー名>.github.io/kakuei-memo/` を Safari で開き、共有 →「ホーム画面に追加」。

更新するときは、全部のファイルを上書きでアップロードし直してください。次の起動時に新しい版に入れ替わります。

## 主なキー（サクラエディタと同じ。⌘ は Ctrl の代わりにも使えます）

- Alt(Option)+矢印：矩形選択（行末より右にも広げられます）／ Ctrl+Alt+矢印：単語・2 行単位の矩形選択
- Shift+F6：矩形範囲選択開始 ／ F6：範囲選択開始 ／ Alt+ドラッグ：マウスで矩形選択
- Ctrl+F 検索 ／ F3・Shift+F3 次・前を検索 ／ Ctrl+F3 検索マーク切替 ／ Ctrl+R 置換 ／ Ctrl+G Grep
- Ctrl+J 指定行へジャンプ ／ F11 アウトライン解析 ／ Ctrl+[ 対括弧 ／ Alt+P・Alt+N 移動履歴
- Ctrl+F2 ブックマーク ／ F2・Shift+F2 次・前のブックマーク ／ Alt+F2 一覧
- Ctrl+E 行切り取り ／ Ctrl+Shift+E 行削除 ／ Ctrl+I 行の二重化 ／ Ctrl+K・Ctrl+U 行末・行頭まで切り取り
- Ctrl+F6〜F12 変換（小文字・大文字・半角・全角カタカナ・全角ひらがな など）
- Alt+A・Alt+D ソート ／ Alt+M 重複行の削除 ／ Alt+L・Alt+R 先頭・末尾の空白削除
- Ctrl+Shift+M キーマクロ記録 ／ Ctrl+Shift+L 実行 ／ Ctrl+M 保存 ／ Ctrl+L 読み込み
- Ctrl+Space 入力補完 ／ F4 上下に分割 ／ Shift+F4 左右に分割 ／ Ctrl+Tab 次のメモ
- Ctrl+1・2・3 ツールバー・ファンクションキー・ステータスバーの表示切替 ／ Ctrl+6 共通設定
- Shift+F1 コマンド一覧 ／ Ctrl+Q キー割り当て一覧 ／ Alt+Enter ファイルのプロパティ
- Alt+F／E／C／S／T／O／W／H：各メニューを開く

## メモとファイル

- 1 行目がメモの題名になり、入力は自動で保存されます。メモは iPad の中にだけ保存されます。
- ファイル → 開く で「ファイル」アプリのテキストを開けます（UTF-8／UTF-16／Shift_JIS／EUC-JP／JIS を自動判別）。
- ファイル → 名前を付けて保存 で .txt を書き出せます（UTF-8／BOM付／UTF-16、CRLF／LF／CR）。元のファイルを直接上書きすることはできません。
- 設定 → 履歴の管理 で過去の版に戻せます。削除したメモは 30 日間、メモ一覧の下から戻せます。

## iPad では使えない機能

タグジャンプ、外部コマンド実行、SQL*Plus、マクロファイル（.mac / .js）、プラグイン、ウィンドウの重ね・並べ表示、Shift_JIS／EUC での保存、文字コード変換（SJIS 系）、MIGEMO 検索などは、メニューに灰色で表示しています。

## クレジット

- メニュー構成・キー割り当て・アイコン：サクラエディタ（Copyright (C) 2018-2022, Sakura Editor Organization、zlib License）。このアプリは公式版ではなく、改変を含みます。
- 編集部品：CodeMirror 5（MIT License）
- 等幅フォント：BIZ UDゴシック（Google Fonts、SIL Open Font License）

## 生成AIパスポート 一問一答（genai-quiz/）

iPhone 向けの一問一答アプリです。PDF「生成AIパスポート 問題集」（非公式の練習問題、全5章・250問）を収録しています。
GitHub Pages で公開すると `https://<ユーザー名>.github.io/kakuei-memo/genai-quiz/` で開けます。Safari の共有 →「ホーム画面に追加」でアプリとして使え、オフラインでも動きます。

- 章ごと・全章まとめての出題。順番／ランダム／要復習だけ（最後に間違えた問題と「迷った」を付けた問題）を選べます。
- 答えると正誤に加えて、選択肢ごとに「なぜ正しいか・なぜ違うか」の解説と、該当するシラバスの項目（中項目と学習目標）が出ます。選択肢ごとの解説とシラバス項目の対応は Claude が GUGA のシラバスに沿って作成したもので、公式の解説ではありません。
- 正解しても自信がなかったときは「△ 迷った」を押すと要復習に入ります。
- claude.ai 上の版では「AIに質問」から、その問題について Claude に追加で質問できます（ホーム画面版には出ません）。
- 学習記録は iPhone の中にだけ保存されます。途中でやめても「続きから」再開できます。
- 問題を直すときは `genai-quiz/src/questions.json`（問題）、`src/notes/chN.txt`（選択肢ごとの解説。`番号|シラバス項目|A|B|C|D`、正解の欄は `-`）、`src/syllabus.json`（シラバス項目）、`src/app.html`（画面）を編集し、`python3 genai-quiz/src/build.py` で `index.html` を作り直します。
