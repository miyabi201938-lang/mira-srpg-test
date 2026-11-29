# Stage 1 forest density/background progress
Updated: 2026-11-29
Status: New background candidate generated; hex overlay preview created locally; image not yet uploaded to repository.

## Design constraints
- Stage: Almeria, Roden Forest.
- Player movement is free; no fixed marching paths or routes.
- Forest should feel difficult to traverse: dense woodland dominates.
- Avoid an excessive network of visible trails/clearings.
- Any paths are subtle, sparse natural animal trails, not map-guided lanes.
- No camp facilities/structures are baked into background art.
- Camp and other objects are separate overlays, with footprint size 1–4 hexes defined before art.

## Candidate
- Generated a dense dark fantasy woodland background, no buildings, tents, campfire, characters, or grid embedded.
- File currently exists in the working session: `/mnt/data/stage1_dense_forest_background.png`
- Exact 22x16 hex-grid review overlay exists locally: `/mnt/data/stage1_dense_forest_hex_review.png`
- Image dimensions: 1388x1133, aspect ratio approximately matching 22x16 grid extents.
- Grid overlay is a review layer only; the clean background file remains grid-free.

## Next
1. User review of background and exact-grid overlay.
2. If approved, upload clean background PNG into repository assets (binary upload is not available through the current GitHub text-file connector; use a supported upload workflow or user upload).
3. Adjust density/path openness if review requests changes.
4. After background approval, continue to footprint map and separate camp objects.
