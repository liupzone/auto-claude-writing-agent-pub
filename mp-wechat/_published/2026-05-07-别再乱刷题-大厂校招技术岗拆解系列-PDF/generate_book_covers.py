#!/usr/bin/env python3
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path("/home/lpzone/auto-claude-writing-agent-pub")
BASE = ROOT / "mp-wechat" / "images" / "大厂校招技术栈公司拆分系列-封面母版-v1.png"
OUT_ROOT = ROOT / "mp-wechat" / "_published" / "2026-05-07-别再乱刷题-大厂校招技术岗拆解系列-PDF"
FONT_BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
FONT_REG = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"


BOOKS = [
    {
        "name": "00-总合集-封面图.png",
        "eyebrow": "CS攻城狮｜PDF 书系总合集",
        "title": "别再乱刷题",
        "subtitle": "大厂校招技术岗拆解系列",
        "desc": "29家公司 × 3篇横向对比｜先分线，再刷题，再投递",
        "top_fill": (8, 24, 44, 208),
        "bottom_fill": (252, 247, 240, 228),
        "eyebrow_fill": (145, 198, 238, 255),
        "title_fill": (245, 248, 252, 255),
        "desc_fill": (34, 52, 72, 255),
    },
    {
        "name": "01-互联网篇-封面图.png",
        "eyebrow": "CS攻城狮｜互联网篇",
        "title": "别再乱刷题",
        "subtitle": "互联网篇",
        "desc": "平台、电商、交易、内容公司到底该怎么拆开准备",
        "top_fill": (17, 33, 62, 214),
        "bottom_fill": (240, 246, 252, 226),
        "eyebrow_fill": (145, 198, 238, 255),
        "title_fill": (247, 250, 253, 255),
        "desc_fill": (28, 50, 84, 255),
    },
    {
        "name": "02-终端篇-封面图.png",
        "eyebrow": "CS攻城狮｜终端篇",
        "title": "别再乱刷题",
        "subtitle": "终端篇",
        "desc": "客户端、嵌入式、BSP、影像、端侧 AI 的准备方法",
        "top_fill": (36, 55, 24, 214),
        "bottom_fill": (245, 248, 236, 228),
        "eyebrow_fill": (183, 223, 165, 255),
        "title_fill": (248, 251, 246, 255),
        "desc_fill": (45, 69, 31, 255),
    },
    {
        "name": "03-自动驾驶机器人篇-封面图.png",
        "eyebrow": "CS攻城狮｜自动驾驶机器人篇",
        "title": "别再乱刷题",
        "subtitle": "自动驾驶机器人篇",
        "desc": "C++ 系统、感知、规划控制、平台工程、具身智能",
        "top_fill": (58, 20, 22, 214),
        "bottom_fill": (252, 242, 239, 228),
        "eyebrow_fill": (244, 184, 176, 255),
        "title_fill": (251, 247, 247, 255),
        "desc_fill": (88, 37, 33, 255),
    },
]


def draw_cover(spec: dict) -> None:
    img = Image.open(BASE).convert("RGBA")
    draw = ImageDraw.Draw(img, "RGBA")

    draw.rounded_rectangle((78, 70, 970, 380), radius=38, fill=spec["top_fill"])
    draw.rounded_rectangle((78, 402, 1085, 548), radius=28, fill=spec["bottom_fill"])

    eyebrow_font = ImageFont.truetype(FONT_REG, 24)
    title_font = ImageFont.truetype(FONT_BOLD, 92)
    subtitle_font = ImageFont.truetype(FONT_BOLD, 52)
    desc_font = ImageFont.truetype(FONT_BOLD, 30)

    draw.text((118, 92), spec["eyebrow"], font=eyebrow_font, fill=spec["eyebrow_fill"])
    draw.text((118, 132), spec["title"], font=title_font, fill=spec["title_fill"])
    draw.text((118, 254), spec["subtitle"], font=subtitle_font, fill=spec["title_fill"])
    draw.text((118, 444), spec["desc"], font=desc_font, fill=spec["desc_fill"])

    img.save(OUT_ROOT / spec["name"])


def main() -> None:
    OUT_ROOT.mkdir(parents=True, exist_ok=True)
    for spec in BOOKS:
        draw_cover(spec)


if __name__ == "__main__":
    main()
