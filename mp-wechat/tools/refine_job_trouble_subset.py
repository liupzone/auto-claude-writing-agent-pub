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
INDEX_PATH = SERIES_DIR / "14-求职困境精修目录-final.md"
PUBLISHED_INDEX_PATH = PUBLISHED_DIR / "14-求职困境精修目录-final.md"

MARKERS = [
    "秋招失利", "春招", "补录", "无实习", "0实习", "无项目", "0项目", "求职", "找工作",
    "没offer", "无offer", "秋招", "面试不顺", "全挂", "挂了", "已读不回", "被裁", "外包",
    "出路", "还有机会", "面试寥寥无几", "找不到工作"
]
STAGE_RE = re.compile(r"(大一|大二|大三|大四|研0|研一|研二|研三|本科|硕士|博士|工作\d+年|毕业)")

SCHOOL_MARKERS = ["985", "211", "双非", "中九", "C9", "华五", "二本", "三本", "民办", "QS100", "QS200"]
STACK_MARKERS = [
    "java", "c++", "cpp", "linux", "qt", "嵌入式", "音视频", "前端", "后端", "go", "python",
    "算法", "ai", "大模型", "cv", "nlp", "测试", "运维", "fpga", "驱动", "ios", "android"
]
PAIN_MARKERS = [
    "无实习", "0实习", "无项目", "0项目", "全挂", "挂了", "被裁", "外包", "已读不回",
    "找不到工作", "没offer", "无offer", "错过秋招", "补录", "春招", "面试寥寥无几", "基础薄弱"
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
        if item["frame"] == "求职困境题" or any(marker.lower() in title for marker in MARKERS):
            selected.append(item)
    return selected


def stage_text(title: str) -> str:
    m = STAGE_RE.search(title)
    if not m:
        return "你现在这个阶段"
    v = m.group(1)
    mapping = {
        "大三": "你现在大三，真正重要的是尽快把材料做出来，不是继续想象未来。",
        "大四": "你现在大四，时间已经不支持你反复换方向。",
        "研一": "你现在研一，如果已经开始焦虑，其实更该尽快把主线收住。",
        "研二": "你现在研二，已经不能只停留在“我再看看”的状态。",
        "研三": "你现在研三，所有建议都必须围着窗口期和止损来讲。",
        "本科": "你现在还是本科阶段，最缺的通常不是信息，而是像样的证据链。",
        "硕士": "你现在已经是硕士阶段，问题通常不在于学历，而在于材料像不像目标岗位。",
    }
    return mapping.get(v, f"你现在在 {v} 这个阶段")


def classify(item: dict) -> str:
    title = item["title"].lower()
    if has_any(title, ["被裁", "外包", "驻场", "od", "华为od"]):
        return "失业与跳板"
    if has_any(title, ["春招", "补录", "错过秋招", "秋招失利", "秋招惨败", "秋招颗粒无收"]):
        return "秋招失利补救"
    if has_any(title, ["无实习", "0实习", "无项目", "0项目", "基础薄弱"]):
        return "材料太空"
    if has_any(title, ["面试不顺", "全挂", "挂了", "已读不回", "面试寥寥无几"]):
        return "投递与面试失灵"
    return "综合求职卡住"


def build_intro(subtype: str) -> list[str]:
    if subtype == "失业与跳板":
        return [
            "这种题先别讲理想，先讲生存。",
            "被裁、外包、驻场、OD 这种情况，第一步永远不是再去想一个更帅的新方向，而是先把你下一跳能接上的机会保住。你现在最怕的不是平台不够好，而是停在原地太久。",
        ]
    if subtype == "秋招失利补救":
        return [
            "秋招失利之后，很多人第一反应就是怀疑自己是不是彻底没机会了。",
            "但现实里更常见的情况是：你还没到彻底出局，只是当前这轮材料和节奏没跑顺。这个时候最重要的不是崩，而是先判断还能怎么救。",
        ]
    if subtype == "材料太空":
        return [
            "这类题最麻烦的，不是方向没想清楚，而是你手里几乎没有能让面试官相信你的东西。",
            "没有实习、没有项目、基础又一般时，真正要做的不是再想哪个方向更高级，而是先尽快补出第一层证据链。",
        ]
    if subtype == "投递与面试失灵":
        return [
            "面试不顺、全挂、已读不回时，最危险的反应就是立刻换方向。",
            "你先别急着否定自己。很多时候问题没你想得那么宏大，可能只是简历、项目表达、投递策略或者岗位匹配出了问题。",
        ]
    return [
        "求职卡住的时候，最怕的不是没答案，而是把所有问题混成一个大焦虑。",
        "你现在真正需要的，是把问题拆开看：到底是方向错了、项目太虚、窗口期没踩准，还是投递和面试策略有问题。",
    ]


def build_reasoning(item: dict, subtype: str) -> list[str]:
    title = item["title"]
    school = hits(title, SCHOOL_MARKERS, 2)
    stack = hits(title, STACK_MARKERS, 4)
    pain = hits(title, PAIN_MARKERS, 4)

    parts: list[str] = []
    line = stage_text(title)
    details: list[str] = []
    if school:
        details.append("背景里有 " + "、".join(school))
    if stack:
        details.append("你现在至少还握着 " + "、".join(stack))
    if pain:
        details.append("但同时又卡在 " + "、".join(pain))
    if details:
        parts.append(line + "，再加上" + "，".join(details) + "。")
    else:
        parts.append(line + "，所以越到这时候越不能泛泛地讲规划。")

    if subtype == "失业与跳板":
        parts.append("这类情况最大的误区，是因为当前处境不好，就想把以前的经验全部推翻重来。其实更稳的走法一般是：先守住能迁移的部分，再补下一跳短板。")
    elif subtype == "秋招失利补救":
        parts.append("秋招失利不一定说明你不适合这个方向，很多时候只是材料成熟度不够、窗口没踩准，或者你用错了备战顺序。补录、春招、实习和小厂过渡，都是可以认真利用的。")
    elif subtype == "材料太空":
        parts.append("材料太空的时候，任何方向讨论都会显得很虚。因为公司不是按你“想学什么”来给机会，而是按你“现在像不像能做事的人”来决定要不要给面试。")
    elif subtype == "投递与面试失灵":
        parts.append("如果你已经能拿到面试，但一直一面挂，那问题通常不在于你彻底不行，而在于项目展开、基础深度或者岗位匹配度还没到位。这个时候换方向往往是最亏的。")
    else:
        parts.append("求职卡住时，最值钱的动作不是再搜更多经验帖，而是先把当前卡点诊断清楚。方向、项目、投递、面试，这四层一定要分开看。")
    return parts[:3]


def build_actions(item: dict, subtype: str) -> list[str]:
    title = item["title"].lower()
    points: list[str] = []

    if subtype == "失业与跳板":
        points.append("先别幻想一步跳到理想岗。先盘点你当前经验里哪些还能迁移，再围绕这些经验去找最近的岗位入口。")
        points.append("如果已经失业或被裁，先保证连续输出：补项目、投递、模拟面试同时走，不要停太久。")
    if subtype == "秋招失利补救":
        points.append("先复盘秋招失败点：是项目太浅、简历不行、投递太散，还是方向本身太窄。别一句“秋招失利”带过。")
        points.append("如果还来得及补录和春招，就别摆烂；如果窗口太窄，就先找一份更容易切进去的实习或小厂研发过渡。")
    if subtype == "材料太空":
        points.append("优先补一个能讲清楚问题、方案、调试过程和结果的项目。没有这个，后面所有投递都会很吃力。")
        points.append("别先想着把全套知识学完。先补到能做项目、能改简历、能接住一面问题的程度。")
    if subtype == "投递与面试失灵":
        points.append("把最近 3 到 5 次挂掉的面试写下来，分清是基础、项目、表达还是岗位匹配问题。")
        points.append("简历别再一份打天下。至少按目标岗位拆成两版：一版偏方向主线，一版偏保底岗位。")
    if subtype == "综合求职卡住":
        points.append("先把问题拆成四层：方向、项目、投递、面试。四层一起乱时，人最容易误判。")

    if has_any(title, ["java"]):
        points.append("如果你还准备继续走 Java，就尽快把项目打磨成完整后端链路：接口、数据库、缓存、部署、排障，至少能说透其中两三层。")
    if has_any(title, ["c++", "cpp"]):
        points.append("如果你还准备守 C++，就别再只学语法。Linux、调试、工程项目和系统基础必须一起补，否则很难在春招里翻盘。")
    if has_any(title, ["嵌入式", "linux", "qt", "驱动", "fpga", "音视频"]):
        points.append("如果方向比较垂直，那更要把项目做得像真实工程，而不是课程作业截图。垂直岗最怕材料一看就很假。")
    if has_any(title, ["无实习", "0实习"]):
        points.append("没有实习就别再用实习标准要求自己，先用项目把第一层可信度搭出来。")

    uniq: list[str] = []
    for p in points:
        if p not in uniq:
            uniq.append(p)
    return uniq[:5]


def build_pitfalls(item: dict, subtype: str) -> list[str]:
    title = item["title"].lower()
    points = [
        "别一焦虑就换方向。很多时候你缺的不是新方向，而是更像样的材料。",
        "别继续只刷题或者只看课。没有项目和表达，面试很难信你。",
    ]
    if subtype == "失业与跳板":
        points.append("别因为平台不理想就彻底否定手里经验，先看哪些还能迁移。")
    if subtype == "秋招失利补救":
        points.append("别把秋招失利直接等同于方向错了，先判断到底是时间、材料还是策略问题。")
    if subtype == "材料太空":
        points.append("别继续把“准备中”当状态。没有项目、没有输出，时间只会越来越被动。")
    if subtype == "投递与面试失灵":
        points.append("别把一面挂太多次理解成自己不适合做开发，先看是不是岗位和材料根本没对上。")
    if has_any(title, ["外包", "od"]):
        points.append("别只盯着平台名字。岗位内容和下一跳识别度，比表面头衔重要。")
    return points[:4]


def build_final_line(item: dict, subtype: str) -> str:
    if subtype == "失业与跳板":
        return "最后一句话：先活下来，再升级。失业和被裁时最怕的是停摆，不是暂时去不了最理想的平台。"
    if subtype == "秋招失利补救":
        return "最后一句话：秋招失利不是句号，前提是你别继续用同一套有问题的材料和节奏打下一轮。"
    if subtype == "材料太空":
        return "最后一句话：材料太空时别谈太远，先把第一层可信度做出来。能让面试官信你，才有后面的机会。"
    if subtype == "投递与面试失灵":
        return "最后一句话：先诊断，再调整。挂得多不一定说明你不行，可能只是你现在的材料还不够像岗位候选人。"
    return "最后一句话：求职卡住别再笼统焦虑了。把卡点拆清楚，一层一层补，比换十次方向都有效。"


def rewrite_article(item: dict) -> str:
    title = normalize_title(item["title"])
    raw_title = item["raw_title"]
    url = item["url"]
    tags = " / ".join(item.get("sections", [])[:3]) or "源问题库"
    subtype = classify(item)

    intro = build_intro(subtype)
    reasoning = build_reasoning(item, subtype)
    actions = build_actions(item, subtype)
    pitfalls = build_pitfalls(item, subtype)
    final_line = build_final_line(item, subtype)

    lines = [
        f"# {title}",
        "",
        f"> 原始问题：[{raw_title}]({url})",
        f"> 精修标签：求职困境｜{subtype}｜{tags}",
        "",
        "求职卡住这类题，最怕的不是没答案，而是把所有问题混成一个大焦虑。",
        "你现在真正需要的，不是再听一句“加油”，而是把问题拆开，然后按优先级一层一层处理。",
    ]

    def add_section(heading: str, paragraphs: list[str] | None = None, bullets: list[str] | None = None) -> None:
        lines.extend(["", f"## {heading}", ""])
        for p in paragraphs or []:
            lines.append(p)
            lines.append("")
        for b in bullets or []:
            lines.append(f"- {b}")

    add_section("先说我的判断", intro)
    add_section("为什么我会这么判断", reasoning)
    add_section("如果我是你，接下来会这么处理", bullets=actions)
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
        "# 求职困境问题精修目录",
        "",
        f"- 共 {len(items)} 篇",
        "- 这批文章从职业规划总系列中单独抽出，并按求职困境场景做了二次精修。",
        "- 阅读建议：优先看和你当前卡点最接近的那几篇，比如秋招失利、无实习、被裁、外包、已读不回等。",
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
