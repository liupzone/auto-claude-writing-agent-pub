#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
小红书竖版轮播图模板

用法：
1. 复制本文件到新的主题目录，例如 `xhs/某篇主题/generate_xhs.py`
2. 修改 `TITLE`、`OUT_DIR`、`SLIDES`
3. 如需二维码页，修改 `QR_PATH` 并启用 `slide_qr_page()`
4. 运行：
   python3 generate_xhs.py
"""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import textwrap
import zipfile

W, H = 1792, 2400
FONT = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
TITLE = "请替换成你的主题"
OUT_DIR = Path("/home/lpzone/auto-claude-writing-agent-pub/xhs/请替换主题目录")
QR_PATH = Path("/home/lpzone/auto-claude-writing-agent-pub/知识星球/知识星球二维码.jpg")

BG = "#f7efd8"
PAPER = "#fffaf0"
TEXT = "#3b2418"
SUBTLE = "#6e5a4c"
LINE = "#704c3b"
BLUE = "#dbeafe"
GREEN = "#dcfce7"
YELLOW = "#fef3c7"
RED = "#fee2e2"
CTA = "#8dbc74"


def font(size):
    return ImageFont.truetype(FONT, size=size)


def create_canvas(bg=BG):
    img = Image.new("RGB", (W, H), bg)
    draw = ImageDraw.Draw(img)
    return img, draw


def rounded(draw, box, fill, outline=LINE, width=6, radius=42):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def dashed_box(draw, box, radius=36, dash=20, gap=14, fill=None, outline=LINE, width=6):
    x1, y1, x2, y2 = box
    if fill:
        draw.rounded_rectangle(box, radius=radius, fill=fill)
    x = x1 + radius
    while x < x2 - radius:
        draw.line((x, y1, min(x + dash, x2 - radius), y1), fill=outline, width=width)
        draw.line((x, y2, min(x + dash, x2 - radius), y2), fill=outline, width=width)
        x += dash + gap
    y = y1 + radius
    while y < y2 - radius:
        draw.line((x1, y, x1, min(y + dash, y2 - radius)), fill=outline, width=width)
        draw.line((x2, y, x2, min(y + dash, y2 - radius)), fill=outline, width=width)
        y += dash + gap


def center_text(draw, text, y, size, fill=TEXT, spacing=None):
    f = font(size)
    if spacing is None:
        spacing = max(12, int(size * 0.22))
    bbox = draw.multiline_textbbox((0, 0), text, font=f, spacing=spacing)
    tw = bbox[2] - bbox[0]
    draw.multiline_text(((W - tw) / 2, y), text, font=f, fill=fill, spacing=spacing, align="center")


def left_text(draw, text, xy, size, fill=TEXT, max_chars=None, spacing=10):
    if max_chars:
        wrapped = []
        for part in text.split("\n"):
            wrapped.append("\n".join(textwrap.wrap(part, width=max_chars, break_long_words=False)) if part else "")
        text = "\n".join(wrapped)
    draw.multiline_text(xy, text, font=font(size), fill=fill, spacing=spacing)


def draw_top_notebook(draw):
    rounded(draw, (70, 95, W - 70, H - 95), fill=PAPER, outline=LINE, width=7, radius=56)
    for i in range(8):
        cx = 170 + i * 190
        draw.ellipse((cx - 26, 30, cx + 26, 135), outline=LINE, width=7, fill="#f1eadb")
        draw.ellipse((cx - 12, 58, cx + 12, 110), outline=LINE, width=7, fill=BG)


def draw_footer_tag(draw, text):
    rounded(draw, (350, 1120, W - 350, 1240), fill=CTA, outline=CTA, width=0, radius=55)
    bbox = draw.textbbox((0, 0), text, font=font(72))
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    draw.text(((W - tw) / 2, 1120 + (120 - th) / 2 - 8), text, font=font(72), fill="white")


def save(img, name):
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    img.save(OUT_DIR / name, quality=95)


def slide_cover():
    img, draw = create_canvas()
    draw_top_notebook(draw)
    center_text(draw, "请替换封面标题", 360, 118)
    center_text(draw, "建议两行以内", 560, 110)
    draw_footer_tag(draw, "校招求职干货")
    left_text(draw, "这里放一句摘要：\n适合谁看 + 你想让他记住什么。", (230, 1980), 52, fill=TEXT, max_chars=18, spacing=12)
    save(img, f"{TITLE}-1.png")


def slide_card_page(title, blocks, filename):
    img, draw = create_canvas()
    center_text(draw, title, 110, 108)
    y = 360
    for block_title, body, bg in blocks:
        dashed_box(draw, (110, y, W - 110, y + 500), radius=40, fill=bg, outline=LINE, width=6)
        left_text(draw, block_title, (170, y + 55), 58, fill=TEXT)
        left_text(draw, body, (170, y + 170), 52, fill=TEXT, max_chars=18, spacing=16)
        y += 560
    save(img, filename)


def slide_qr_page():
    img, draw = create_canvas()
    draw_top_notebook(draw)
    center_text(draw, "资源领取页", 260, 112)
    center_text(draw, "扫码获取 / 进群 / 进星球", 430, 92)
    draw_footer_tag(draw, "扫码领取")

    dashed_box(draw, (120, 1260, W - 120, 2240), radius=42, fill="#fff9ef", outline=LINE, width=6)
    left_text(draw, "怎么领取？", (180, 1330), 62)
    left_text(draw, "1. 扫码\n2. 看置顶 / 入口\n3. 领取资源", (180, 1450), 52, max_chars=18, spacing=18)

    qr_img = Image.open(QR_PATH).convert("RGB")
    qr_w = 1080
    qr_h = int(qr_img.height * qr_w / qr_img.width)
    qr_img = qr_img.resize((qr_w, qr_h))
    card_x = (W - qr_w) // 2
    card_y = 1730
    rounded(draw, (card_x - 24, card_y - 24, card_x + qr_w + 24, card_y + qr_h + 24), fill="#e8deca", outline="#e8deca", width=0, radius=36)
    img.paste(qr_img, (card_x, card_y))
    save(img, f"{TITLE}-7.png")


def make_zip():
    zip_path = OUT_DIR.with_suffix(".zip")
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for file in sorted(OUT_DIR.glob("*.png")):
            zf.write(file, arcname=file.name)


def main():
    slide_cover()
    slide_card_page(
        "请替换第 2 张标题",
        [
            ("卡片 1 标题", "这里填内容", BLUE),
            ("卡片 2 标题", "这里填内容", YELLOW),
            ("卡片 3 标题", "这里填内容", GREEN),
        ],
        f"{TITLE}-2.png",
    )
    # 继续按需要扩展 slide_card_page / 自定义页面
    # slide_qr_page()
    make_zip()


if __name__ == "__main__":
    main()

