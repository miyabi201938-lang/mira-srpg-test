# Forest Terrain Work Progress

> **重要：このファイル内の過去の記録にある透明化・透明マスク・後切り抜き・内側縮小などの記述は、旧方式の履歴です。現在の制作手順としては使いません。現行ルールは「全地形共通制作方式に統一」の記録を優先してください。**

Updated: 2026-12-01

## 2026-12-01 整合性修正：旧外周透明ルールの適用停止（最優先）
- 旧記録に「ヘックス外透明」「透明外周」「後切り抜き」「透明マスク」を現行手順として読める記述が残っていた。これは現行の全地形共通方式（全560×440px不透明、四隅も地面、正規ヘックス構図を先に固定、表示形状はCSS clip-path）と矛盾する。
- **現在の制作・QAで適用するのは、上記の不透明キャンバス方式のみ。** 旧方式は履歴として保持するが、現行作業手順として参照・実行しない。
- 特に下の「5×5敷き詰め隙間なしを確認、方式を固定」内にある「ヘックス外透明」は旧記録として扱い、現行方式に適用しない。
- 提出物の現行構成は①単独PNG ②5×5線なし配置 ③5×5境界QA。ただしすべて現行の不透明方式で作成する。

## Current workflow — single tile, exact game hex first (supersedes older 7-hex workflow)
- **The official game hex shape must be established before drawing. Do not let image generation invent the tile outline or proportions.**
- Start from a fixed 560×440 px opaque canvas. Establish the exact game-hex silhouette at 10× scale: (140,0), (420,0), (560,220), (420,440), (140,440), (0,220). Do not start with a square landscape and cut it afterward. Do not use transparency outside the polygon; the preview background can be solid dark to distinguish the silhouette.
- Draw/design the forest within this pre-established shape. Forest art must not define or distort the hex boundary. Tree canopies, branches, trunks, and objects must not be unintentionally cut off; edge vegetation must support tile connections.
- Work one independent hex at a time. Do not use the former continuous 7-hex canvas as the active workflow. The old 7-hex approach is historical only and superseded.
- After the tile is ready, arrange it using exact game spacing: horizontal pitch 420 px, vertical pitch 440 px, odd-column vertical offset 220 px. Run a 5×5 repeat QA and inspect edge seams/repetition. A gap or broken seam means fail.
- No baked hex outline/border in final terrain master. The hex silhouette is a composition boundary; no outline is baked into the terrain art.

## Geometry reference (game CSS; use before image creation)
- Hex base: 56×44 px; production canvas at 10× scale: 560×440 px
- Horizontal pitch: 42 px base / 420 px at 10×
- Vertical pitch: 44 px base / 440 px at 10×
- Odd columns offset vertically: 22 px base / 220 px at 10×
- Exact 10× polygon: (140,0), (420,0), (560,220), (420,440), (140,440), (0,220)

## Current status
- 2026-11-30 dense forest interim PNG and 5×5 repeat test were made. QA failed due visible hex edge gaps. Neither file is approved or a master. PNGs are chat deliverables only, not uploaded to GitHub.
- Existing forest-7hex-base.png and the old 7-hex method remain preserved as historical/reference material, not active workflow.
- Prior candidates repeated noticeably and had poor seam continuity; rejected.

## Next task
1. Draw the hex silhouette composition first, with the exact polygon guide; no post-crop from square art.
2. Rework edge vegetation so each tile's six edges can meet without visible gaps.
3. Inspect the single tile for cut-off trees/branches and exact boundary.
4. Rebuild a 5×5 test with correct game placement and inspect all seams and repeat patterns.
5. Only after user visual approval and QA pass, mark it master and upload the PNG.

## Approval rule (current unified rule)
A tile is not final until the opaque 560×440 image, game CSS hex display, 5×5 gap/repetition QA, and user approval are verified. Transparency outside the hex and post-generation masking are NOT current requirements. Older sections below that mention transparency/masks are historical notes only.

## 2026-12-01：浅い森・描画領域の解釈を修正（重要）
- ユーザー指摘：560×440を輪郭線や内側余白を除いた描画領域として扱っていたため、地形が小さくなり、外周に空白/欠けが出ていた可能性。
- 560×440は正規ヘックスの外接キャンバスそのもの。内側へ縮める/insetしない。外周頂点は (140,0),(420,0),(560,220),(420,440),(140,440),(0,220)。輪郭線幅は0、輪郭を描かない。
- 描画はキャンバスいっぱいの地形テクスチャとして行い、後段で固定ポリゴン表示clip-pathで六角形形状を確認。白い輪郭線や別サイズのヘックスを生成しない。
- まず浅い森の単独絵を制作し、同一画像から保存用単独マスター・5×5敷き詰め・5×5境界検査版の3点を毎回提出する。
- 5×5 QAは単独マスターの形状/境界が正しいことを確認してから実施。未承認の候補はマスター扱いしない。


## 旧記録（現行方式には適用しない）：浅い森・5×5敷き詰め隙間なしを確認
- ユーザー提出の5×5画像（shallow_forest_dec1_5x5.png）を確認。ヘックス同士の配置に隙間は見られず、浅い森を敷き詰めても連続して表示できることを確認。以前「隙間が見える」と誤判定した点を訂正。
- 配置方式は平地と同様、ヘックス線OFFのまま地形画像を正規ピッチで敷き詰め、地形同士を連続させる。隣接ヘックス境界に透明な空白を作らない。
- 【旧方式の記録／現行には適用しない】1枚の単独マスターを5×5に複製配置して検証する。正規寸法560×440px、横ピッチ420px、縦ピッチ440px、奇数列オフセット220px、頂点(140,0)(420,0)(560,220)(420,440)(140,440)(0,220)。当時の「ヘックス外透明」指示は撤回済み。現在は全画素不透明、四隅も地面で満たす。輪郭線は画像に描かない。
- 以後の提出は必ず同時に3点：①単独保存用マスターPNG ②5×5敷き詰め（線なし）③境界QA用5×5（検査線はQA画像のみ）。
- 今回の5×5連続配置はユーザー確認済み。絵柄の添削は継続、まだ浅い森の正式マスター承認ではない。


## 2026-12-01：浅い森制作・最重要ルールを明文化（内側に縮小しない）
- **最重要：ヘックス内側へ縮小・インセット・余白を設けない。** 560×440pxは外周を削った内側領域ではなく、ヘックス全体の正規キャンバス寸法。
- 地形描画はキャンバス/ヘックス範囲を最大限使い、外周まで地面・草・低木などの絵を充填する。外周を空白にしない。
- 木・枝・葉・岩などの描画要素はヘックス外へはみ出さないよう配置する。端で主要オブジェクトを不自然に切らない。
- 固定ヘックス形状を描画開始前の構図ガイドとして使用し、四角い絵の後切り抜きには使わない。外側透明化も行わない。輪郭線・白縁・ぼかしは描かない。
- 既存の制作ルールに追加し、今後の浅い森の単独マスター/5×5/境界QAの全工程で必ず守る。


## 2026-12-01：浅い森・草木パーツをヘックス内で完結させるルール
- **草木の個別パーツ（草株、葉のまとまり、低木、花、枝、樹冠、幹、岩など）をヘックス外周で切断しない。** パーツはそれぞれヘックス内部に完全に収まる配置にする。
- ヘックス端で葉・草・枝がぶつ切りに見える、途中で切られたように見える配置は禁止。外周にパーツが近い場合は、サイズ/位置を調整してパーツ全体を内側に収める。
- **ただし地形全体を内側へ縮小して余白を作るのは禁止。** ヘックスいっぱいまで地面・草地の基礎テクスチャを描き、外周は細かな地表/草地で自然につなぐ。個別パーツだけを切れないよう配置調整する。
- 5×5敷き詰めQAでは、隙間・外周欠け・輪郭線混入に加えて、ヘックス端で草木パーツが切断されたように見えないかを必ず確認する。


## 2026-12-01：浅い森・外周パーツ完結QAの追加
- 個別パーツ（樹冠/枝/幹/花/岩/草株）がヘックス外周で切れていないことを、単独画像の六辺を拡大して確認する。
- 560×440の正規ヘックス外周と元画像の描画境界を正確に一致させる。元画像側の白背景・余白・縁取りがマスク内に残る場合は不合格。
- 5×5 QAは輪郭検査線を別レイヤーで描画し、線なし画像を先に確認する。白い帯・黒い隙間・透明欠け・端で切れた草木パーツが一箇所でもあれば候補不合格。
- 草木パーツ全体を収めることと、ヘックス全体を地面で満たすことを両立する。地形の内側縮小は禁止。端の主要パーツは配置を避け、細かな地表/草地で接続する。


## 2026-12-01 追加・最優先変更：全ヘックス画像を透明外周なしで制作（浅い森を含む全地形）
- ユーザー確定：**透明部分自体は不要。** これまでの「外側完全透過」「透明マスクで切り抜く」ルールはこの新方式と矛盾するため、以後の制作に適用しない。
- 560×440pxは正規ヘックスの全キャンバス寸法で、内側へ縮小/insetしない。全画素を不透明にし、四隅も地面テクスチャで埋める。
- 正規フラットトップヘックスの形状ガイドは固定：頂点 (140,0),(420,0),(560,220),(420,440),(140,440),(0,220)。56×44pxの10倍寸法。ゲーム表示の形はCSS clip-pathで決める。
- 画像生成に四角い全景を作らせて後からヘックスへ切り抜く方法は禁止。最初から正規ヘックスの内部構図を意識して描き、木・樹冠・幹・草株・花・岩などの各パーツ全体が六角形境界内に収まるよう配置する。境界でパーツを切らない。
- ヘックス内の地面・草地は外周まで充填し、透明な角による敷き詰め隙間を作らない。画像にヘックス輪郭線・白縁・検査線を焼き込まない。
- 敷き詰め確認はゲーム配置に厳密準拠：横420px、縦440px、奇数列220px下。輪郭線なしのプレビューを先に確認し、検査線はQA画像にのみ追加する。
- 制作前は毎回、進捗・索引・描画ワークフロー・ヘックス原本・地形マスター・森林README/progress・関連ステージ資料・実際のgame.js/style.cssを再取得し、寸法を照合する。確認未完のまま生成開始しない。
- 次工程：この新方式に従って浅い森を再制作する。単独PNG、5×5線なし、5×5境界QAを作成して検査。ユーザー承認前は正式マスターにしない。


## 2026-12-01 ルール整合性修正：正規ヘックスを最初から描く（旧透過マスク記述を置換）
- 以前の「透明キャンバス／後段マスク／四角い地面を後から切り抜く」記述は現在の制作ルールと矛盾するため、作業手順としては適用しない。歴史的記録として残すが、現行ルールを優先。
- 浅い森の絵は正規フラットトップヘックス形状を最初から画面構図として描く。四角い地形を先に作り、後からヘックスで切り抜くことは禁止。
- 外周の草木・花・樹冠・幹・岩などの個別パーツは完全にヘックス内部に収める。外周を地面の細かい草で埋める。輪郭線なし。
- 560×440px、頂点(140,0),(420,0),(560,220),(420,440),(140,440),(0,220)を厳守。表示確認用の背景は不透明でよいが、ヘックス形状そのものは絵の段階で明確に示す。
- 今回の制作では単独マスター、5×5線なし、QA検査線版を作成し、正確なゲーム配置で検査する。未承認候補は正式マスターにしない。


## 2026-12-01 浅い森・ヘックス先行候補の今回QA
- GitHub原本一式を再確認し、旧「透明キャンバス／後切り抜き」記述を現行ルールに整合させた。
- 560×440pxの正規形状を直接描いた候補を作成。輪郭線なし、草木・岩は六角形内部に配置。
- 5×5配置QA（横420px、縦440px、奇数列220px下）で隙間が見えるため、現候補はQA不合格。正式マスターにしない。
- 次回はタイル端の接続地面テクスチャとゲームの正規配置を再検証し、隙間が消えるまで候補修正を続ける。


## 2026-12-01 ユーザー確定：全地形共通制作方式に統一
- 全地形・全オブジェクト素材で制作方式を統一する。浅い森だけの特例にしない。
- 正規ヘックス（560×440px、flat-top、頂点(140,0),(420,0),(560,220),(420,440),(140,440),(0,220)）を描画開始時の構図ガイドとして固定し、最初からヘックス構図で描く。四角い絵を後から切り抜いて形を作ることは禁止。
- 地面の基礎テクスチャはキャンバス全体・四隅まで不透明に満たす。透明外周は不要。表示上の六角形形状はゲームCSSのclip-pathで定義する。
- 木、草、花、枝、樹冠、岩、建物など個別オブジェクトは六角形内に完全に収め、外周で切れないようにする。地面を内側へ縮小したり余白帯を作ったりしない。
- 画像素材にはヘックス境界線、白縁、検査線を描かない。境界線はゲームUI／QA専用レイヤーで扱う。
- 単独マスターPNG、正規配置の5×5線なしテスト、5×5境界QA画像を作成。5×5の配置は横420px・縦440px・奇数列220px下を厳守し、隙間・切断・反復・線混入を確認する。
- 古い透明マスク／後切り抜き／内側縮小の制作指示は作業手順として適用しない（歴史記録は保持してよい）。

## 2026-12-02 追加・最優先禁止事項：四角い風景を制作発想の起点にしない
- **地形制作で「まず四角い風景を描く」という考え方・構図設計を禁止する。** 四角い全景を作ってからヘックス化する発想も、ヘックス用素材の制作方法として採用しない。
- 正方形／長方形キャンバスは、保存形式・画像編集上の器・ゲーム素材サイズ（560×440px）としてのみ扱う。制作の構図・描画領域・オブジェクト配置の基準は、最初から正規ヘックス。
- 描画開始前に正規ヘックスの形状ガイドを固定し、そのヘックスの構図として地形と個別オブジェクトを設計・描画する。後から切り抜く、マスクする、四角い風景をヘックスに変換する方法は禁止。
- この禁止事項は浅い森だけでなく、すべての地形・建造物・地形オブジェクトに共通適用する。

## 2026-12-02：浅い森・単独ヘックス候補をユーザー承認、保存用画像を整備
- ユーザーが単独ヘックス画像を確認し、「途切れもないし、良さそう」と承認。正式な単独マスター仕上げを依頼。
- 生成された既存ヘックス構図を基に保存用PNGを整備。正規flat-top形状、560×440px、RGB全画素不透明、ヘックス外角は地面テクスチャで充填、輪郭線なし。
- 保存ファイル名：`shallow_forest_master_560x440.png`（チャットで納品済み）。画像ファイル本体のGitHub登録は未実施。現在のGitHub接続ではPNGバイナリを直接アップロードできる機能を確認できていない。
- 5×5敷き詰めテスト／境界QA画像も作成したが、同一タイル反復が目立ち、端の接続テクスチャの連続性は追加調整が必要。単独タイルはユーザー承認済みの保存用マスターとして扱うが、5×5連続性QAは未合格／未完了扱い。
- 次回：PNGをGitHubの森林素材フォルダに手動アップロードできる場合は登録し、5×5で反復感と接続部を改善する派生バリエーションを検討。承認済み単独マスターは勝手に描き直さない。

## 2026-12-02：浅い森マスター第2版を整備（白背景プレビュー併設）
- ユーザー希望：「下辺右側の草だけを内側に収めた、この候補の雰囲気でマスター化したい」。この構図・画風を維持して保存用データを作成。
- 元画像はすでにヘックス構図として描かれている候補を使用。四角い風景からヘックスを作る方式は使用していない。
- 保存用PNG：`shallow_forest_master_560x440_v2.png`。560×440px、RGB、不透明。正規flat-topヘックス構図。四隅は地面色で補完し、透明・白抜きにしない。
- 確認用：`shallow_forest_master_white_preview_v2.png`。同じ560×440pxで、ヘックス外側のみ白背景にした確認画像。保存用マスターとは用途を分離。
- 画像はチャット納品済み。GitHubへのPNGバイナリ登録は未実施（テキストファイル更新機能しか確認できていないため）。
- 5×5の敷き詰め・境界QAは、この版の単独形状をユーザーが確認した後に実施する。正式なゲーム採用は5×5接続検査後に判断。
