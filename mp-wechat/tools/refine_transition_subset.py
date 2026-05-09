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
INDEX_PATH = SERIES_DIR / "13-转码与非科班精修目录-final.md"
PUBLISHED_INDEX_PATH = PUBLISHED_DIR / "13-转码与非科班精修目录-final.md"

MARKERS = ["转码", "转行", "非科班", "跨专业", "土木转", "机械转", "天坑"]
STAGE_RE = re.compile(r"(大一|大二|大三|大四|研0|研一|研二|研三|本科|硕士|博士|工作\d+年|毕业)")

SCHOOL_MARKERS = ["985", "211", "双非", "中九", "C9", "华五", "二本", "三本", "民办", "专升本", "海硕", "港三"]
PROJECT_MARKERS = [
    "java", "c++", "cpp", "qt", "linux", "嵌入式", "音视频", "图形", "前端", "后端",
    "go", "python", "算法", "大模型", "cv", "nlp", "fpga", "测试", "运维", "od"
]
CONSTRAINT_MARKERS = [
    "无实习", "0实习", "无项目", "0项目", "零基础", "基础薄弱", "摆烂", "被裁", "外包",
    "od", "华为od", "考研失败", "二战", "调剂", "年纪", "秋招失败", "面试寥寥无几", "已读不回"
]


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
        if item["primary_category"] == "转码与非科班" or any(m in title for m in MARKERS):
            selected.append(item)
    return selected


def stage_text(title: str) -> str:
    match = STAGE_RE.search(title)
    if not match:
        return "你现在这个阶段"
    value = match.group(1)
    mapping = {
        "大一": "你现在还在大一，最大优势就是时间还够你试错",
        "大二": "你现在是大二，该开始把方向收住了",
        "大三": "你现在大三，时间已经不能再乱花",
        "大四": "你现在大四，所有建议都必须围着投递材料来",
        "研0": "你现在刚入研，最重要的是别把两三年时间学成碎片",
        "研一": "你现在研一，其实正是转码能不能成形的关键窗口",
        "研二": "你现在研二，已经不能只停留在想法层面了",
        "研三": "你现在研三，窗口期已经很近，建议必须现实",
        "本科": "你现在还是本科阶段，证据链比概念更重要",
        "硕士": "你现在已经是硕士阶段，方向判断一定要更看岗位入口",
        "博士": "你现在如果还在犹豫，就要把时间成本算得非常清楚",
    }
    return mapping.get(value, f"你现在在 {value} 这个阶段")


def classify(item: dict) -> str:
    title = item["title"].lower()
    if has_any(title, ["od", "华为od", "外包", "国企"]):
        return "过渡站"
    if has_any(title, ["失败", "被裁", "已读不回", "秋招", "面试", "上岸", "求职", "找工作", "无实习", "0实习", "无项目", "0项目"]):
        return "求职止损"
    if has_any(title, ["哪个方向", "怎么选", "还是", "哪个更适合", "路线", "技术栈", "前景"]):
        return "方向选择"
    if has_any(title, ["零基础", "基础薄弱", "如何学习", "怎么学", "从哪里开始", "如何弥补"]):
        return "补基础"
    return "综合转码"


def build_intro(item: dict, subtype: str) -> list[str]:
    title = item["title"].lower()
    if subtype == "过渡站":
        return [
            "这种题不要先问体面不体面，要先问它能不能当跳板。",
            "对转码人来说，OD、外包、国企驻场这类经历最怕的不是名字不好听，而是干一年之后你手里还没有能往下一跳的东西。如果接了，那就必须带着“怎么跳出去”的问题去做。",
        ]
    if subtype == "求职止损":
        return [
            "如果你现在已经在转码路上卡住了，先别急着怀疑人生。",
            "大多数人这个阶段真正缺的，不是再换一个更酷的方向，而是先把最致命的短板补上。你先止损，再谈理想，不丢人。",
        ]
    if subtype == "方向选择":
        return [
            "转码最难的，从来不是努力不努力，而是第一条主线选得对不对。",
            "普通人最怕的不是起点低，而是 Java 想学、C++ 想试、嵌入式也想碰，最后每条线都沾一点，但没有一条能拿去投递。",
        ]
    if subtype == "补基础":
        return [
            "零基础转码最怕的不是起点低，而是把补基础这件事学成了无底洞。",
            "你真正要补的，不是整个计算机专业，而是先补到能让你做项目、改简历、进面试的那一层。",
        ]
    return [
        "转码这件事能不能成，通常不取决于一句“可不可以”，而取决于你能不能把现有背景和目标岗位接起来。",
        "很多人转不成，不是因为不努力，而是一上来就把目标定得太远，导致一年过去还是在门口打转。",
    ]


def build_reasoning(item: dict, subtype: str) -> list[str]:
    title = item["title"]
    school = hits(title, SCHOOL_MARKERS, 2)
    project = hits(title, PROJECT_MARKERS, 4)
    constraint = hits(title, CONSTRAINT_MARKERS, 4)

    parts: list[str] = []
    first = stage_text(title)
    detail: list[str] = []
    if school:
        detail.append("背景里有 " + "、".join(school))
    if project:
        detail.append("手里已经碰过 " + "、".join(project))
    if constraint:
        detail.append("现在还得面对 " + "、".join(constraint))
    if detail:
        parts.append(first + "，再加上" + "，".join(detail) + "。")
    else:
        parts.append(first + "，所以判断一定要更现实，别再拿通用鸡汤套自己。")

    if subtype == "过渡站":
        parts.append("像 OD、外包、驻场这种经历，能不能接，不取决于名字，而取决于你进去之后能不能拿到真实代码、真实项目、真实排障经验。如果只是换个地方继续打杂，那时间会过得很快。")
    elif subtype == "求职止损":
        parts.append("你这个阶段最危险的动作，不是方向选错，而是慌了之后开始疯狂换方向。简历、项目、八股、面试表达都还没形成闭环时，换方向往往只会把问题继续往后拖。")
    elif subtype == "方向选择":
        parts.append("转码人做方向选择，最该看的不是热度，而是可复用性。哪条线更容易用你现在的专业背景、项目经历和学习时间补成岗位证据链，哪条线就更适合你。")
    elif subtype == "补基础":
        parts.append("基础当然要补，但补基础不是先把 408 全学一遍再说。更现实的顺序通常是：定方向、补语言和主干、做项目、再回头补空白。")
    else:
        parts.append("转码真正要解决的是进入点问题。你不是非要一步冲到最理想的岗位，而是先找到一条最近、最能接上背景、最容易滚雪球的入口线。")
    return parts[:3]


def build_actions(item: dict, subtype: str) -> list[str]:
    title = item["title"].lower()
    points: list[str] = []

    if subtype == "过渡站":
        points.append("如果你接 OD / 外包 / 驻场，第一天就要想清楚两件事：这一年你能积累什么，以及下一跳准备往哪跳。")
        points.append("尽量把工作内容往“真实研发、真实排障、真实项目 ownership”上靠，别只做流程型杂活。")
    if subtype == "求职止损":
        points.append("先别再换方向。先回头看最近挂掉的原因到底是项目虚、基础差、方向偏，还是简历不行。")
        points.append("优先补一个能写进简历、能讲清楚问题和调试过程的项目，再去投。")
    if subtype == "方向选择":
        points.append("先把主线收成 1 条，备选留 1 条，不要继续 Java、C++、嵌入式、前端一起学。")
        points.append("优先选和你原专业、原项目、原实习最容易接上的方向，而不是看谁听起来更有前景。")
    if subtype == "补基础":
        points.append("别把“补基础”学成无限期准备。给自己一个窗口，比如 6 到 8 周，把语言、主干知识和第一个项目并行推进。")
        points.append("先做到能做项目、能改简历、能应付基础面试，再继续向上加深。")

    if has_any(title, ["java"]):
        points.append("如果最后选 Java，就尽快把项目做成业务后端的样子：接口、数据库、缓存、部署，至少得能讲一条完整链路。")
    if has_any(title, ["c++", "cpp"]):
        points.append("如果最后选 C++，别只停在语法。Linux、调试、工程项目和系统基础要一起补，不然很难形成岗位竞争力。")
    if has_any(title, ["嵌入式", "linux", "qt", "驱动", "stm32", "fpga"]):
        points.append("如果最后选嵌入式或设备侧方向，尽快做出能讲调试、接口、系统环境的项目，不要只停留在课程作业。")
    if has_any(title, ["零基础", "基础薄弱"]):
        points.append("如果你真的是零基础，那第一步不是研究行业前景，而是先做出第一个能跑起来的小项目，建立基本反馈。")

    uniq: list[str] = []
    for point in points:
        if point not in uniq:
            uniq.append(point)
    return uniq[:5]


def build_pitfalls(item: dict, subtype: str) -> list[str]:
    title = item["title"].lower()
    points = [
        "别一焦虑就重开一条新方向。普通人最怕的不是起点低，而是一直在清空自己。",
        "别只囤课不做项目。转码人最缺的从来不是资源，而是可验证的输出。",
    ]
    if subtype == "过渡站":
        points.append("别把过渡站当终点。接这种岗位之前不想清楚跳板逻辑，后面很容易越待越难走。")
    if subtype == "求职止损":
        points.append("别把面试不顺直接理解成自己不适合做开发，很多时候只是材料还没像岗位候选人。")
    if subtype == "方向选择":
        points.append("别因为听说某个方向岗位多，就把原来最能复用的背景全部推翻。")
    if subtype == "补基础":
        points.append("别等“都学会了”再投。很多人就是这样一直准备到错过窗口。")
    if has_any(title, ["od", "外包"]):
        points.append("别只盯着平台名字或薪资。岗位内容和下一跳识别度更关键。")
    return points[:4]


def build_final_line(item: dict, subtype: str) -> str:
    if subtype == "过渡站":
        return "最后一句话：OD、外包、驻场都不是原罪，空转才是。接不接看它能不能帮你滚出下一跳，不是看它名字好不好听。"
    if subtype == "求职止损":
        return "最后一句话：转码卡住时先止损，再谈理想。先把最短的板补起来，比换十次方向更有用。"
    if subtype == "方向选择":
        return "最后一句话：转码人真正该选的，不是最热方向，而是最能和你现有背景接起来、还能持续积累下去的那条线。"
    if subtype == "补基础":
        return "最后一句话：基础要补，但别补成无限期拖延。能尽快做出项目和证据链的基础，才是现在最该补的基础。"
    return "最后一句话：转码这件事别再抽象讨论了。方向、项目、窗口期、证据链，一个都别落。"


def rewrite_article(item: dict) -> str:
    title = normalize_title(item["title"])
    raw_title = item["raw_title"]
    url = item["url"]
    tags = " / ".join(item.get("sections", [])[:3]) or "源问题库"
    subtype = classify(item)

    intro = build_intro(item, subtype)
    reasoning = build_reasoning(item, subtype)
    actions = build_actions(item, subtype)
    pitfalls = build_pitfalls(item, subtype)
    final_line = build_final_line(item, subtype)

    lines = [
        f"# {title}",
        "",
        f"> 原始问题：[{raw_title}]({url})",
        f"> 精修标签：转码 / 非科班｜{subtype}｜{tags}",
        "",
        "转码这类题，最怕的不是起点普通，而是一直把问题想得太抽象。",
        "你现在需要的，不是更热血的口号，而是一个更现实、更能执行的判断。",
    ]

    def add_section(heading: str, paragraphs: list[str] | None = None, bullets: list[str] | None = None) -> None:
        lines.extend(["", f"## {heading}", ""])
        for p in paragraphs or []:
            lines.append(p)
            lines.append("")
        for b in bullets or []:
            lines.append(f"- {b}")

    add_section("先说我的看法", intro)
    add_section("为什么我会这么判断", reasoning)
    add_section("如果我是你，接下来会这么做", bullets=actions)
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
        "# 转码 / 非科班问题精修目录",
        "",
        f"- 共 {len(items)} 篇",
        "- 这批文章从职业规划总系列中单独抽出，并按转码现实场景做了二次精修。",
        "- 阅读建议：优先找和自己背景最像的那几篇，不要只看标题焦虑值。",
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
