# Forest Terrain Work Progress

Updated: 2026-11-30

## Current workflow — single tile, exact game hex first (supersedes older 7-hex workflow)
- **The official game hex shape must be established before drawing. Do not let image generation invent the tile outline or proportions.**
- Start from a fixed 560×440 px transparent canvas. Create/use an exact mask for the game hex polygon at 10× scale: (140,0), (420,0), (560,220), (420,440), (140,440), (0,220). Outside the polygon must be fully transparent.
- Draw/design the forest within this pre-established shape. Forest art must not define or distort the hex boundary. Tree canopies, branches, trunks, and objects must not be unintentionally cut off; edge vegetation must support tile connections.
- Work one independent hex at a time. Do not use the former continuous 7-hex canvas as the active workflow. The old 7-hex approach is historical only and superseded.
- After the tile is ready, arrange it using exact game spacing: horizontal pitch 420 px, vertical pitch 440 px, odd-column vertical offset 220 px. Run a 5×5 repeat QA and inspect edge seams/repetition. A gap or broken seam means fail.
- No baked hex outline/border in final terrain master. The polygon is a transparent mask boundary, not a visible stroke.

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
1. Use the exact polygon mask and canvas before drawing any forest.
2. Rework edge vegetation so each tile's six edges can meet without visible gaps.
3. Inspect the single tile for cut-off trees/branches and exact boundary.
4. Rebuild a 5×5 test with correct game placement and inspect all seams and repeat patterns.
5. Only after user visual approval and QA pass, mark it master and upload the PNG.

## Approval rule
No tile is final until exact game-hex mask, transparency, seam test, and user approval are verified.

## 2026-12-01 追加：平地＋浅い森の混合配置テスト失敗（再修正対象）
- 最新の混合5×5候補 `shallow_forest_mixed_candidate_5x5_clean.png` を視覚確認。平地領域の中央に森がパッチ状に重なり、水平の帯/切れ目が複数見える。自然な隣接配置になっていないため不合格。
- 失敗原因を森のヘックス境界と混合配置の処理に切り分ける。既存の正規ヘックス寸法・ピッチ・奇数列オフセットは変更しない。
- 次回は森タイル単体の透明マスク/外周を先に再検証し、森と平地を同一のゲーム座標に置く。森のタイル内に平地を重ねるパッチ合成は行わず、セル単位の地形配置で混合テストする。
- 正規マスター未承認。今回の混合テスト画像は採用禁止。
