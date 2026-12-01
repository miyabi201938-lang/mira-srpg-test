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

## 2026-12-01：浅い森・描画領域の解釈を修正（重要）
- ユーザー指摘：560×440を輪郭線や内側余白を除いた描画領域として扱っていたため、地形が小さくなり、外周に空白/欠けが出ていた可能性。
- 560×440は正規ヘックスの外接キャンバスそのもの。内側へ縮める/insetしない。外周頂点は (140,0),(420,0),(560,220),(420,440),(140,440),(0,220)。輪郭線幅は0、輪郭を描かない。
- 描画はキャンバスいっぱいの地形テクスチャとして行い、後段で固定ポリゴン透明マスクを適用。白い輪郭線や別サイズのヘックスを生成しない。
- まず浅い森の単独絵を制作し、同一画像から保存用単独マスター・5×5敷き詰め・5×5境界検査版の3点を毎回提出する。
- 5×5 QAは単独マスターの形状/境界が正しいことを確認してから実施。未承認の候補はマスター扱いしない。
