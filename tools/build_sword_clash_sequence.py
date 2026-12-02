from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SCENE = ROOT / "opening-mv" / "02_sword_clash"
OUTPUT = SCENE / "valdia_sword_clash_sequence_test.gif"

# 01→02→03を2回、その後01→02→03→04で終わる。
ORDER = [1, 2, 3, 1, 2, 3, 1, 2, 3, 4]
HOLD_MS = 600
FINAL_HOLD_MS = 500
FADE_MS = 100
FADE_STEPS = 5

source = {}
for index in range(1, 5):
    path = SCENE / f"valdia_sword_clash_frame_{index:02d}.png"
    if not path.is_file():
        raise FileNotFoundError(path)
    with Image.open(path) as im:
        source[index] = im.convert("RGB")

size = source[1].size
if any(im.size != size for im in source.values()):
    raise ValueError("原画4枚の画像サイズが一致しません。原画は変更せず停止します。")

sequence = [source[i] for i in ORDER]
timeline = []
durations = []

for pos, current in enumerate(sequence):
    # 各カットを600ms保持（最後のカットだけ500ms）。
    timeline.append(current.copy())
    durations.append(FINAL_HOLD_MS if pos == len(sequence) - 1 else HOLD_MS)

    # 次カットへ100msで自然にフェード。
    if pos < len(sequence) - 1:
        nxt = sequence[pos + 1]
        for step in range(1, FADE_STEPS + 1):
            alpha = step / FADE_STEPS
            timeline.append(Image.blend(current, nxt, alpha))
            durations.append(FADE_MS // FADE_STEPS)

# GIF用に共通パレットを作成し、フレーム間の色ぶれを抑える。
sample = Image.new("RGB", (size[0], size[1] * len(source)))
for i, frame in enumerate(source.values()):
    sample.paste(frame, (0, i * size[1]))
palette = sample.quantize(colors=256, method=Image.Quantize.MEDIANCUT)
palette_image = Image.new("P", (1, 1))
palette_image.putpalette(palette.getpalette())
indexed = [frame.quantize(palette=palette_image, dither=Image.Dither.FLOYDSTEINBERG) for frame in timeline]

indexed[0].save(
    OUTPUT,
    save_all=True,
    append_images=indexed[1:],
    duration=durations,
    disposal=2,
    optimize=False,
)
total_ms = sum(durations)
print(f"Created {OUTPUT} | {size[0]}x{size[1]} | {len(indexed)} frames | {total_ms} ms | sequence={ORDER}")
