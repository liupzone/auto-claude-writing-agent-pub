#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from __future__ import annotations

import math
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont


WIDTH = 1800
HEIGHT = 766
OUT_DIR = Path(__file__).resolve().parent
FONT_REGULAR = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
FONT_BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
FONT_MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"


COMPANIES = [
    {
        "name": "字节跳动",
        "short": "字节",
        "theme": ("#0B5CFF", "#00D1FF", "#07142B"),
        "focus": "算法硬实力 + 分布式系统深度",
        "badge": "连轴三面",
        "cards": ["TCP / Kafka", "分布式事务", "接雨水"],
        "code": ["consumer.commit()", "redis.lock(key)", "reverseList(head)"],
        "difficulty": 5,
    },
    {
        "name": "腾讯",
        "short": "腾讯",
        "theme": ("#00A870", "#2DD4BF", "#05251C"),
        "focus": "算法限时 + 真实业务场景题",
        "badge": "3题30分钟",
        "cards": ["DP", "BFS / DFS", "LRU"],
        "code": ["dp[i] = max(...)", "queue.append(node)", "cache.move_to_end(k)"],
        "difficulty": 5,
    },
    {
        "name": "阿里巴巴",
        "short": "阿里",
        "theme": ("#FF6A00", "#FACC15", "#2A1205"),
        "focus": "原理追问到源码和边界场景",
        "badge": "追问四层",
        "cards": ["HashMap", "JVM / GC", "Redis ZSet"],
        "code": ["resize()", "volatile Node[] table", "skiplist.level"],
        "difficulty": 5,
    },
    {
        "name": "美团",
        "short": "美团",
        "theme": ("#FFD100", "#F97316", "#271F04"),
        "focus": "全面基础 + SQL 手写实战",
        "badge": "SQL必练",
        "cards": ["epoll", "窗口函数", "AQS"],
        "code": ["rank() over(...)", "select ... group by", "EXPLAIN index"],
        "difficulty": 4,
    },
    {
        "name": "百度",
        "short": "百度",
        "theme": ("#2563EB", "#EF4444", "#061A3A"),
        "focus": "岗位分化：基础八股 / 论文深挖",
        "badge": "方向分叉",
        "cards": ["C++后端", "Spark SQL", "AI论文"],
        "code": ["tokenizer.encode()", "broadcast join", "epoll_wait(fd)"],
        "difficulty": 4,
    },
    {
        "name": "京东",
        "short": "京东",
        "theme": ("#E1251B", "#FB7185", "#2A0709"),
        "focus": "笔试偏难 + 实习经历深挖",
        "badge": "笔试门槛",
        "cards": ["优先队列", "树形DP", "慢接口排查"],
        "code": ["heapq.heappush(q)", "dp[u][state]", "traceId -> logs"],
        "difficulty": 4,
    },
    {
        "name": "B站",
        "short": "B站",
        "theme": ("#00A1D6", "#F472B6", "#062230"),
        "focus": "组别差异大：底层功力或全场景题",
        "badge": "SQL排名",
        "cards": ["GMP模型", "row_number", "日志系统"],
        "code": ["go func() {}", "dense_rank()", "Kafka -> ES"],
        "difficulty": 4,
    },
    {
        "name": "拼多多",
        "short": "拼多多",
        "theme": ("#E02D2D", "#FF7A45", "#2B0707"),
        "focus": "Go 框架底层 + 高并发系统设计",
        "badge": "高并发",
        "cards": ["pprof", "秒杀系统", "WebSocket"],
        "code": ["pprof.Lookup()", "etcd.Lease()", "goroutine pool"],
        "difficulty": 5,
    },
    {
        "name": "滴滴",
        "short": "滴滴",
        "theme": ("#FF7A00", "#FDE047", "#2A1802"),
        "focus": "Redis 分布式锁与缓存一致性",
        "badge": "看门狗机制",
        "cards": ["CAS", "延迟双删", "Watchdog"],
        "code": ["SET NX PX", "canal.subscribe()", "atomic.increment()"],
        "difficulty": 3,
    },
    {
        "name": "蚂蚁集团",
        "short": "蚂蚁",
        "theme": ("#1677FF", "#22C55E", "#061C3A"),
        "focus": "金融级一致性：发现、处置、回滚",
        "badge": "钱不能错",
        "cards": ["幂等", "对账", "补偿事务"],
        "code": ["order_id UNIQUE", "reconcile()", "retry with backoff"],
        "difficulty": 5,
    },
    {
        "name": "携程",
        "short": "携程",
        "theme": ("#2878FF", "#F59E0B", "#071832"),
        "focus": "基础扎实度检查，适合春招热身",
        "badge": "基础热身",
        "cards": ["GC机制", "DNS过程", "IOC / AOP"],
        "code": ["ClassLoader.load()", "DNS -> TCP -> HTTP", "BeanFactory"],
        "difficulty": 3,
    },
    {
        "name": "快手",
        "short": "快手",
        "theme": ("#FF4906", "#FBBF24", "#2A0C03"),
        "focus": "消息队列可靠性 + 容错处理",
        "badge": "异常兜底",
        "cards": ["MQ丢失", "异步下单", "Redis回滚"],
        "code": ["producer.send()", "dead letter queue", "retry.consume()"],
        "difficulty": 4,
    },
]


def font(size: int, bold: bool = False, mono: bool = False) -> ImageFont.FreeTypeFont:
    if mono:
        return ImageFont.truetype(FONT_MONO, size)
    return ImageFont.truetype(FONT_BOLD if bold else FONT_REGULAR, size)


def hex_to_rgb(value: str) -> tuple[int, int, int]:
    value = value.lstrip("#")
    return tuple(int(value[i : i + 2], 16) for i in (0, 2, 4))


def mix(a: tuple[int, int, int], b: tuple[int, int, int], t: float) -> tuple[int, int, int]:
    return tuple(int(a[i] * (1 - t) + b[i] * t) for i in range(3))


def with_alpha(color: str, alpha: int) -> tuple[int, int, int, int]:
    return (*hex_to_rgb(color), alpha)


def text_wh(draw: ImageDraw.ImageDraw, text: str, fnt: ImageFont.FreeTypeFont) -> tuple[int, int]:
    box = draw.textbbox((0, 0), text, font=fnt)
    return box[2] - box[0], box[3] - box[1]


def draw_fit_text(
    draw: ImageDraw.ImageDraw,
    xy: tuple[int, int],
    text: str,
    max_width: int,
    size: int,
    fill: str | tuple[int, int, int, int],
    *,
    bold: bool = False,
    anchor: str = "la",
    min_size: int = 24,
) -> None:
    current = size
    while current > min_size:
        fnt = font(current, bold=bold)
        if text_wh(draw, text, fnt)[0] <= max_width:
            draw.text(xy, text, font=fnt, fill=fill, anchor=anchor)
            return
        current -= 2
    draw.text(xy, text, font=font(current, bold=bold), fill=fill, anchor=anchor)


def rounded_panel(
    layer: Image.Image,
    box: tuple[int, int, int, int],
    fill: tuple[int, int, int, int],
    outline: tuple[int, int, int, int] | None = None,
    width: int = 2,
    radius: int = 36,
) -> None:
    d = ImageDraw.Draw(layer, "RGBA")
    d.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def draw_background(base: Image.Image, company: dict, index: int) -> None:
    primary, accent, dark = company["theme"]
    p = hex_to_rgb(primary)
    a = hex_to_rgb(accent)
    d = hex_to_rgb(dark)
    draw = ImageDraw.Draw(base, "RGBA")

    for y in range(HEIGHT):
        t = y / HEIGHT
        row_color = mix(mix(d, p, 0.26), mix(d, a, 0.18), t)
        draw.line((0, y, WIDTH, y), fill=(*row_color, 255))

    glow = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow, "RGBA")
    rng = random.Random(20260311 + index)
    for _ in range(18):
        x = rng.randint(-140, WIDTH + 120)
        y = rng.randint(-120, HEIGHT + 100)
        r = rng.randint(60, 230)
        color = primary if rng.random() > 0.45 else accent
        gd.ellipse((x - r, y - r, x + r, y + r), fill=with_alpha(color, rng.randint(18, 56)))
    glow = glow.filter(ImageFilter.GaussianBlur(35))
    base.alpha_composite(glow)

    for x in range(0, WIDTH, 78):
        draw.line((x, 0, x, HEIGHT), fill=(255, 255, 255, 13), width=1)
    for y in range(0, HEIGHT, 78):
        draw.line((0, y, WIDTH, y), fill=(255, 255, 255, 11), width=1)

    for i in range(11):
        x = 1050 + i * 68
        y = 30 + int(math.sin(i * 1.3 + index) * 28)
        draw.line((x, y, x + 180, y + 120), fill=(255, 255, 255, 23), width=2)


def draw_pill(
    draw: ImageDraw.ImageDraw,
    xy: tuple[int, int],
    text: str,
    *,
    fill: tuple[int, int, int, int],
    text_fill: str = "#FFFFFF",
    border: tuple[int, int, int, int] | None = None,
    size: int = 30,
) -> tuple[int, int, int, int]:
    fnt = font(size, bold=True)
    w, h = text_wh(draw, text, fnt)
    x, y = xy
    box = (x, y, x + w + 46, y + h + 26)
    draw.rounded_rectangle(box, radius=24, fill=fill, outline=border, width=2)
    draw.text((x + 23, y + 12), text, font=fnt, fill=text_fill, anchor="la")
    return box


def draw_code_window(draw: ImageDraw.ImageDraw, company: dict) -> None:
    primary, accent, _ = company["theme"]
    box = (1050, 488, 1660, 682)
    draw.rounded_rectangle(box, radius=26, fill=(4, 12, 28, 178), outline=(255, 255, 255, 56), width=2)
    draw.rounded_rectangle((1070, 514, 1640, 548), radius=14, fill=(255, 255, 255, 26))
    for x, color in [(1095, "#FF5F57"), (1125, "#FFBD2E"), (1155, "#28C840")]:
        draw.ellipse((x, 526, x + 13, 539), fill=color)

    mono = font(25, mono=True)
    y = 570
    for line in company["code"]:
        draw.text((1096, y), line, font=mono, fill=(235, 246, 255, 220))
        draw.line((1096, y + 34, 1096 + min(430, len(line) * 18), y + 34), fill=with_alpha(accent, 90), width=3)
        y += 36


def draw_right_cards(draw: ImageDraw.ImageDraw, company: dict) -> None:
    primary, accent, _ = company["theme"]
    x0 = 1058
    y0 = 138
    cards = company["cards"]
    for i, label in enumerate(cards):
        x = x0 + (i % 2) * 198
        y = y0 + i * 86
        w = 390
        h = 112
        fill = (255, 255, 255, 34 + i * 8)
        outline = with_alpha(accent if i == 1 else primary, 120)
        draw.rounded_rectangle((x, y, x + w, y + h), radius=30, fill=fill, outline=outline, width=2)
        draw.ellipse((x + 24, y + 25, x + 82, y + 83), fill=with_alpha(accent, 180))
        draw.text((x + 53, y + 55), str(i + 1), font=font(28, bold=True), fill="#07111F", anchor="mm")
        draw_fit_text(draw, (x + 104, y + 32), label, 250, 36, "#FFFFFF", bold=True)
        draw.text((x + 105, y + 75), "面试高频考点", font=font(22), fill=(255, 255, 255, 160), anchor="la")

    nodes = [(1126, 420), (1248, 388), (1370, 430), (1498, 386), (1612, 430)]
    for a, b in zip(nodes, nodes[1:]):
        draw.line((a[0], a[1], b[0], b[1]), fill=with_alpha(accent, 148), width=4)
    for i, (x, y) in enumerate(nodes):
        r = 22 + (i % 2) * 4
        draw.ellipse((x - r, y - r, x + r, y + r), fill=with_alpha(primary if i % 2 else accent, 210))
        draw.ellipse((x - 8, y - 8, x + 8, y + 8), fill=(255, 255, 255, 220))


def draw_title_block(draw: ImageDraw.ImageDraw, company: dict, index: int) -> None:
    primary, accent, _ = company["theme"]
    draw.rounded_rectangle((74, 70, 998, 696), radius=52, fill=(255, 255, 255, 235), outline=(255, 255, 255, 110), width=3)
    draw.rounded_rectangle((103, 99, 969, 667), radius=42, outline=with_alpha(primary, 80), width=2)

    draw_pill(
        draw,
        (128, 126),
        f"大厂面经全攻略 Vol.1  ·  {index:02d}/12",
        fill=with_alpha(primary, 238),
        size=27,
    )

    title_size = 105 if len(company["name"]) <= 4 else 92
    draw_fit_text(draw, (130, 276), company["name"], 770, title_size, "#101828", bold=True)
    draw.text((132, 397), "后端面经", font=font(82, bold=True), fill="#101828", anchor="la")

    draw.rounded_rectangle((132, 510, 915, 516), radius=3, fill=with_alpha(accent, 220))
    draw_fit_text(draw, (132, 545), company["focus"], 790, 39, "#334155", bold=True)

    difficulty = "★" * company["difficulty"] + "☆" * (5 - company["difficulty"])
    draw_pill(draw, (132, 606), company["badge"], fill=with_alpha(accent, 225), text_fill="#07111F", size=28)
    draw.text((352, 627), f"难度 {difficulty}", font=font(29, bold=True), fill=primary, anchor="la")


def draw_cover(company: dict, index: int) -> Image.Image:
    base = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 255))
    draw_background(base, company, index)

    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay, "RGBA")
    primary, accent, _ = company["theme"]

    draw.rounded_rectangle((1018, 92, 1704, 696), radius=60, fill=(255, 255, 255, 32), outline=(255, 255, 255, 55), width=2)
    draw.arc((934, 20, 1776, 862), start=204, end=338, fill=with_alpha(accent, 120), width=5)
    draw.arc((1025, 96, 1685, 756), start=196, end=330, fill=with_alpha(primary, 130), width=3)
    draw.text((1665, 114), company["short"], font=font(56, bold=True), fill=(255, 255, 255, 62), anchor="ra")

    draw_right_cards(draw, company)
    draw_code_window(draw, company)
    draw_title_block(draw, company, index)

    base.alpha_composite(overlay)
    return base.convert("RGB")


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for index, company in enumerate(COMPANIES, start=1):
        image = draw_cover(company, index)
        out = OUT_DIR / f"{index:02d}-{company['name']}-后端面经封面.png"
        image.save(out, optimize=True)
        print(out)


if __name__ == "__main__":
    main()
