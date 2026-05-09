#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path
import json
import re
import unicodedata


ROOT = Path(__file__).resolve().parents[2]
SERIES_DIR = ROOT / "mp-wechat/_drafts/2026-05-08-职业规划问题拆解系列"
PUBLISHED_DIR = ROOT / "mp-wechat/_published/2026-05-08-职业规划问题拆解系列"
MANIFEST_PATH = SERIES_DIR / "manifest.json"
INDEX_PATH = SERIES_DIR / "15-核心精选精修目录-final.md"
PUBLISHED_INDEX_PATH = PUBLISHED_DIR / "15-核心精选精修目录-final.md"

PRIORITY_MARKERS = [
    "java","c++","cpp","嵌入式","qt","linux","音视频","非科班","转码","秋招","春招",
    "被裁","外包","已读不回","0实习","0项目","华为od","国企","大厂","考研失败","读研","本科","研一","研二"
]
PICKED_COUNT = (12, 14, 14)
STAGE_RE = re.compile(r"(大一|大二|大三|大四|研0|研一|研二|研三|本科|硕士|博士|工作\d+年)")


def has_any(text: str, keywords: list[str]) -> bool:
    text = text.lower()
    return any(k.lower() in text for k in keywords)


def normalize_title(title: str) -> str:
    title = unicodedata.normalize("NFKC", title)
    return re.sub(r"\s+", " ", title).strip()


def score(title: str) -> int:
    t = title.lower()
    s = 0
    for marker in PRIORITY_MARKERS:
        if marker in t:
            s += 5
    if any(x in t for x in ["怎么选", "还有机会", "怎么办", "值不值得", "要不要"]):
        s += 8
    if any(x in t for x in ["无实习", "0实习", "无项目", "0项目", "被裁", "已读不回", "秋招失利"]):
        s += 10
    return s


def load_manifest() -> list[dict]:
    return json.loads(MANIFEST_PATH.read_text())


def pick_items() -> list[dict]:
    manifest = load_manifest()
    sel1, sel2, sel3 = [], [], []
    for item in manifest:
        t = item["title"].lower()
        if any(k in t for k in ["java","c++","cpp","嵌入式"]) and any(w in t for w in ["还是","怎么选","哪个更好","该选哪条路","值不值得","要不要","该不该","怎么选择","vs"]):
            sel1.append(item)
        if item["primary_category"] == "转码与非科班" or any(m in t for m in ["转码","转行","非科班","跨专业","土木转","机械转","天坑"]):
            sel2.append(item)
        if item["frame"] == "求职困境题" or any(m in t for m in ["秋招失利","春招","补录","无实习","0实习","无项目","0项目","求职","找工作","没offer","无offer","秋招","面试不顺","全挂","挂了","已读不回","被裁","外包","出路","还有机会","面试寥寥无几","找不到工作"]):
            sel3.append(item)

    picked, seen = [], set()
    for group, limit in [
        (sorted(sel1, key=lambda x: score(x["title"]), reverse=True), PICKED_COUNT[0]),
        (sorted(sel2, key=lambda x: score(x["title"]), reverse=True), PICKED_COUNT[1]),
        (sorted(sel3, key=lambda x: score(x["title"]), reverse=True), PICKED_COUNT[2]),
    ]:
        cnt = 0
        for item in group:
            if item["index"] in seen:
                continue
            picked.append(item)
            seen.add(item["index"])
            cnt += 1
            if cnt >= limit:
                break
    return picked


def stage_sentence(title: str) -> str:
    m = STAGE_RE.search(title)
    if not m:
        return "你这个阶段最怕的不是没答案，而是一直在发散。"
    v = m.group(1)
    mapping = {
        "大一": "你现在还在大一，最大的优势其实是时间还够你试错，但也最容易被各种方向名词带偏。",
        "大二": "你现在大二，已经不是随便看看就行的阶段了，该开始把主线收住。",
        "大三": "你现在大三，再继续横跳，后面项目、实习和秋招都会一起乱。",
        "大四": "你现在大四，时间已经很贵，任何建议都得围着投递和上岸来讲。",
        "研0": "你现在刚入研，最怕的不是起点普通，而是把两三年学成碎片。",
        "研一": "你现在研一，其实是把方向收住、开始做证据链最关键的窗口。",
        "研二": "你现在研二，很多事不能只停留在想法层面了，得开始往结果收。",
        "研三": "你现在研三，任何建议如果不围着窗口期讲，基本都没意义。",
        "本科": "你现在还在本科阶段，真正值钱的不是想明白，而是先做出像样材料。",
        "硕士": "你现在已经是硕士阶段，问题通常不在于学历，而在于材料像不像岗位候选人。",
    }
    return mapping.get(v, f"你现在在 {v} 这个阶段，最怕的就是继续拖着不收主线。")


def opening_paragraphs(title: str) -> list[str]:
    t = title.lower()
    base = [stage_sentence(title)]
    if has_any(t, ["被裁", "外包", "已读不回", "无实习", "0实习", "无项目", "0项目"]):
        base.append("你现在这个问题，不是再听一个更漂亮的方向故事就能解决的。先把眼前最致命的卡点拆清楚，往往比重新换一个方向更重要。")
    elif has_any(t, ["java", "c++", "cpp", "嵌入式"]) and has_any(t, ["怎么选", "还是", "哪个更好"]):
        base.append("这种题最容易被网上口号带偏。真正该比的，从来不是名字谁更响，而是哪条线更能复用你现在手里的背景、项目和时间窗口。")
    else:
        base.append("很多职业规划题看着像在问方向，实际上是在问：我手里这点筹码，到底该怎么换下一步机会。")
    return base


def diagnosis_paragraphs(title: str) -> list[str]:
    t = title.lower()
    parts = []
    if has_any(t, ["java"]) and has_any(t, ["c++", "cpp"]):
        parts.append("Java 和 C++ 的差异，不只是岗位多不多，而是项目类型、补课周期、实习入口和面试追问会完全不同。你选的不是语言，而是一整套节奏。")
    if has_any(t, ["嵌入式"]):
        parts.append("嵌入式也不是避风港。它真正看的是你能不能接受板子、调试、Linux 环境、接口和系统问题，而不是只会写几段代码。")
    if has_any(t, ["转码", "非科班", "跨专业"]):
        parts.append("转码人最怕的，不是普通，而是既想补基础、又想冲最热方向、还想立刻上岸，最后三个目标互相打架。")
    if has_any(t, ["秋招", "春招", "被裁", "无实习", "0实习", "无项目", "0项目", "已读不回"]):
        parts.append("窗口期越近，越不能再用“我再看看”来拖。这个阶段最值钱的动作，是把问题拆成方向、项目、简历、投递和面试五层去逐个修。")
    if not parts:
        parts.append("你这个题最核心的，不是信息缺口，而是取舍。普通人真正吃亏的，往往不是不够努力，而是一直没有把主线收住。")
    return parts[:3]


def action_bullets(title: str) -> list[str]:
    t = title.lower()
    actions = [
        "先把主线收成 1 条，备选留 1 条，别再把所有可能性同时摊开。",
        "用目标岗位的 JD 倒推简历和项目，而不是先学一堆东西再看能投什么。",
    ]
    if has_any(t, ["无实习", "0实习", "无项目", "0项目"]):
        actions.append("优先补一个能说清问题、方案、调试过程和结果的项目。没有这个，后面所有努力都会很虚。")
    if has_any(t, ["被裁", "外包", "od"]):
        actions.append("先守住能迁移的经验，再补下一跳短板。别因为现状不好就把原来能用的东西全部推翻。")
    if has_any(t, ["java"]):
        actions.append("如果你最后走 Java，就把项目尽快做成后端链路：接口、数据库、缓存、部署，至少有一条讲得完整。")
    if has_any(t, ["c++", "cpp"]):
        actions.append("如果你继续走 C++，Linux、调试、工程项目和系统基础要一起补，别再停留在语法层。")
    if has_any(t, ["嵌入式", "qt", "linux", "驱动", "音视频"]):
        actions.append("垂直方向尤其怕材料一看就像课程作业，所以项目一定要尽量往真实工程感上靠。")
    return actions[:5]


def pitfall_bullets(title: str) -> list[str]:
    t = title.lower()
    bullets = [
        "别一焦虑就换方向。普通人最怕的不是起点低，而是一直在清空自己。",
        "别只囤课不做项目。没有输出，方向判断永远都不落地。",
    ]
    if has_any(t, ["java", "c++", "cpp"]):
        bullets.append("别把语言选择理解成身份选择。真正决定结果的，是你能不能把那条线补到像岗位候选人。")
    if has_any(t, ["秋招", "春招", "已读不回", "全挂"]):
        bullets.append("别把一次招聘季的结果直接等同于方向错了，先看是不是你的材料和节奏本身有问题。")
    return bullets[:4]


def final_line(title: str) -> str:
    t = title.lower()
    if has_any(t, ["被裁", "外包", "od"]):
        return "先别急着追求一步到位。能把自己重新拉回正常职业轨道，比短期去不了最理想的平台更重要。"
    if has_any(t, ["秋招", "春招", "无实习", "0实习", "无项目", "0项目"]):
        return "窗口期已经摆在这了。先把最短的板补起来，比继续抽象纠结方向更能救你。"
    return "别再把这个问题想得太大。把主线收住，把材料做实，把窗口期接上，事情就会开始往前动。"


def rewrite(item: dict) -> str:
    title = normalize_title(item["title"])
    raw_title = item["raw_title"]
    url = item["url"]
    lines = [
        f"# {title}",
        "",
        f"> 原始问题：[{raw_title}]({url})",
        "> 精修标签：核心精选",
        "",
        "这篇不是再给你一个通用模板答案，而是把这个问题里最该先处理的东西拎出来说。",
    ]

    def add_section(h: str, paragraphs: list[str] | None = None, bullets: list[str] | None = None) -> None:
        lines.extend(["", f"## {h}", ""])
        for p in paragraphs or []:
            lines.append(p)
            lines.append("")
        for b in bullets or []:
            lines.append(f"- {b}")

    add_section("先说我的判断", opening_paragraphs(title))
    add_section("为什么我会这么看", diagnosis_paragraphs(title))
    add_section("如果我是你，我接下来会这么做", bullets=action_bullets(title))
    add_section("这几个坑先别踩", bullets=pitfall_bullets(title))
    add_section("最后一句", [final_line(title)])
    return "\n".join(lines) + "\n"


def main() -> None:
    items = pick_items()
    for item in items:
        content = rewrite(item)
        (SERIES_DIR / item["filename"]).write_text(content, encoding="utf-8")
        (PUBLISHED_DIR / item["filename"]).write_text(content, encoding="utf-8")

    lines = [
        "# 核心精选精修目录",
        "",
        f"- 共 {len(items)} 篇",
        "- 这批是从前面三类精修稿里再往下挑出的代表题，做了第三轮精选压缩和增强。",
        "- 使用建议：如果你不想看太散，先从这 40 篇开始。",
        "",
    ]
    for item in items:
        lines.append(f"- [{item['title']}]({item['filename']})")
    content = "\n".join(lines) + "\n"
    INDEX_PATH.write_text(content, encoding="utf-8")
    PUBLISHED_INDEX_PATH.write_text(content, encoding="utf-8")
    print(f"refined_count={len(items)}")


if __name__ == "__main__":
    main()
