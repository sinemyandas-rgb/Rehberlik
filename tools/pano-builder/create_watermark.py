#!/usr/bin/env python3
"""
Instagram ve Shopier önizleme görsellerine zarif çapraz filigran (watermark) ekler.
Temiz baskı PDF'i yalnızca satın alma sonrası teslim edilir; sosyal medyada bu araçla
üretilen filigranlı önizleme paylaşılır.
"""

import argparse
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont


def load_font(size: int) -> ImageFont.FreeTypeFont:
    for path in (
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
        "/usr/share/fonts/truetype/freefont/FreeSansBold.ttf",
    ):
        if Path(path).exists():
            return ImageFont.truetype(path, size=size)
    return ImageFont.load_default()


def add_watermark(input_path: Path, output_path: Path, text: str, opacity: int = 70) -> None:
    base = Image.open(input_path).convert("RGBA")
    w, h = base.size

    overlay = Image.new("RGBA", (w * 2, h * 2), (255, 255, 255, 0))
    draw = ImageDraw.Draw(overlay)

    font_size = max(24, int(min(w, h) * 0.032))
    font = load_font(font_size)
    bbox = draw.textbbox((0, 0), text, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]

    step_x = int(tw * 1.8)
    step_y = int(th * 5.5)

    for y in range(0, h * 2, step_y):
        row_offset = (step_x // 2) if ((y // step_y) % 2 == 1) else 0
        for x in range(-step_x, w * 2, step_x):
            # Subtle white shadow + dark translucent text for readability on any background
            draw.text((x + row_offset + 2, y + 2), text, fill=(255, 255, 255, opacity), font=font)
            draw.text((x + row_offset, y), text, fill=(30, 41, 59, opacity), font=font)

    rotated = overlay.rotate(28, resample=Image.Resampling.BICUBIC)
    left = (rotated.width - w) // 2
    top = (rotated.height - h) // 2
    cropped = rotated.crop((left, top, left + w, top + h))

    result = Image.alpha_composite(base, cropped).convert("RGB")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    result.save(output_path, quality=95)
    print(f"Filigranlı önizleme hazır: {output_path}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Önizleme görseline çapraz filigran ekler.")
    parser.add_argument("--input", required=True, type=Path, help="Kaynak görsel")
    parser.add_argument("--output", required=True, type=Path, help="Filigranlı çıktı görseli")
    parser.add_argument("--text", default="@sinemrehberlik • Önizleme", help="Filigran metni")
    parser.add_argument("--opacity", type=int, default=65, help="Şeffaflık (0-255, varsayılan: 65)")
    args = parser.parse_args()
    add_watermark(args.input, args.output, args.text, args.opacity)


if __name__ == "__main__":
    main()
