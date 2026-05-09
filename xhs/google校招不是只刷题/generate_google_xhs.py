#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import textwrap
import zipfile

W, H = 1792, 2400
OUT_DIR = Path("/home/lpzone/auto-claude-writing-agent-pub/xhs/google校招不是只刷题")
FONT = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
QR_PATH = Path("/home/lpzone/auto-claude-writing-agent-pub/知识星球/知识星球二维码.jpg")

BG = "#f7efd8"
PAPER = "#fffaf0"
TEXT = "#3b2418"
SUBTLE = "#6e5a4c"
LINE = "#704c3b"
GREEN = "#b8d79f"
BLUE = "#7bb6ff"
RED = "#ffb3aa"
YELLOW = "#ffe19a"
GOOGLE_BLUE = "#4285F4"
GOOGLE_RED = "#EA4335"
GOOGLE_YELLOW = "#FBBC05"
GOOGLE_GREEN = "#34A853"
GOOGLE_BLUE_LIGHT = "#dbeafe"
GOOGLE_RED_LIGHT = "#fee2e2"
GOOGLE_YELLOW_LIGHT = "#fef3c7"
GOOGLE_GREEN_LIGHT = "#dcfce7"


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
    # top
    x = x1 + radius
    while x < x2 - radius:
        draw.line((x, y1, min(x + dash, x2 - radius), y1), fill=outline, width=width)
        draw.line((x, y2, min(x + dash, x2 - radius), y2), fill=outline, width=width)
        x += dash + gap
    # left / right
    y = y1 + radius
    while y < y2 - radius:
        draw.line((x1, y, x1, min(y + dash, y2 - radius)), fill=outline, width=width)
        draw.line((x2, y, x2, min(y + dash, y2 - radius)), fill=outline, width=width)
        y += dash + gap


def center_text(draw, text, y, size, fill=TEXT, stroke=0, stroke_fill=None, spacing=None):
    f = font(size)
    if spacing is None:
        spacing = max(12, int(size * 0.22))
    bbox = draw.multiline_textbbox((0, 0), text, font=f, spacing=spacing, stroke_width=stroke)
    tw = bbox[2] - bbox[0]
    draw.multiline_text(
        ((W - tw) / 2, y),
        text,
        font=f,
        fill=fill,
        spacing=spacing,
        align="center",
        stroke_width=stroke,
        stroke_fill=stroke_fill or fill,
    )


def left_text(draw, text, xy, size, fill=TEXT, max_chars=None, spacing=10, stroke=0):
    if max_chars:
        wrapped = []
        for part in text.split("\n"):
            wrapped.append("\n".join(textwrap.wrap(part, width=max_chars, break_long_words=False)) if part else "")
        text = "\n".join(wrapped)
    draw.multiline_text(xy, text, font=font(size), fill=fill, spacing=spacing, stroke_width=stroke, stroke_fill=fill)


def box_center_text(draw, box, text, size, fill=TEXT):
    x1, y1, x2, y2 = box
    f = font(size)
    bbox = draw.textbbox((0, 0), text, font=f)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    draw.text((x1 + (x2 - x1 - tw) / 2, y1 + (y2 - y1 - th) / 2 - 4), text, font=f, fill=fill)


def title_chip(draw, text, x, y, w, color):
    rounded(draw, (x, y, x + w, y + 96), fill=color, outline=color, width=0, radius=48)
    bbox = draw.textbbox((0, 0), text, font=font(54))
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    draw.text((x + (w - tw) / 2, y + (96 - th) / 2 - 6), text, font=font(54), fill="white")


def draw_top_notebook(draw):
    rounded(draw, (70, 95, W - 70, H - 95), fill=PAPER, outline=LINE, width=7, radius=56)
    for i in range(8):
        cx = 170 + i * 190
        draw.ellipse((cx - 26, 30, cx + 26, 135), outline=LINE, width=7, fill="#f1eadb")
        draw.ellipse((cx - 12, 58, cx + 12, 110), outline=LINE, width=7, fill=BG)


def draw_footer_tag(draw, text):
    rounded(draw, (350, 1120, W - 350, 1240), fill="#8dbc74", outline="#8dbc74", width=0, radius=55)
    bbox = draw.textbbox((0, 0), text, font=font(72))
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    draw.text(((W - tw) / 2, 1120 + (120 - th) / 2 - 8), text, font=font(72), fill="white", stroke_width=2, stroke_fill="white")


def icon_bubble(draw, x, y, r, color):
    draw.ellipse((x - r, y - r, x + r, y + r), outline=color, width=10)
    draw.ellipse((x + r - 10, y - r - 52, x + r + 25, y - r - 18), outline=color, width=8)
    draw.ellipse((x + r + 34, y - r - 12, x + r + 56, y - r + 10), outline=color, width=7)


def save(img, name):
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    img.save(OUT_DIR / name, quality=95)


def slide_cover():
    img, draw = create_canvas()
    draw_top_notebook(draw)
    icon_bubble(draw, 360, 520, 145, "#b6a9e4")
    icon_bubble(draw, 1360, 830, 160, "#b6a9e4")

    center_text(draw, "谷歌校招", 380, 104, fill="black")
    center_text(draw, "不是只刷题", 575, 126, fill="black")
    draw_footer_tag(draw, "校招求职干货")

    # Simple lower infographic clusters
    # cluster 1
    draw.ellipse((220, 1420, 520, 1720), fill="#f5efe6", outline=LINE, width=5)
    draw.rectangle((405, 1425, 430, 1600), fill="#f0d25d", outline=LINE, width=3)
    draw.ellipse((295, 1685, 355, 1745), fill="#f0d25d", outline=LINE, width=3)
    draw.line((360, 1490, 360, 1640), fill=LINE, width=7)
    draw.ellipse((305, 1490, 415, 1600), outline=LINE, width=6)
    draw.rectangle((470, 1500, 690, 1710), fill="white", outline=LINE, width=5)
    left_text(draw, "题量", (510, 1545), 42, fill=TEXT)
    left_text(draw, "≠", (565, 1605), 58, fill=TEXT)
    left_text(draw, "上限", (505, 1665), 42, fill=TEXT)

    # cluster 2
    draw.ellipse((980, 1440, 1260, 1720), fill="#eef6ec", outline=LINE, width=5)
    draw.rectangle((1210, 1460, 1445, 1705), fill="white", outline=LINE, width=5)
    left_text(draw, "沟通", (1038, 1510), 54, fill=TEXT)
    left_text(draw, "代码", (1038, 1600), 54, fill=TEXT)
    left_text(draw, "行为面", (1205, 1760), 46, fill=TEXT)

    # cluster 3
    draw.ellipse((260, 1830, 470, 2040), fill="white", outline="#9fa0d7", width=6)
    draw.line((365, 1865, 365, 1935), fill=LINE, width=5)
    draw.line((365, 1935, 430, 1985), fill=LINE, width=5)
    draw.line((365, 1935, 320, 1980), fill=LINE, width=5)
    draw.rectangle((510, 1850, 710, 2050), fill="#fff6dc", outline=LINE, width=5)
    draw.line((560, 1900, 660, 1900), fill=LINE, width=5)
    draw.line((560, 1960, 660, 1960), fill=LINE, width=5)
    draw.line((560, 2020, 625, 2020), fill=LINE, width=5)

    left_text(draw, "26/27届 SWE / ML\n重点：算法深度 + 表达 + 裸写 + 行为面", (250, 2060), 50, fill=TEXT, max_chars=18, spacing=12, stroke=1)
    save(img, "google校招不是只刷题-1.png")


def slide_worth():
    img, draw = create_canvas(bg="#f7ecd7")
    center_text(draw, "值不值得冲 Google？", 90, 110, fill=TEXT)
    left_text(draw, "不是所有人都该把 Google 当主线。先看这 3 条。", (180, 235), 52, fill=SUBTLE, max_chars=18)

    boxes = [
        ("1. 算法基础已经不差", "树 / 图 / 链表 / 数组 / 字符串\n常规 Medium 基本能独立写\nHard 不会一看就彻底没法拆", GOOGLE_BLUE_LIGHT, GOOGLE_BLUE),
        ("2. 接受高门槛 + 低命中率", "流程更长，坑位更少\n更适合当“高上限机会”\n不要当成唯一主线", GOOGLE_YELLOW_LIGHT, GOOGLE_YELLOW),
        ("3. 愿意补表达和代码质量", "不只看能不能 AC\n还看你会不会拆问题、补边界\n代码是不是让人看得懂", GOOGLE_GREEN_LIGHT, GOOGLE_GREEN),
    ]

    y = 360
    for title, body, bgc, accent in boxes:
        dashed_box(draw, (110, y, W - 110, y + 500), radius=40, fill=bgc, outline=LINE, width=6)
        rounded(draw, (145, y + 35, W - 145, y + 115), fill=accent, outline=accent, width=0, radius=30)
        left_text(draw, title, (180, y + 45), 58, fill="white")
        left_text(draw, body, (175, y + 165), 52, fill=TEXT, max_chars=18, spacing=16)
        y += 575

    left_text(draw, "一句话：基础不稳时，Google 更适合“顺手投 + 顺手练”；\n基础比较扎实时，才值得重点冲。", (170, 2130), 52, fill=TEXT, max_chars=18, spacing=14)
    save(img, "google校招不是只刷题-2.png")


def slide_diff():
    img, draw = create_canvas(bg="#f8efde")
    center_text(draw, "Google 和国内大厂\n差别不只是题更难", 95, 112, fill=TEXT)
    left_text(draw, "真正拉开差距的，通常是下面 4 点。", (250, 285), 52, fill=SUBTLE)

    cards = [
        ("算法上限更高", "不是只会套路。\n要能先讲可行解，再一步步优化。", GOOGLE_BLUE, GOOGLE_BLUE_LIGHT, 120, 470),
        ("更看重表达过程", "安静想很久再说，不太吃香。\n边想边说，面试官才知道你卡在哪。", GOOGLE_GREEN, GOOGLE_GREEN_LIGHT, 920, 470),
        ("更容易暴露“离开 IDE 就不会写”", "自动补全一关，变量名、边界、索引就容易乱。", GOOGLE_YELLOW, GOOGLE_YELLOW_LIGHT, 120, 1130),
        ("行为面不是走过场", "协作、分歧推进、失败复盘、主动性，都会看。", GOOGLE_RED, GOOGLE_RED_LIGHT, 920, 1130),
    ]

    for title, body, accent, bgc, x, y in cards:
        rounded(draw, (x, y, x + 750, y + 510), fill=bgc, outline=LINE, width=6, radius=42)
        rounded(draw, (x + 35, y + 30, x + 715, y + 110), fill=accent, outline=accent, width=0, radius=26)
        left_text(draw, title, (x + 60, y + 42), 44, fill="white", max_chars=10)
        left_text(draw, body, (x + 55, y + 165), 48, fill=TEXT, max_chars=12, spacing=16)

    left_text(draw, "所以准备 Google，别只把精力放在“再多刷几题”上。\n表达、裸写稳定性、行为面，都是正经考点。", (210, 2050), 54, fill=TEXT, max_chars=18, spacing=16)
    save(img, "google校招不是只刷题-3.png")


def slide_tracks():
    img, draw = create_canvas(bg="#f7eedb")
    center_text(draw, "SWE 和 ML", 95, 108, fill=TEXT)
    center_text(draw, "准备重点不一样", 230, 96, fill=TEXT)
    left_text(draw, "底座都要有：算法 + 代码表达 + 边界意识", (245, 350), 46, fill=SUBTLE)

    rounded(draw, (120, 410, 820, 1840), fill="#e8f1ff", outline=LINE, width=6, radius=42)
    rounded(draw, (972, 410, 1672, 1840), fill="#eef9ef", outline=LINE, width=6, radius=42)
    rounded(draw, (160, 445, 780, 545), fill=GOOGLE_BLUE, outline=GOOGLE_BLUE, width=0, radius=32)
    rounded(draw, (1012, 445, 1632, 545), fill=GOOGLE_GREEN, outline=GOOGLE_GREEN, width=0, radius=32)
    box_center_text(draw, (160, 445, 780, 545), "SWE", 62, fill="white")
    box_center_text(draw, (1012, 445, 1632, 545), "ML", 62, fill="white")

    left_text(draw, "重点看 3 件事：\n\n1. 算法题能稳定写出来\n2. 代码能写得清楚\n3. follow-up 来了，能往工程化方向聊", (180, 640), 52, fill=TEXT, max_chars=12, spacing=18)
    left_text(draw, "常见追问：\n• 数据量上去怎么办\n• 并发安全怎么做\n• 功能扩展时结构怎么拆", (180, 1200), 48, fill=TEXT, max_chars=12, spacing=16)

    left_text(draw, "算法和编程能力还是底座。\n在这上面，再补 3 块：\n\n1. 深度学习基础\n2. 项目表达\n3. 研究 / 阅读能力", (1060, 640), 52, fill=TEXT, max_chars=12, spacing=18)
    left_text(draw, "别只准备八股。\n更要能讲清：\n• 为什么这么做\n• 指标怎么变\n• 失败过什么", (1060, 1280), 48, fill=TEXT, max_chars=12, spacing=16)

    dashed_box(draw, (110, 1835, W - 110, 2195), radius=38, fill="#fff9ef", outline=LINE, width=6)
    left_text(draw, "一句话总结", (170, 1890), 58, fill=TEXT)
    left_text(draw, "SWE 更像在看你是不是稳的工程师。\nML 则是在这个前提上，再看模型和研究深度。", (170, 1985), 44, fill=TEXT, max_chars=18, spacing=14)
    save(img, "google校招不是只刷题-4.png")


def slide_focus_and_habit():
    img, draw = create_canvas(bg="#f9efd9")
    center_text(draw, "刷题别铺太开\n先抓这几组能力", 90, 112, fill=TEXT)

    blocks = [
        ("① 设计类数据结构", "LRU / LFU / 297 / 642\n重点不是背模板，而是把抽象需求拆成结构。", GOOGLE_BLUE_LIGHT, GOOGLE_BLUE, 140, 420),
        ("② Trie / 图 / 字符串", "212 / 210 / 76 / 200\n题一变形，你还能继续拆，才算真会。", GOOGLE_GREEN_LIGHT, GOOGLE_GREEN, 140, 860),
        ("③ Hard 常客题型", "23 / 295 / 301 / 41 / 329\n堆、回溯、原地哈希、记忆化 DFS 要练熟。", GOOGLE_YELLOW_LIGHT, GOOGLE_YELLOW, 140, 1300),
    ]
    for title, body, bgc, accent, x, y in blocks:
        rounded(draw, (x, y, W - x, y + 340), fill=bgc, outline=LINE, width=6, radius=38)
        rounded(draw, (x + 28, y + 28, x + 540, y + 102), fill=accent, outline=accent, width=0, radius=25)
        left_text(draw, title, (x + 55, y + 38), 50, fill="white")
        left_text(draw, body, (x + 55, y + 145), 50, fill=TEXT, max_chars=18, spacing=16)

    dashed_box(draw, (120, 1735, W - 120, 2265), radius=42, fill="#fff9ef", outline=LINE, width=6)
    left_text(draw, "如果只改一个习惯：\n把“刷题”改成“做完整一道面试题”", (180, 1785), 60, fill=TEXT, max_chars=14, spacing=14)
    left_text(draw, "1. 先复述题意\n2. 先讲基础解，再讲怎么优化\n3. 变量名写清楚\n4. 写完主动补边界和复杂度", (220, 1960), 52, fill=TEXT, max_chars=16, spacing=18)
    save(img, "google校招不是只刷题-5.png")


def slide_30days():
    img, draw = create_canvas(bg="#f8eedc")
    center_text(draw, "30 天怎么冲\nGoogle 校招", 90, 112, fill=TEXT)
    left_text(draw, "基础刷题积累已经有一轮时，可以这么排。", (300, 270), 50, fill=SUBTLE)

    weeks = [
        ("第 1 周", "把底座拉齐", "树 / 链表 / 数组 / 字符串\n重做高频题\n每题强制讲思路", GOOGLE_BLUE, GOOGLE_BLUE_LIGHT),
        ("第 2 周", "专项啃核心题型", "Trie / 图搜索 / 设计题\nLRU / LFU / 297 / 212 / 76 / 210", GOOGLE_GREEN, GOOGLE_GREEN_LIGHT),
        ("第 3 周", "SWE / ML 分线补强", "SWE：设计追问、代码可读性\nML：DL基础、项目表达、实验解释", GOOGLE_YELLOW, GOOGLE_YELLOW_LIGHT),
        ("第 4 周", "模拟面试 + 行为面", "2~4 次完整模拟\n5~8 个真实故事\n复盘最容易崩的点", GOOGLE_RED, GOOGLE_RED_LIGHT),
    ]
    y = 400
    for i, (wk, title, body, accent, bgc) in enumerate(weeks):
        rounded(draw, (150, y, W - 150, y + 360), fill=bgc, outline=LINE, width=6, radius=40)
        rounded(draw, (185, y + 35, 445, y + 110), fill=accent, outline=accent, width=0, radius=24)
        left_text(draw, wk, (220, y + 44), 48, fill="white")
        left_text(draw, title, (500, y + 35), 58, fill=TEXT)
        left_text(draw, body, (500, y + 125), 48, fill=TEXT, max_chars=18, spacing=16)
        y += 445

    left_text(draw, "最后一句：真正拉开差距的，不只是题量。\n而是你有没有把自己练成“会解题的工程师”。", (210, 2210), 56, fill=TEXT, max_chars=18, spacing=14)
    save(img, "google校招不是只刷题-6.png")


def slide_bundle_qr():
    img, draw = create_canvas(bg="#f7eed8")
    draw_top_notebook(draw)

    center_text(draw, "offer直通车", 250, 118, fill=TEXT)
    center_text(draw, "校招大礼包获取", 430, 110, fill=TEXT)
    draw_footer_tag(draw, "扫码进星球")

    dashed_box(draw, (120, 1260, W - 120, 2240), radius=42, fill="#fff9ef", outline=LINE, width=6)
    left_text(draw, "怎么领取？", (180, 1330), 62, fill=TEXT)
    left_text(
        draw,
        "1. 扫码进入「CS攻城狮」知识星球\n2. 进入后看置顶内容 / 资源入口\n3. 找到校招大礼包和 offer 直通车",
        (180, 1450),
        50,
        fill=TEXT,
        max_chars=18,
        spacing=18,
    )

    qr_img = Image.open(QR_PATH).convert("RGB")
    qr_w = 1080
    qr_h = int(qr_img.height * qr_w / qr_img.width)
    qr_img = qr_img.resize((qr_w, qr_h))

    card_x = (W - qr_w) // 2
    card_y = 1730
    rounded(draw, (card_x - 24, card_y - 24, card_x + qr_w + 24, card_y + qr_h + 24), fill="#e8deca", outline="#e8deca", width=0, radius=36)
    img.paste(qr_img, (card_x, card_y))

    left_text(draw, "备注：这是资源获取页，适合放在轮播最后一张。", (220, 2160), 44, fill=SUBTLE, max_chars=18, spacing=14)
    save(img, "google校招不是只刷题-7.png")


def make_zip():
    zip_path = OUT_DIR.with_suffix(".zip")
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for file in sorted(OUT_DIR.glob("google校招不是只刷题-*.png")):
            zf.write(file, arcname=file.name)
    print(f"zip created: {zip_path}")


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    slide_cover()
    slide_worth()
    slide_diff()
    slide_tracks()
    slide_focus_and_habit()
    slide_30days()
    slide_bundle_qr()
    make_zip()


if __name__ == "__main__":
    main()
