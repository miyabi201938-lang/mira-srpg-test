# Stage 1 forest density/background progress
Updated: 2026-11-29
Status: Forest background candidate exists locally; alignment review is in progress; terrain classification rules saved to repository, per-cell map not yet done.

## Design decisions
- Stage: Almeria, Roden Forest.
- Player movement is free; no fixed routes.
- Forest density dominates; avoid excessive trails and clearings.
- Animal trails should be only a few subtle traces.
- No camp facilities/structures embedded in background art.
- Camp objects are separate overlays and footprint sizes must be defined first.

## Local art files
- Clean background: `/mnt/data/stage1_dense_forest_background.png`
- Previous aligned review preview: `/mnt/data/stage1_dense_forest_hex_review_aligned.png`
- Background image and preview are local to the working session; not uploaded to repository.

## Saved planning documents
- `terrain-cells-draft.md`: previous route-based cell draft explicitly retired; coordinates are not authoritative.
- `forest-terrain-classification-plan.md`: terrain category symbols, placement rules, and next steps.

## Terrain-classification direction
- D: Deep forest — dense core areas.
- F: Normal forest — still forest-dominated, slightly less dense.
- P: Animal trail — sparse, natural traces only; not fixed gameplay paths.
- C: Small clearing — few and small.
- R: Rocks — aligned with visible background rock formations.
- L: Fallen logs/obstacles — only where clearly visible; gameplay passability determined separately.

## Next actions
1. Verify exact vertical alignment of the background with the 22×16 hex master (352 cells).
2. Produce a color overlay using the exact grid and label coordinates for review.
3. Revise cells with user feedback; only then finalize terrain-cell data.
4. Review camp 4-hex footprint and object footprints separately; no structures are baked into forest art.

## Important
The terrain classification overlay is not complete yet. Do not claim any cell positions, route, or obstacle locations as confirmed until the exact-grid overlay is reviewed.

## Progress update — 2026-11-29 (camp layout/art)
- User approved the dense-forest hex-grid base as the intended fixed background; forest and hex grid must not be redrawn or replaced.
- User prefers camp objects noticeably smaller, roughly 1–4 hex footprints, to preserve free movement and forest atmosphere.
- Compact visual concept approved: small tent, compact supplies, one horse tether, one small campfire; no large camp structures.
- The generated compact-camp concept is a visual reference only: it was AI-redrawn and does NOT prove pixel-perfect compositing onto the approved forest base.
- Tent highlighted-cell defect was noted earlier; do not carry over the malformed highlighted hexes.
- Camp visual/footprint work is not yet integrated into the playable map. Keep base art fixed; next tangible step is compositing actual compact object sprites on the exact base/grid, then verify alignment before gameplay integration.
