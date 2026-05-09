#!/usr/bin/env python3
from __future__ import annotations

import json
import re
import unicodedata
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SERIES_DIR = ROOT / "mp-wechat/_drafts/2026-05-08-职业规划问题拆解系列"
PUBLISHED_DIR = ROOT / "mp-wechat/_published/2026-05-08-职业规划问题拆解系列"
MANIFEST_PATH = SERIES_DIR / "manifest.json"
INDEX_PATH = SERIES_DIR / "12-CppJava嵌入式方向选择精修目录-final.md"
PUBLISHED_INDEX_PATH = PUBLISHED_DIR / "12-CppJava嵌入式方向选择精修目录-final.md"

KEYWORDS = ["java", "c++", "cpp", "嵌入式"]
CHOICE_MARKERS = ["还是", "怎么选", "哪个更好", "该选哪条路", "值不值得", "要不要", "该不该", "怎么选择", "vs"]

ENGINEERING_BG = [
    "通信", "电子", "控制", "自动化", "机械", "测绘", "物联网", "车载", "无人机",
    "芯片", "嵌入式", "单片机", "驱动", "linux", "qt", "音视频", "图形", "fpga", "存储", "网络",
]

URGENT_MARKERS = ["秋招", "春招", "找工作", "offer", "实习", "上岸", "补录", "明年", "半年", "一个月", "三个月"]
WEAK_MARKERS = ["无实习", "0实习", "无项目", "0项目", "基础薄弱", "零基础", "不会", "摆烂", "全挂", "面试不顺"]
JOB_MARKERS = ["大厂", "国企", "外企", "od", "华为od", "高校", "运营商", "中科院", "新加坡", "香港"]
PROJECT_MARKERS = ["qt", "linux", "c++", "cpp", "java", "音视频", "图形", "驱动", "stm32", "fpga", "ros", "算法", "ai", "cv", "nlp"]
STAGE_RE = re.compile(r"(大一|大二|大三|大四|研0|研一|研二|研三|本科|硕士|博士|工作\d+年|毕业)")


def has_any(text: str, keywords: list[str]) -> bool:
    lower = text.lower()
    return any(k.lower() in lower for k in keywords)


def hits(text: str, keywords: list[str], limit: int = 3) -> list[str]:
    lower = text.lower()
    result: list[str] = []
    for keyword in keywords:
        if keyword.lower() in lower and keyword not in result:
            result.append(keyword)
        if len(result) >= limit:
            break
    return result


def normalize_title(title: str) -> str:
    title = unicodedata.normalize("NFKC", title)
    return re.sub(r"\s+", " ", title).strip()


def select_items() -> list[dict]:
    manifest = json.loads(MANIFEST_PATH.read_text())
    selected: list[dict] = []
    for item in manifest:
        title = item["title"].lower()
        if any(k in title for k in KEYWORDS) and any(m in title for m in CHOICE_MARKERS):
            selected.append(item)
    return selected


def stage_text(title: str) -> str:
    m = STAGE_RE.search(title)
    if not m:
        return "你现在这个阶段"
    v = m.group(1)
    mapping = {
        "大一": "你现在还在大一，试错成本其实很低",
        "大二": "你现在是大二，已经该开始收主线了",
        "大三": "你现在大三，时间已经不算特别宽裕",
        "大四": "你现在大四，真正重要的是能不能尽快拿出投递材料",
        "研0": "你现在刚入研，最重要的是别把两年时间学散了",
        "研一": "你现在研一，其实是做方向取舍最关键的阶段",
        "研二": "你现在研二，已经不能只停留在想法层面了",
        "研三": "你现在研三，所有建议都必须围着窗口期来",
        "本科": "你现在以本科阶段为主，最值钱的是尽快把证据链做出来",
        "硕士": "你现在已经是硕士阶段，方向判断要更看岗位入口",
        "博士": "你现在如果还在考虑方向，就一定要把时间成本算进去",
    }
    return mapping.get(v, f"你现在在 {v} 这个阶段")


def build_opening(title: str) -> list[str]:
    title_lower = title.lower()
    if has_any(title_lower, ["java"]) and has_any(title_lower, ["c++", "cpp"]):
        if has_any(title_lower, ENGINEERING_BG):
            return [
                "如果只让我给一个倾向，我大概率会劝你先别急着从 C++ 这条线跳走。",
                "原因很简单：你题目里的背景，本来就更容易和 Linux、设备侧、系统侧、音视频、车端这些岗位接起来。这个时候如果为了听起来“岗位更多”去硬转 Java，很多原本能讲的东西会立刻失效。",
            ]
        if has_any(title_lower, URGENT_MARKERS) and has_any(title_lower, WEAK_MARKERS):
            return [
                "如果你现在最优先的是尽快找工作，我会更偏向 Java / 后端。",
                "不是因为 Java 天生比 C++ 好，而是因为对多数普通人来说，Java 的学习路径、项目套路和投递入口更直。你如果已经时间很紧，别再给自己选一条更长的补课线。",
            ]
        return [
            "这类题别按网上那种“Java 岗多”“C++ 更有壁垒”的二极管说法来选。",
            "真正该看的是：哪条线更能复用你现在手里的课程、项目、实习和专业背景。普通人做选择，最大的优势不是选了最强方向，而是选了最容易持续积累的方向。",
        ]
    if has_any(title_lower, ["嵌入式"]) and has_any(title_lower, ["java"]):
        if has_any(title_lower, ENGINEERING_BG):
            return [
                "如果你的专业和经历本来就偏通信、电子、控制、机械、物联网这类，我会更偏向嵌入式这边。",
                "原因不是嵌入式更高贵，而是你的已有背景在这条线上更容易形成优势。你过去学过的硬件、系统、调试经验，在后端那条路上往往很难直接兑现。",
            ]
        return [
            "嵌入式和 Java 后端不是“一个偏硬一个偏软”这么简单。",
            "它们对应的是两套完全不同的项目、面试和成长路径。你如果只是因为听说某一边更稳就过去，最后大概率是两边都学不成形。",
        ]
    if has_any(title_lower, ["嵌入式"]) and has_any(title_lower, ["c++", "cpp"]):
        return [
            "这类题表面上是在选语言，实际上是在选岗位入口。",
            "如果你说的是嵌入式应用层、车端软件、设备软件，那 C++ 和嵌入式本来就不是互斥关系；真正要分的，是你更偏系统底层，还是偏产品应用层。",
        ]
    return [
        "你这个问题里最容易做错的一件事，就是先被方向名字吓住。",
        "真正该比较的，从来不是名字谁更响，而是哪条路更适合你当前这个阶段、这份背景和这点时间。",
    ]


def build_reasoning(title: str) -> list[str]:
    school = hits(title, ["985", "211", "双非", "中九", "C9", "华五", "二本", "三本", "民办"], 2)
    domains = hits(title, PROJECT_MARKERS, 4)
    constraints = hits(title, WEAK_MARKERS + URGENT_MARKERS + JOB_MARKERS, 4)

    pieces: list[str] = []
    intro = stage_text(title)
    if school or domains or constraints:
        segment = []
        if school:
            segment.append("背景里有 " + "、".join(school))
        if domains:
            segment.append("手里已经碰过 " + "、".join(domains))
        if constraints:
            segment.append("当前还得面对 " + "、".join(constraints))
        pieces.append(intro + "，再加上" + "，".join(segment) + "。")
    else:
        pieces.append(intro + "，所以现在比“听谁说得更热血”更重要的，是把主线尽快收住。")

    if has_any(title, ["java"]) and has_any(title, ["c++", "cpp"]):
        pieces.append("Java 和 C++ 真正的差异，不只是语法和岗位数量，而是你后面做项目、准备面试、选择实习入口时，整套节奏都会不同。你要选的是一套更容易滚雪球的节奏。")
    if has_any(title, ["嵌入式"]) and has_any(title, ["java"]):
        pieces.append("嵌入式看起来更垂直，但不是避风港；Java 看起来更大众，也不是万能药。你如果对板子、调试、系统问题没耐心，硬上嵌入式会很痛苦；如果你对业务系统和后端链路毫无兴趣，硬学 Java 也会很拧巴。")
    if has_any(title, ["国企", "外企", "大厂", "od", "offer"]):
        pieces.append("另外你题目里还带着平台选择的信息。这个时候千万别只看公司名字，岗位内容、成长环境和下一跳识别度往往更重要。")

    return pieces[:3]


def build_suggestion(title: str) -> list[str]:
    title_lower = title.lower()
    points: list[str] = []

    if has_any(title_lower, ["java"]) and has_any(title_lower, ["c++", "cpp"]):
        if has_any(title_lower, ENGINEERING_BG):
            points.append("如果你现有项目和专业背景明显更偏系统、设备、Linux、音视频、车端，那就守住 C++ 主线，不要为了听说 Java 岗多就把原来的积累直接清零。")
            points.append("更具体一点，你应该优先找和自己背景最近的入口，比如 Linux C++、音视频、设备软件、嵌入式应用层，而不是上来就盯着“所有 C++ 岗”。")
        else:
            points.append("如果你现在几乎没有像样项目，目标又是尽快找一份业务研发工作，那先走 Java / 后端会更现实。因为你能更快做出能投递的项目，也更容易形成面试闭环。")
            points.append("但你要接受一个前提：这是先上岸，再扩技术宽度，不是选一个听起来最有面子的长期方向。")

    if has_any(title_lower, ["嵌入式"]) and has_any(title_lower, ["java"]):
        points.append("如果你对硬件、调试、Linux 环境、设备端问题并不排斥，而且专业背景也能接上，那嵌入式值得继续压。反过来，如果你只是把嵌入式当成“没那么卷”的传说，那最好别去。")
        points.append("如果你更在意短期上岸速度，且对业务系统、接口、数据库、中间件不反感，那 Java / 后端通常更容易在 3 到 6 个月里补出像样材料。")

    if has_any(title_lower, ["嵌入式"]) and has_any(title_lower, ["c++", "cpp"]):
        points.append("别把“嵌入式”和“C++”当成对立面。你真正该区分的是：你想做 MCU / 裸机 / 驱动 / BSP，还是做 Linux 应用层 / 设备侧软件 / 车端应用。")
        points.append("如果你已经碰过 Linux、Qt、设备通信、驱动调试，那就优先把这条线讲深，不要再去横跳学完全不同的栈。")

    points.append("无论最后选哪边，都先把方向收成 1 条主线 + 1 条备选，不要继续三边都摸。普通人最怕的就是每条线都学过一点，但没有一条能拿去投递。")
    if has_any(title_lower, URGENT_MARKERS):
        points.append("如果时间已经很紧，接下来 2 到 3 个月就只围着这条主线补项目、改简历、投实习，不要每周换一次方向。")
    if has_any(title_lower, WEAK_MARKERS):
        points.append("如果你现在实习和项目都弱，那优先级不是继续争方向，而是先做出一个能讲清楚问题、方案、调试过程和结果的项目。")

    uniq: list[str] = []
    for p in points:
        if p not in uniq:
            uniq.append(p)
    return uniq[:4]


def build_pitfalls(title: str) -> list[str]:
    points = [
        "别因为听说某个方向岗位多，就把原来最能复用的积累全部推翻。",
        "别继续用“我两个都学一点”来自我安慰。招聘时这通常等于两个方向都不够像。",
    ]
    if has_any(title, ["嵌入式"]):
        points.append("别把嵌入式想成避风港。你如果不喜欢板子、调试、系统环境，进去只会越做越痛苦。")
    if has_any(title, ["java"]):
        points.append("别把 Java 想成低门槛万能解。项目、数据库、接口、并发这些东西，一样要补到能说透。")
    if has_any(title, ["c++", "cpp"]):
        points.append("别把 C++ 只学成一门语法课。Linux、调试、工程项目和系统基础不补，最后很难转成岗位竞争力。")
    if has_any(title, ["offer", "国企", "大厂", "od"]):
        points.append("别只盯平台名字。岗位内容、成长速度和下一跳识别度，比 logo 更值钱。")

    uniq: list[str] = []
    for p in points:
        if p not in uniq:
            uniq.append(p)
    return uniq[:4]


def build_final_line(title: str) -> str:
    if has_any(title, ["java"]) and has_any(title, ["c++", "cpp"]):
        return "最后一句话：别问哪门语言更厉害，先问哪门语言更适合你现在这份背景和这段窗口期。普通人真正能走出来的，往往不是理论上最优的，而是能持续积累下去的。"
    if has_any(title, ["嵌入式"]) and has_any(title, ["java"]):
        return "最后一句话：嵌入式和 Java 没有绝对高低，只有适不适合你现在的专业背景、兴趣点和上岸节奏。选错方向不可怕，选了方向之后一直横跳才可怕。"
    return "最后一句话：这类题别拿网上口号当答案。把主线收住、把项目做实、把投递窗口接上，方向自然会越来越清楚。"


def rewrite_article(item: dict) -> str:
    title = normalize_title(item["title"])
    raw_title = item["raw_title"]
    url = item["url"]
    source_tags = " / ".join(item.get("sections", [])[:3]) or "源问题库"

    opening = build_opening(title)
    reasoning = build_reasoning(title)
    suggestion = build_suggestion(title)
    pitfalls = build_pitfalls(title)
    final_line = build_final_line(title)

    lines = [
        f"# {title}",
        "",
        f"> 原始问题：[{raw_title}]({url})",
        f"> 精修标签：C++ / Java / 嵌入式方向选择题｜{source_tags}",
        "",
        "这类题最怕的，不是选错一次，而是一直不肯把主线收住。",
        "你要的不是一个听起来很漂亮的答案，而是一个接下来真能执行的判断。",
    ]

    def add_section(title_text: str, paragraphs: list[str] | None = None, bullets: list[str] | None = None) -> None:
        lines.extend(["", f"## {title_text}", ""])
        for p in paragraphs or []:
            lines.append(p)
            lines.append("")
        for b in bullets or []:
            lines.append(f"- {b}")

    add_section("先说我的倾向", opening)
    add_section("为什么我会这么判断", reasoning)
    add_section("如果我是你，接下来会这么走", bullets=suggestion)
    add_section("这几个坑先别踩", bullets=pitfalls)
    add_section("最后一句", [final_line])
    return "\n".join(lines) + "\n"


def main() -> None:
    items = select_items()
    for item in items:
        content = rewrite_article(item)
        (SERIES_DIR / item["filename"]).write_text(content, encoding="utf-8")
        (PUBLISHED_DIR / item["filename"]).write_text(content, encoding="utf-8")

    lines = [
        "# C++ / Java / 嵌入式方向选择题精修目录",
        "",
        f"- 共 {len(items)} 篇",
        "- 这批文章是从职业规划总系列中单独抽出的方向选择题，并做了二次精修。",
        "- 阅读建议：优先看和你背景最像的那几篇，不要按标题热度乱点。",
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
