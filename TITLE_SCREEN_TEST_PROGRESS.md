# タイトル画面テスト版 進捗（2026-11-30）

## 実装
- `title-preview.html` を追加。既存の `index.html` / `game.js` は変更していない。
- `assets/title-screen/` に保存されているマスター5素材（背景、ロゴ、NEW GAME、LOAD GAME、OPTIONS）を相対参照。
- スマホ縦画面・PC・横向き低画面のCSSレイアウト。
- NEW GAME：オープニング文を文字送り表示し、「インターミッションへ」ボタンで次の仮画面に遷移。
- LOAD GAME：テスト用の仮表示。
- OPTIONS：テスト用の仮表示。
- マウスホバー／フォーカスで選択状態を表示。
- 選択音はWeb Audioで短い2音チャイムを仮生成（既存「ピロロン♪」音源ファイルは特定できていないため、既存音源を流用したとは未確認）。

## テスト
- ページを作成・GitHub mainへコミット済み。
- 実ブラウザ／実機での操作テストは未実施。GitHub Pagesのデプロイ反映待ちも含め、リンクから確認すること。
- 素材はマスター画像を直接使用。組み込み本体の画面・進行処理には触れていない。

## テストURL
`https://miyabi201938-lang.github.io/mira-srpg-test/title-preview.html`
