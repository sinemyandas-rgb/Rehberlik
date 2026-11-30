#!/usr/bin/env python3
"""
İlkokul Rehberlik Panosu — A4 Kes-Birleştir (300 DPI PDF) Oluşturucu

Yüksek çözünürlüklü bir pano görselini standart A4 sayfalara böler:
- 1. Sayfa: Türkçe montaj / birleştirme haritası ve yazdırma talimatı
- 2..N. Sayfalar: 300 DPI A4 baskı sayfaları (kenar güvenlik payı, yapıştırma payı,
  kesikli kesim çizgileri ve Satır/Sütun konum etiketi dahil)
"""

import argparse
from pathlib import Path
from typing import List, Tuple

from PIL import Image, ImageDraw, ImageFont

MM_PER_INCH = 25.4
A4_PORTRAIT_MM = (210.0, 297.0)
A4_LANDSCAPE_MM = (297.0, 210.0)


def mm_to_px(mm: float, dpi: int) -> int:
    return int(round((mm / MM_PER_INCH) * dpi))


def load_turkish_font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    candidates = (
        [
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
            "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
            "/usr/share/fonts/truetype/freefont/FreeSansBold.ttf",
        ]
        if bold
        else [
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
            "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
            "/usr/share/fonts/truetype/freefont/FreeSans.ttf",
        ]
    )
    for path in candidates:
        if Path(path).exists():
            return ImageFont.truetype(path, size=size)
    return ImageFont.load_default()


def draw_dashed_line(
    draw: ImageDraw.ImageDraw,
    start: Tuple[int, int],
    end: Tuple[int, int],
    color: Tuple[int, int, int] = (140, 140, 140),
    width: int = 3,
    dash_len: int = 18,
    gap_len: int = 12,
) -> None:
    x0, y0 = start
    x1, y1 = end
    dx = x1 - x0
    dy = y1 - y0
    dist = (dx * dx + dy * dy) ** 0.5
    if dist == 0:
        return
    ux, uy = dx / dist, dy / dist
    pos = 0.0
    while pos < dist:
        seg_end = min(pos + dash_len, dist)
        draw.line(
            [
                (x0 + ux * pos, y0 + uy * pos),
                (x0 + ux * seg_end, y0 + uy * seg_end),
            ],
            fill=color,
            width=width,
        )
        pos += dash_len + gap_len


def fit_cover(image: Image.Image, target_w: int, target_h: int, mode: str) -> Image.Image:
    """Fit source image to target poster canvas using 'contain' (white pad) or 'cover' (center crop)."""
    src_w, src_h = image.size
    src_ratio = src_w / src_h
    tgt_ratio = target_w / target_h

    if mode == "cover":
        if src_ratio > tgt_ratio:
            new_h = target_h
            new_w = int(round(target_h * src_ratio))
        else:
            new_w = target_w
            new_h = int(round(target_w / src_ratio))
        resized = image.resize((new_w, new_h), Image.Resampling.LANCZOS)
        left = (new_w - target_w) // 2
        top = (new_h - target_h) // 2
        return resized.crop((left, top, left + target_w, top + target_h))

    # contain mode (default: never cuts off any text or artwork)
    if src_ratio > tgt_ratio:
        new_w = target_w
        new_h = int(round(target_w / src_ratio))
    else:
        new_h = target_h
        new_w = int(round(target_h * src_ratio))
    resized = image.resize((new_w, new_h), Image.Resampling.LANCZOS)
    canvas = Image.new("RGB", (target_w, target_h), (255, 255, 255))
    offset_x = (target_w - new_w) // 2
    offset_y = (target_h - new_h) // 2
    canvas.paste(resized, (offset_x, offset_y))
    return canvas


def build_assembly_guide_page(
    poster_img: Image.Image,
    page_w: int,
    page_h: int,
    cols: int,
    rows: int,
    title: str,
    brand: str,
    final_w_cm: float,
    final_h_cm: float,
    dpi: int,
) -> Image.Image:
    """Creates Page 1: Turkish Assembly Map and Print Instructions for teachers."""
    page = Image.new("RGB", (page_w, page_h), (255, 255, 255))
    draw = ImageDraw.Draw(page)

    pad = mm_to_px(18, dpi)
    title_font = load_turkish_font(mm_to_px(8.5, dpi), bold=True)
    subtitle_font = load_turkish_font(mm_to_px(5.0, dpi), bold=False)
    heading_font = load_turkish_font(mm_to_px(5.2, dpi), bold=True)
    body_font = load_turkish_font(mm_to_px(4.2, dpi), bold=False)
    badge_font = load_turkish_font(mm_to_px(4.5, dpi), bold=True)

    # Top header banner
    header_h = mm_to_px(38, dpi)
    draw.rounded_rectangle(
        [(pad, pad), (page_w - pad, pad + header_h)],
        radius=mm_to_px(4, dpi),
        fill=(244, 248, 255),
        outline=(186, 210, 245),
        width=4,
    )
    draw.text(
        (pad + mm_to_px(8, dpi), pad + mm_to_px(7, dpi)),
        title,
        fill=(28, 48, 84),
        font=title_font,
    )
    draw.text(
        (pad + mm_to_px(8, dpi), pad + mm_to_px(21, dpi)),
        f"A4 Kes-Birleştir Rehberlik Panosu  •  {cols}×{rows} ({cols * rows} Adet A4)  •  Yaklaşık {final_w_cm:.0f} × {final_h_cm:.0f} cm",
        fill=(65, 88, 125),
        font=subtitle_font,
    )

    # Preview map area
    map_top = pad + header_h + mm_to_px(12, dpi)
    max_map_w = page_w - 2 * pad
    max_map_h = int(page_h * 0.44)

    poster_ratio = poster_img.width / poster_img.height
    if max_map_w / max_map_h > poster_ratio:
        map_h = max_map_h
        map_w = int(round(map_h * poster_ratio))
    else:
        map_w = max_map_w
        map_h = int(round(map_w / poster_ratio))

    map_x = (page_w - map_w) // 2
    map_y = map_top

    thumb = poster_img.resize((map_w, map_h), Image.Resampling.LANCZOS)
    page.paste(thumb, (map_x, map_y))

    # Overlay numbered A4 grid on thumbnail
    cell_w = map_w / cols
    cell_h = map_h / rows
    draw.rectangle([(map_x, map_y), (map_x + map_w, map_y + map_h)], outline=(40, 60, 100), width=5)

    for c in range(1, cols):
        gx = int(round(map_x + c * cell_w))
        draw.line([(gx, map_y), (gx, map_y + map_h)], fill=(40, 60, 100), width=4)
    for r in range(1, rows):
        gy = int(round(map_y + r * cell_h))
        draw.line([(map_x, gy), (map_x + map_w, gy)], fill=(40, 60, 100), width=4)

    page_idx = 1
    for r in range(rows):
        for c in range(cols):
            cx = int(round(map_x + (c + 0.5) * cell_w))
            cy = int(round(map_y + (r + 0.5) * cell_h))
            label = f"S{r + 1}-{c + 1} (#{page_idx})"
            bbox = draw.textbbox((0, 0), label, font=badge_font)
            tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
            box_pad_x, box_pad_y = mm_to_px(3, dpi), mm_to_px(2, dpi)
            draw.rounded_rectangle(
                [
                    (cx - tw // 2 - box_pad_x, cy - th // 2 - box_pad_y),
                    (cx + tw // 2 + box_pad_x, cy + th // 2 + box_pad_y),
                ],
                radius=mm_to_px(2, dpi),
                fill=(255, 255, 255),
                outline=(28, 48, 84),
                width=3,
            )
            draw.text((cx - tw // 2, cy - th // 2 - 2), label, fill=(28, 48, 84), font=badge_font)
            page_idx += 1

    # Instructions box
    inst_top = map_y + map_h + mm_to_px(14, dpi)
    draw.text((pad, inst_top), "Yazdırma ve Birleştirme Kılavuzu", fill=(28, 48, 84), font=heading_font)

    steps = [
        "1. Yazıcı ayarlarında mutlaka '%100 Gerçek Boyut' (Sayfaya Sığdır: KAPALI) seçeneğini kullanın.",
        "2. Bu ilk sayfa yalnızca birleştirme haritasıdır; baskı için 2. sayfadan son sayfaya kadar yazdırabilirsiniz.",
        "3. Her sayfanın kesikli çizgilerinden kesin. Sağ ve alt kenardaki şeritler yapıştırma (bindirme) payıdır.",
        "4. Parçaları yukarıdaki şemadaki Satır-Sütun (S1-1, S1-2...) sırasına göre üst üste hizalayıp yapıştırın.",
        "5. Daha dayanıklı bir okul panosu için 120-160 gr kâğıt kullanmanız veya PVC/laminasyon kaplamanız önerilir.",
    ]
    y_cursor = inst_top + mm_to_px(10, dpi)
    line_step = mm_to_px(9.5, dpi)
    for step in steps:
        draw.text((pad, y_cursor), step, fill=(45, 55, 72), font=body_font)
        y_cursor += line_step

    if brand:
        footer_text = f"{brand}  •  Kişisel ve okul içi eğitim kullanımı içindir."
        draw.text((pad, page_h - pad - mm_to_px(6, dpi)), footer_text, fill=(110, 120, 135), font=body_font)

    return page


def slice_poster_to_a4_pdf(
    input_path: Path,
    output_path: Path,
    cols: int,
    rows: int,
    orientation: str = "portrait",
    dpi: int = 300,
    margin_mm: float = 10.0,
    overlap_mm: float = 12.0,
    fit_mode: str = "contain",
    title: str = "İlkokul Rehberlik Panosu",
    brand: str = "",
    include_guide: bool = True,
) -> dict:
    a4_w_mm, a4_h_mm = A4_PORTRAIT_MM if orientation == "portrait" else A4_LANDSCAPE_MM

    page_w = mm_to_px(a4_w_mm, dpi)
    page_h = mm_to_px(a4_h_mm, dpi)
    margin_px = mm_to_px(margin_mm, dpi)
    overlap_px = mm_to_px(overlap_mm, dpi)

    # Printable content box on each A4 sheet
    printable_w = page_w - 2 * margin_px
    printable_h = page_h - 2 * margin_px

    # Net step per tile (excluding right/bottom glue overlap strip)
    step_w = printable_w - overlap_px
    step_h = printable_h - overlap_px
    if step_w <= 0 or step_h <= 0:
        raise ValueError("Kenar boşluğu ve yapıştırma payı A4 alanından büyük olamaz.")

    # Full assembled poster pixel size
    poster_w = cols * step_w + overlap_px
    poster_h = rows * step_h + overlap_px

    final_w_cm = (poster_w / dpi) * MM_PER_INCH / 10.0
    final_h_cm = (poster_h / dpi) * MM_PER_INCH / 10.0

    src_img = Image.open(input_path).convert("RGB")
    poster_img = fit_cover(src_img, poster_w, poster_h, mode=fit_mode)

    pages: List[Image.Image] = []
    if include_guide:
        pages.append(
            build_assembly_guide_page(
                poster_img=poster_img,
                page_w=page_w,
                page_h=page_h,
                cols=cols,
                rows=rows,
                title=title,
                brand=brand,
                final_w_cm=final_w_cm,
                final_h_cm=final_h_cm,
                dpi=dpi,
            )
        )

    label_font = load_turkish_font(mm_to_px(3.2, dpi), bold=True)
    glue_font = load_turkish_font(mm_to_px(2.8, dpi), bold=False)

    total_tiles = cols * rows
    tile_num = 1
    for r in range(rows):
        for c in range(cols):
            x0 = c * step_w
            y0 = r * step_h
            # Last column/row doesn't need extra glue overhang on the outer edge
            tile_w = printable_w if c < cols - 1 else step_w + overlap_px
            tile_h = printable_h if r < rows - 1 else step_h + overlap_px

            crop = poster_img.crop((x0, y0, x0 + tile_w, y0 + tile_h))

            sheet = Image.new("RGB", (page_w, page_h), (255, 255, 255))
            sheet.paste(crop, (margin_px, margin_px))
            draw = ImageDraw.Draw(sheet)

            # Outer dashed cut lines around the tile
            left_x = margin_px
            top_y = margin_px
            right_x = margin_px + tile_w
            bottom_y = margin_px + tile_h

            draw_dashed_line(draw, (left_x, top_y), (right_x, top_y))
            draw_dashed_line(draw, (left_x, bottom_y), (right_x, bottom_y))
            draw_dashed_line(draw, (left_x, top_y), (left_x, bottom_y))
            draw_dashed_line(draw, (right_x, top_y), (right_x, bottom_y))

            # Glue alignment inner guide lines (where next tile aligns)
            if c < cols - 1:
                align_x = margin_px + step_w
                draw_dashed_line(draw, (align_x, top_y), (align_x, bottom_y), color=(190, 90, 90), width=2)
                draw.text(
                    (align_x + mm_to_px(1.5, dpi), top_y + mm_to_px(3, dpi)),
                    "YAPIŞTIR",
                    fill=(175, 70, 70),
                    font=glue_font,
                )
            if r < rows - 1:
                align_y = margin_px + step_h
                draw_dashed_line(draw, (left_x, align_y), (right_x, align_y), color=(190, 90, 90), width=2)
                draw.text(
                    (left_x + mm_to_px(3, dpi), align_y + mm_to_px(1.5, dpi)),
                    "YAPIŞTIRMA PAYI",
                    fill=(175, 70, 70),
                    font=glue_font,
                )

            # Coordinate label in top margin
            coord_text = f"{title}  |  Parça {tile_num}/{total_tiles} (Satır {r + 1} - Sütun {c + 1})"
            draw.text((margin_px, max(4, margin_px // 4)), coord_text, fill=(90, 100, 115), font=label_font)

            pages.append(sheet)
            tile_num += 1

    output_path.parent.mkdir(parents=True, exist_ok=True)
    pages[0].save(
        output_path,
        "PDF",
        resolution=float(dpi),
        save_all=True,
        append_images=pages[1:],
    )

    return {
        "output": str(output_path),
        "total_pdf_pages": len(pages),
        "a4_tiles": total_tiles,
        "final_size_cm": (round(final_w_cm, 1), round(final_h_cm, 1)),
        "dpi": dpi,
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="İlkokul rehberlik panosunu A4 kes-birleştir 300 DPI PDF'e dönüştürür."
    )
    parser.add_argument("--input", required=True, type=Path, help="Kaynak yüksek çözünürlüklü pano görseli (PNG/JPG)")
    parser.add_argument("--output", required=True, type=Path, help="Çıktı PDF dosya yolu")
    parser.add_argument("--cols", type=int, default=3, help="Yatay A4 sütun sayısı (varsayılan: 3)")
    parser.add_argument("--rows", type=int, default=2, help="Dikey A4 satır sayısı (varsayılan: 2)")
    parser.add_argument(
        "--orientation",
        choices=["portrait", "landscape"],
        default="portrait",
        help="A4 yönü: portrait (dikey) veya landscape (yatay)",
    )
    parser.add_argument("--dpi", type=int, default=300, help="Baskı çözünürlüğü DPI (varsayılan: 300)")
    parser.add_argument("--margin-mm", type=float, default=10.0, help="Yazıcı kenar güvenlik payı mm (varsayılan: 10)")
    parser.add_argument("--overlap-mm", type=float, default=12.0, help="Yapıştırma binme payı mm (varsayılan: 12)")
    parser.add_argument(
        "--fit",
        choices=["contain", "cover"],
        default="contain",
        help="contain: görselin tamamını korur (önerilen); cover: tam doldurur/kırpar",
    )
    parser.add_argument("--title", default="İlkokul Rehberlik Panosu", help="Pano başlığı")
    parser.add_argument("--brand", default="", help="Alt bilgi marka/hesap adı")
    parser.add_argument("--no-guide", action="store_true", help="1. sayfa montaj haritasını ekleme")

    args = parser.parse_args()
    result = slice_poster_to_a4_pdf(
        input_path=args.input,
        output_path=args.output,
        cols=args.cols,
        rows=args.rows,
        orientation=args.orientation,
        dpi=args.dpi,
        margin_mm=args.margin_mm,
        overlap_mm=args.overlap_mm,
        fit_mode=args.fit,
        title=args.title,
        brand=args.brand,
        include_guide=not args.no_guide,
    )
    print(
        f"Hazır: {result['output']} | "
        f"Toplam PDF Sayfası: {result['total_pdf_pages']} ({result['a4_tiles']} A4 pano parçası) | "
        f"Birleşmiş Boyut: {result['final_size_cm'][0]}×{result['final_size_cm'][1]} cm @ {result['dpi']} DPI"
    )


if __name__ == "__main__":
    main()
