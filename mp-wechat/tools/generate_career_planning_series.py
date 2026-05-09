#!/usr/bin/env python3
from __future__ import annotations

import hashlib
import json
import re
import unicodedata
from collections import Counter, defaultdict
from dataclasses import dataclass, field, asdict
from pathlib import Path
from textwrap import dedent


ROOT = Path(__file__).resolve().parents[2]
SOURCE_PATH = ROOT / "mp-wechat/_briefs/职业规划/career_planning.md"
SERIES_DATE = "2026-05-08"
SERIES_NAME = "职业规划问题拆解系列"
BRIEF_PATH = ROOT / f"mp-wechat/_briefs/{SERIES_DATE}-{SERIES_NAME}-brief.md"
KB_PATH = ROOT / f"mp-wechat/_knowledge_base/{SERIES_DATE}-{SERIES_NAME}.md"
DRAFT_DIR = ROOT / f"mp-wechat/_drafts/{SERIES_DATE}-{SERIES_NAME}"
PUBLISHED_DIR = ROOT / f"mp-wechat/_published/{SERIES_DATE}-{SERIES_NAME}"

SECTION_RE = re.compile(r"^###\s+(.+)$")
ITEM_RE = re.compile(
    r"^(#{4,5})\s+(?:\d+(?:\.\d+)*)?\.?\s*\[(.*?)\]\((https?://[^)]+)\)\s*$"
)
BVID_RE = re.compile(r"/video/(BV[0-9A-Za-z]+)")
STAGE_RE = re.compile(r"(大一|大二|大三|大四|研0|研一|研二|研三|研四|本科|硕士|博士|毕业|在职|工作\d+年)")

TRACK_ORDER = [
    "AI算法与数据",
    "嵌入式与硬件",
    "客户端前端与图形音视频",
    "Java后端与云原生",
    "C++与系统",
    "测试运维与安全",
]

CATEGORY_ORDER = [
    "AI算法与数据",
    "嵌入式与硬件",
    "客户端前端与图形音视频",
    "Java后端与云原生",
    "C++与系统",
    "测试运维与安全",
    "转码与非科班",
    "升学与学业决策",
    "求职与Offer选择",
    "在职发展与跳槽",
    "综合职业规划",
]

CATEGORY_INDEX_FILES = {
    "AI算法与数据": "01-AI算法与数据目录-final.md",
    "嵌入式与硬件": "02-嵌入式与硬件目录-final.md",
    "客户端前端与图形音视频": "03-客户端前端与图形音视频目录-final.md",
    "Java后端与云原生": "04-Java后端与云原生目录-final.md",
    "C++与系统": "05-C++与系统目录-final.md",
    "测试运维与安全": "06-测试运维与安全目录-final.md",
    "转码与非科班": "07-转码与非科班目录-final.md",
    "升学与学业决策": "08-升学与学业决策目录-final.md",
    "求职与Offer选择": "09-求职与Offer选择目录-final.md",
    "在职发展与跳槽": "10-在职发展与跳槽目录-final.md",
    "综合职业规划": "11-综合职业规划目录-final.md",
}

TRACK_RULES = [
    (
        "AI算法与数据",
        [
            "大模型",
            "ai",
            "aigc",
            "agent",
            "算法",
            "cv",
            "nlp",
            "多模态",
            "推荐",
            "搜广推",
            "模型",
            "深度学习",
            "机器学习",
            "数据科学",
            "数据分析",
            "边缘端部署",
        ],
    ),
    (
        "嵌入式与硬件",
        [
            "嵌入式",
            "单片机",
            "stm32",
            "mcu",
            "fpga",
            "芯片",
            "驱动",
            "bsp",
            "tbox",
            "裸机",
            "电力电子",
            "硬件",
            "鸿蒙",
            "qnx",
            "车载",
            "bmc",
            "雷达",
        ],
    ),
    (
        "客户端前端与图形音视频",
        [
            "前端",
            "android",
            "ios",
            "客户端",
            "qt",
            "音视频",
            "图形",
            "ue5",
            "游戏",
            "引擎",
            "渲染",
            "上位机",
            "unity",
            "网页",
        ],
    ),
    (
        "Java后端与云原生",
        [
            "java",
            "spring",
            "后端",
            "云原生",
            "golang",
            "go开发",
            "go ",
            "分布式",
            "微服务",
            "数开",
            "数据开发",
            "云计算",
            "服务端",
        ],
    ),
    (
        "C++与系统",
        [
            "c++",
            "cpp",
            "linux",
            "高性能",
            "hpc",
            "内核",
            "存储",
            "网络开发",
            "编译器",
            "系统开发",
            "os方向",
            "sonic",
            "c语言",
        ],
    ),
    (
        "测试运维与安全",
        [
            "测试",
            "测开",
            "运维",
            "网安",
            "安全",
            "渗透",
            "测试开发",
            "qa",
            "sre",
        ],
    ),
]

SCENE_RULES = [
    ("转码与非科班", ["转码", "转行", "非科班", "跨专业", "天坑", "土木转", "机械转"]),
    ("升学与学业决策", ["考研", "保研", "读博", "读研", "二战", "调剂", "导师", "本校硕"]),
    (
        "在职发展与跳槽",
        ["跳槽", "被裁", "裁员", "社招", "职业发展", "瓶颈", "gap", "辞职", "转正", "外包", "工作4个月", "工作之余", "工作半年", "工作1年", "工作2年", "工作3年", "工作5年", "工作7年", "工作14年"],
    ),
    (
        "求职与Offer选择",
        ["offer", "秋招", "春招", "实习", "面试", "求职", "找工作", "校招", "华为od", "大厂", "国企", "外企", "一线城市", "香港就业", "新加坡就业", "上岸"],
    ),
]

FRAME_RULES = [
    ("转型题", ["转码", "转行", "非科班", "跨专业"]),
    ("升学题", ["考研", "保研", "读博", "读研", "二战", "调剂"]),
    ("选择题", ["还是", "vs", "怎么选", "哪个更好", "该选哪条路", "值不值得", "要不要", "能不能", "该不该", "怎么选择"]),
    ("求职困境题", ["没offer", "无offer", "找不到工作", "求职无果", "面试不顺", "全挂", "挂了", "怎么办", "还有机会", "出路", "无实习", "被裁"]),
    ("学习路线题", ["学习路线", "怎么学", "如何学习", "入门", "技术栈", "怎么准备", "项目推荐", "达到什么水平", "从哪里开始"]),
    ("在职发展题", ["跳槽", "转正", "职业发展", "瓶颈", "工作之余", "社招", "在职"]),
]

TRACK_PROFILES = {
    "AI算法与数据": {
        "audience": "想走 AI / 算法 / 数据 / 模型部署路线",
        "focus": "这条线最后比的，不只是模型概念，而是数学基础、工程落地、数据闭环和项目真实性能不能连成一条线。",
        "axes": ["你到底偏研究、偏工程还是偏业务落地", "项目能不能讲清数据、模型、评测和部署", "你补的内容能不能对应真实岗位入口"],
        "must_build": ["一门主语言和基础工程能力", "能完整展开的算法或部署项目", "评测指标、数据处理和落地约束的表达能力"],
        "mistakes": ["只会说模型名词，不会说数据和评测", "项目停留在课程作业层面，没有工程闭环", "把所有 AI 岗当成同一类岗位准备"],
    },
    "嵌入式与硬件": {
        "audience": "想走嵌入式 / 车端 / 驱动 / 硬件软件结合路线",
        "focus": "这条线真正拉开差距的，通常不是会不会写几道题，而是你能不能把 C/C++、硬件基础、Linux 环境和产品落地语境一起讲明白。",
        "axes": ["岗位更偏应用层、驱动层还是系统层", "你对硬件接口、实时性和调试有没有基本概念", "项目是否真的碰过板子、设备或系统环境"],
        "must_build": ["C/C++ 和 Linux 基础", "至少一个能讲清楚调试过程的项目", "硬件接口、实时性和系统问题排查的表达能力"],
        "mistakes": ["只背语法，不碰板子和调试", "把 Qt / 上位机 / MCU / Linux 驱动混成一条线", "不会讲系统约束和落地环境"],
    },
    "客户端前端与图形音视频": {
        "audience": "想走客户端 / 前端 / Qt / 游戏 / 图形 / 音视频路线",
        "focus": "这条线看起来技术点很多，但真正关键的是你要先搞清楚平台栈，再把性能、交互和工程实现放到具体产品语境里。",
        "axes": ["你投的是前端、客户端、图形还是音视频", "项目有没有平台特性和性能优化痕迹", "你能不能解释清楚技术点和业务场景的对应关系"],
        "must_build": ["对应平台的主技术栈", "一个能展开讲性能或工程细节的项目", "对平台差异、调试方式和用户体验的基本理解"],
        "mistakes": ["把不同平台的栈混着学", "项目只会演示功能，不会讲性能和工程细节", "只看课程，不做成型作品"],
    },
    "Java后端与云原生": {
        "audience": "想走 Java / 后端 / 云原生 / 服务端路线",
        "focus": "这条线的核心不是框架名字背得多，而是你能不能把语言基础、数据库、中间件、系统设计和项目链路讲顺。",
        "axes": ["你到底要冲后端、数开还是云原生平台", "项目是否体现数据库、缓存、接口和服务拆分能力", "基础课和工程能力有没有一起补"],
        "must_build": ["语言和常用框架主线", "数据库、缓存、网络和并发基础", "能写进简历并展开讲的后端项目"],
        "mistakes": ["只刷八股，不做项目链路", "技术栈越堆越多，但没有主线", "只看语言热度，不看岗位画像"],
    },
    "C++与系统": {
        "audience": "想走 C++ / Linux / 系统 / 底层路线",
        "focus": "这条线最容易准备偏的地方，是把 C++ 当成一门语言，而不是一组岗位入口。真正要补的是语言、Linux、系统基础和项目场景的组合。",
        "axes": ["你更偏后端、音视频、客户端、系统还是高性能", "Linux 和调试能力能不能支撑项目展开", "你现有项目是否真的能证明系统开发能力"],
        "must_build": ["C++ 基础语义和常用库", "Linux 开发环境、调试和工具链", "操作系统、网络和数据结构的主干知识"],
        "mistakes": ["只学语法，不学 Linux 和调试", "没有把项目做成工程闭环", "把所有 C++ 岗位想成同一类岗位"],
    },
    "测试运维与安全": {
        "audience": "想走测试 / 测开 / 运维 / 安全路线",
        "focus": "这条线真正值钱的，不是岗位名字，而是你能不能把自动化、工具化、系统理解和问题定位能力做出来。",
        "axes": ["岗位更偏质量工程、自动化平台、运维还是安全", "你是否真的具备脚本、Linux 和排障能力", "项目有没有体现效率提升或稳定性价值"],
        "must_build": ["脚本语言和 Linux 基础", "自动化、排障或质量平台类项目", "网络、系统和业务链路的基础判断能力"],
        "mistakes": ["把测试当成只点点点", "没有工具化或自动化输出", "不会讲稳定性和排障思路"],
    },
}

SCENE_PROFILES = {
    "转码与非科班": {
        "audience": "正在转码、跨专业或者非科班补路线",
        "focus": "这类问题真正难的地方，不是你能不能学，而是你得在有限时间里补出一条能被岗位识别的证据链。",
        "axes": ["你离目标岗位还缺哪些基础", "你能连续投入多久", "你的第一份工作入口准备从哪一层切进去"],
        "must_build": ["主语言和基础课主干", "一到两个像样项目", "简历和面试里的转码解释逻辑"],
        "mistakes": ["同时铺太多方向", "只刷课不做项目", "想一步到位冲最难的入口岗"],
    },
    "升学与学业决策": {
        "audience": "在升学、保研、考研、读博和就业之间纠结",
        "focus": "这类题最怕的，是把时间问题误当成方向问题。读研能解决窗口，但不会自动解决能力结构。",
        "axes": ["你缺的是时间还是能力结构", "读研后的研究方向是否和就业方向冲突", "下一次招聘窗口前能补出多少真东西"],
        "must_build": ["清楚的岗位主线", "可以长期积累的项目或研究输出", "对时间成本和机会成本的现实判断"],
        "mistakes": ["把读研当默认正确答案", "方向没定就继续延长学制", "导师和就业主线长期错位"],
    },
    "求职与Offer选择": {
        "audience": "在校招、实习、offer 和岗位进入点上纠结",
        "focus": "这类题最关键的，不是哪个平台名字更大，而是这份经历能不能继续向下一跳转化。",
        "axes": ["平台品牌、业务含金量和岗位成长性怎么平衡", "这份经历对下一次投递有什么帮助", "你是不是在用错误方式复盘求职问题"],
        "must_build": ["目标岗位的证据链", "简历和项目展开能力", "投递节奏和复盘机制"],
        "mistakes": ["只看公司名字，不看岗位内容", "面试不顺就立刻换方向", "没有节奏地海投或佛投"],
    },
    "在职发展与跳槽": {
        "audience": "已经工作，正在考虑跳槽、转向或技术升级",
        "focus": "这类题的核心，从来不是一句'要不要跳'，而是你当前积累里哪些能力可迁移，哪些经验会被下一份工作折价。",
        "axes": ["现岗位经验里什么能迁移", "你要换的是行业、岗位还是技术栈", "离开当前平台前需要补哪些短板"],
        "must_build": ["一条更清楚的目标岗位主线", "能迁移的项目表达和成果包装", "补齐目标岗位短板的现实计划"],
        "mistakes": ["一焦虑就全盘推倒重来", "没有想清楚要换的到底是哪一层", "新方向只学概念，不补工程证据"],
    },
    "综合职业规划": {
        "audience": "暂时还在职业方向、技术主线或阶段策略上迷茫",
        "focus": "职业规划题很少缺答案，更多是没有把约束条件摆到桌面上，所以越想越散。",
        "axes": ["你当前阶段最优先解决的一个问题是什么", "岗位主线和目标平台是否匹配", "你的时间和精力够不够支撑多线程并行"],
        "must_build": ["清晰的主线选择", "可验证的项目和成果", "更稳定的学习和复盘节奏"],
        "mistakes": ["同时想兼顾太多可能性", "把焦虑当行动", "方向没定就开始堆材料"],
    },
}

FRAME_PROFILES = {
    "转型题": {
        "title": "转型问题，核心不是口号，而是代价和进入点。",
        "summary": [
            "先别急着问能不能，先算时间成本、基础缺口和第一份工作的进入点。",
            "转型可行不等于一步到位，很多人真正需要的是先找到能切进去的岗位层级。",
            "越是转型期，越要收缩方向，不要一边学三条线一边幻想快速逆袭。",
        ],
        "heading1": "一、先别把“转型成功”当成一句口号",
        "heading2": "二、这类题真正决定结果的 3 个变量",
        "heading4": "四、给自己一个能落地的 90 天切入计划",
        "closing": "如果你想转，就别再追求面面俱到。先找一条能切进去、能积累、能继续往上走的入口线。",
    },
    "升学题": {
        "title": "升学和就业的选择，先看你缺的是时间还是证据链。",
        "summary": [
            "读研能换来时间窗口，但不会自动补齐岗位能力。",
            "如果你现在连主线都没定，继续拖长学制往往只是延后决策。",
            "真正该判断的是：下一次招聘窗口前，你靠什么证明自己。",
        ],
        "heading1": "一、先别把“继续读”当成默认正确答案",
        "heading2": "二、这类题真正决定结果的 3 个变量",
        "heading4": "四、给自己一个更现实的 90 天判断窗口",
        "closing": "升学不是护身符。它值不值得，取决于你能不能把新增时间换成更像样的证据链。",
    },
    "选择题": {
        "title": "选择题最怕一上来站队，真正该拆的是收益、风险和岗位入口。",
        "summary": [
            "不要按语言热度或平台光环做决定，要按岗位入口和证据链做决定。",
            "大多数选择题都不是 A 比 B 强，而是哪个更适合你现在的起点。",
            "如果两个方向都想要，通常意味着你还没有把主线收束出来。",
        ],
        "heading1": "一、先别在两个选项里站队",
        "heading2": "二、这类选择真正决定结果的 3 个变量",
        "heading4": "四、给自己一个不再反复横跳的 90 天计划",
        "closing": "别让选项名字替你做决定。真正决定结果的，是你能不能沿一条线持续积累到能被岗位识别。",
    },
    "求职困境题": {
        "title": "求职不顺时，先别急着把问题全甩给方向。",
        "summary": [
            "求职卡住，最常见的问题是主线不清、项目太虚、投递节奏和复盘机制失真。",
            "换方向不是不能做，但前提是你已经确认当前问题不是表达和证据链问题。",
            "越到卡住的时候，越要缩小变量，而不是把路线越换越多。",
        ],
        "heading1": "一、求职不顺时，先把诊断做对",
        "heading2": "二、这类题真正决定结果的 3 个变量",
        "heading4": "四、给自己一个能尽快止损的 90 天计划",
        "closing": "真正能帮你脱困的，不是再听一个新方向，而是先把当前卡点拆清楚，再做有证据的调整。",
    },
    "学习路线题": {
        "title": "学习路线题最怕摊大饼，真正需要的是主线和里程碑。",
        "summary": [
            "路线不是越全越好，而是越能对应岗位越好。",
            "先定主方向，再补基础，再做项目，比先囤课有效得多。",
            "你真正缺的通常不是资源，而是排序和闭环。",
        ],
        "heading1": "一、学习路线问题，先把主线收束出来",
        "heading2": "二、这类题真正决定结果的 3 个变量",
        "heading4": "四、给自己一个能持续推进的 90 天计划",
        "closing": "别再继续囤路线图了。真正能拉开差距的，是你把一条线走完整，而不是同时看过十条线。",
    },
    "在职发展题": {
        "title": "在职发展题的关键，不是焦虑本身，而是能力能不能迁移。",
        "summary": [
            "判断要不要跳，不如先判断你现在的积累还能不能复用。",
            "如果要换方向，也要先找到最短的迁移路径，而不是从零重来。",
            "工作之后做选择，更看现实约束和下一跳的可转化性。",
        ],
        "heading1": "一、在职选择里，先看什么能迁移",
        "heading2": "二、这类题真正决定结果的 3 个变量",
        "heading4": "四、给自己一个更有把握的 90 天计划",
        "closing": "工作之后最贵的不是试错，而是无效试错。先把迁移路径想清楚，再决定是不是要跳。",
    },
    "职业发展题": {
        "title": "职业规划题最怕空谈方向，真正要先摆清约束和主线。",
        "summary": [
            "方向不是靠想明白的，而是靠取舍和验证慢慢收束的。",
            "你现在最需要的，通常不是更多选择，而是少一点并行。",
            "先把阶段目标、能力短板和岗位入口对齐，很多焦虑会自然下降。",
        ],
        "heading1": "一、职业规划题，先把问题拆清楚",
        "heading2": "二、这类题真正决定结果的 3 个变量",
        "heading4": "四、给自己一个更能执行的 90 天计划",
        "closing": "职业规划不是一次性想通，而是沿一条主线不断验证。先把最近一个阶段走稳，比提前想五年更有用。",
    },
}

INTRO_PATTERNS = [
    "很多人问这种问题时，表面上是在问选项，实际上是在问自己接下来该把时间押到哪里。",
    "这类职业规划问题最容易让人焦虑，因为它看起来像选择题，实际上是能力结构题。",
    "如果你现在也在纠结这类问题，先别急着找标准答案。大多数时候，你真正缺的不是结论，而是拆题方式。",
]

TRANSITION_PATTERNS = [
    "所以这篇不打算直接给你一句“选 A”或者“选 B”。",
    "所以这篇不做鸡汤判断，直接把这个问题拆成几层。",
    "所以这篇先不站队，先把真正影响结果的变量摆出来。",
]

OPTIONS_KEYWORDS = [
    "Java",
    "C++",
    "Go",
    "Python",
    "嵌入式",
    "后端",
    "前端",
    "客户端",
    "算法",
    "AI",
    "大模型",
    "Qt",
    "音视频",
    "图形",
    "网安",
    "测试",
    "运维",
    "国企",
    "外企",
    "大厂",
    "读研",
    "考研",
    "读博",
    "就业",
]

COMPARISON_RE = re.compile(
    r"(?P<a>[^，。！？；:：?]+?)\s*(?:vs\.?|VS|Vs|还是|或者|or)\s*(?P<b>[^，。！？；:：?]+)"
)


@dataclass
class Question:
    index: int
    title: str
    raw_title: str
    url: str
    bvid: str
    primary_category: str
    track: str | None
    scene: str
    frame: str
    stage: str | None
    sections: list[str] = field(default_factory=list)
    filename: str = ""


def normalize_url(url: str) -> str:
    return url.split("?")[0].rstrip("/")


def normalize_title(title: str) -> str:
    title = unicodedata.normalize("NFKC", title.strip())
    title = re.sub(r"^\d+(?:\.\d+)*\s*", "", title)
    title = re.sub(r"\s+", " ", title).strip()
    return title


def safe_slug(title: str, limit: int = 26) -> str:
    value = title
    replacements = {
        "C++": "Cpp",
        "C#": "CSharp",
        "Qt": "Qt",
        "AI": "AI",
        "AIGC": "AIGC",
        "Java": "Java",
        "Linux": "Linux",
        "Go": "Go",
        "ROS2": "ROS2",
    }
    for src, dst in replacements.items():
        value = value.replace(src, dst)
    value = re.sub(r"[^\w\u4e00-\u9fff]+", "", value)
    return value[:limit] or "article"


def stable_pick(options: list[str], key: str) -> str:
    digest = hashlib.md5(key.encode("utf-8")).hexdigest()
    return options[int(digest[:8], 16) % len(options)]


def detect_track(title: str) -> str | None:
    text = title.lower()
    for track, keywords in TRACK_RULES:
        for keyword in keywords:
            if keyword.lower() in text:
                return track
    return None


def detect_scene(title: str) -> str:
    text = title.lower()
    for scene, keywords in SCENE_RULES:
        for keyword in keywords:
            if keyword.lower() in text:
                return scene
    return "综合职业规划"


def detect_frame(title: str) -> str:
    text = title.lower()
    for frame, keywords in FRAME_RULES:
        for keyword in keywords:
            if keyword.lower() in text:
                return frame
    return "职业发展题"


def detect_stage(title: str) -> str | None:
    match = STAGE_RE.search(title)
    return match.group(1) if match else None


def extract_bvid(url: str, fallback: int) -> str:
    match = BVID_RE.search(url)
    return match.group(1) if match else f"NOID{fallback:04d}"


def best_option_from_segment(segment: str) -> str | None:
    segment_norm = unicodedata.normalize("NFKC", segment)
    for keyword in sorted(OPTIONS_KEYWORDS, key=len, reverse=True):
        if keyword.lower() in segment_norm.lower():
            return keyword
    cleaned = re.sub(r"[：:，,。！？；;“”\"'（）()\s]+", "", segment_norm)
    if 1 <= len(cleaned) <= 12:
        return cleaned
    return None


def extract_options(title: str) -> list[str]:
    normalized = unicodedata.normalize("NFKC", title)
    match = COMPARISON_RE.search(normalized)
    if not match:
        return []

    left = best_option_from_segment(match.group("a"))
    right = best_option_from_segment(match.group("b"))
    options: list[str] = []
    for item in [left, right]:
        if item and item not in options:
            options.append(item)
    return options[:4]


def gather_axes(question: Question) -> list[str]:
    axes: list[str] = []
    if question.track:
        axes.extend(TRACK_PROFILES[question.track]["axes"])
    axes.extend(SCENE_PROFILES[question.scene]["axes"])
    unique: list[str] = []
    for item in axes:
        if item not in unique:
            unique.append(item)
    return unique[:3]


def gather_must_build(question: Question) -> list[str]:
    values: list[str] = []
    if question.track:
        values.extend(TRACK_PROFILES[question.track]["must_build"])
    values.extend(SCENE_PROFILES[question.scene]["must_build"])
    unique: list[str] = []
    for item in values:
        if item not in unique:
            unique.append(item)
    return unique[:4]


def gather_mistakes(question: Question) -> list[str]:
    values: list[str] = []
    if question.track:
        values.extend(TRACK_PROFILES[question.track]["mistakes"])
    values.extend(SCENE_PROFILES[question.scene]["mistakes"])
    unique: list[str] = []
    for item in values:
        if item not in unique:
            unique.append(item)
    return unique[:3]


def stage_phrase(stage: str | None) -> str:
    if not stage:
        return "正在做职业方向判断"
    mapping = {
        "大一": "还在打基础的大一同学",
        "大二": "准备开始收束方向的大二同学",
        "大三": "已经要考虑实习和秋招的大三同学",
        "大四": "临近就业窗口的大四同学",
        "研0": "刚进研究生阶段的同学",
        "研一": "开始为实习和主线做取舍的研一同学",
        "研二": "需要尽快把主线收束到求职动作上的研二同学",
        "研三": "窗口期已经很近的研三同学",
        "本科": "以本科就业或升学为目标的同学",
        "硕士": "希望把硕士阶段和就业方向对齐的同学",
        "博士": "在读博与就业路线之间做权衡的同学",
        "毕业": "已经站到毕业窗口前的同学",
        "在职": "已经工作、准备调整下一步路线的同学",
    }
    return mapping.get(stage, f"{stage}阶段的同学")


def audience_line(question: Question) -> str:
    pieces = [stage_phrase(question.stage)]
    if question.track:
        pieces.append(TRACK_PROFILES[question.track]["audience"])
    else:
        pieces.append(SCENE_PROFILES[question.scene]["audience"])
    return "、".join(dict.fromkeys(pieces))


def build_summary(question: Question) -> list[str]:
    base = FRAME_PROFILES[question.frame]["summary"][:]
    options = extract_options(question.title)
    if len(options) >= 2:
        base[0] = f"如果题目里同时出现“{options[0]}”和“{options[1]}”，不要只按热度选，要按岗位入口、时间成本和现有证据链选。"
    if question.track:
        base.append(TRACK_PROFILES[question.track]["focus"])
    else:
        base.append(SCENE_PROFILES[question.scene]["focus"])
    return base[:3]


def build_section_one(question: Question) -> list[str]:
    frame_title = FRAME_PROFILES[question.frame]["title"]
    scene_focus = SCENE_PROFILES[question.scene]["focus"]
    track_focus = TRACK_PROFILES[question.track]["focus"] if question.track else ""
    paragraphs = [
        frame_title,
        scene_focus,
    ]
    if track_focus:
        paragraphs.append(track_focus)
    options = extract_options(question.title)
    if len(options) >= 2:
        paragraphs.append(
            f"也就是说，这题真正要拆的，不是“{options[0]} 还是 {options[1]}”本身，而是你现在更需要哪条主线来放大自己的投入。"
        )
    else:
        paragraphs.append("你现在最需要做的，不是继续搜更多观点，而是把自己的阶段约束、岗位目标和可投入时间摆到同一张桌子上。")
    return paragraphs


def build_section_two(question: Question) -> tuple[list[str], list[str]]:
    axes = gather_axes(question)
    intro = []
    if question.track:
        intro.append(f"如果你打算继续沿着 {question.track} 这条线走，下面这三个变量通常比“别人怎么选”更重要。")
    else:
        intro.append("这类题看起来复杂，但真正决定结果的变量通常没有那么多。")
    intro.append("先把变量看清，再决定要不要换方向、换平台或者延长准备周期，效率会高很多。")
    return intro, axes


def build_section_three(question: Question) -> tuple[list[str], list[str]]:
    intro = []
    if question.track:
        intro.append(f"如果你最终还是想走 {question.track}，那最少要把下面这些东西补到能被面试官识别的程度。")
    else:
        intro.append("无论最后选哪条路，真正能帮你过筛的，还是那些能写进简历、能在面试里展开的硬证据。")
    intro.append("不要再继续只看路线图或者囤课程，优先把“能证明自己”的部分做出来。")
    return intro, gather_must_build(question)


def build_section_four(question: Question) -> list[tuple[str, str]]:
    if question.stage in {"大一", "大二"}:
        return [
            ("第 1 阶段（0-30 天）", "收束一条主方向，补语言和基础课主干，不再同时铺太多线。"),
            ("第 2 阶段（30-60 天）", "做一个可运行、可复盘的小项目，把代码、调试和文档留痕做出来。"),
            ("第 3 阶段（60-90 天）", "开始接触更接近岗位的项目、竞赛、实验室或实习入口，提前建立证据链。"),
        ]
    if question.stage in {"大三", "大四", "研一", "研二", "研三", "毕业"}:
        return [
            ("第 1 阶段（0-30 天）", "只保留一条主线，盘点简历，补掉最明显的短板。"),
            ("第 2 阶段（30-60 天）", "把一个项目打磨到能讲深度、讲取舍、讲问题定位。"),
            ("第 3 阶段（60-90 天）", "开始针对岗位投递、模拟面试和复盘，把准备动作真正接到招聘窗口上。"),
        ]
    return [
        ("第 1 阶段（0-30 天）", "先做诊断：你要换的是行业、岗位还是技术栈，不要三件事同时动。"),
        ("第 2 阶段（30-60 天）", "补目标岗位缺口，把能迁移的项目和成果重新包装成下一跳语言。"),
        ("第 3 阶段（60-90 天）", "用简历、投递和面试反馈验证路线，而不是只在脑子里继续纠结。"),
    ]


def build_last_line(question: Question) -> str:
    options = extract_options(question.title)
    base = FRAME_PROFILES[question.frame]["closing"]
    if len(options) >= 2:
        return f"最后一句话：别再抽象地争论“{options[0]} 还是 {options[1]}”。先看哪条线更能在接下来的窗口里，帮你做出像样的岗位证据链。"
    if question.track:
        return f"最后一句话：{question.track} 这条线能不能走，不取决于它热不热，而取决于你能不能把基础、项目和岗位入口接起来。"
    return base


def build_article(question: Question) -> str:
    intro_1 = stable_pick(INTRO_PATTERNS, question.url)
    intro_2 = stable_pick(TRANSITION_PATTERNS, question.title)
    summary = build_summary(question)
    sec1 = build_section_one(question)
    sec2_intro, sec2_axes = build_section_two(question)
    sec3_intro, sec3_items = build_section_three(question)
    sec4_plan = build_section_four(question)
    mistakes = gather_mistakes(question)
    source_tags = " / ".join(question.sections[:3]) if question.sections else "源问题库"

    lines: list[str] = [
        f"# {question.title}",
        "",
        f"> 适合人群：{audience_line(question)}",
        f"> 原始问题：[{question.raw_title}]({question.url})",
        f"> 问题标签：{question.primary_category}｜{question.frame}｜{source_tags}",
        "",
        intro_1,
        "很多时候，你缺的不是另一篇“别人怎么选”的经验帖。",
        "而是一个更不容易把自己带偏的拆题框架。",
        intro_2,
        "",
        "## 先给结论",
        "",
    ]
    for item in summary:
        lines.append(f"- {item}")
    lines.extend(
        [
            "",
            f"## {FRAME_PROFILES[question.frame]['heading1']}",
            "",
        ]
    )
    for item in sec1:
        lines.append(item)
        lines.append("")
    lines.extend([f"## {FRAME_PROFILES[question.frame]['heading2']}", ""])
    for item in sec2_intro:
        lines.append(item)
        lines.append("")
    for idx, axis in enumerate(sec2_axes, 1):
        lines.append(f"{idx}. {axis}")
    lines.extend(["", "## 三、接下来最少要补什么", ""])
    for item in sec3_intro:
        lines.append(item)
        lines.append("")
    for item in sec3_items:
        lines.append(f"- {item}")
    lines.extend(["", "## 你现在最容易做错的 3 件事", ""])
    for item in mistakes:
        lines.append(f"- {item}")
    lines.extend(["", f"## {FRAME_PROFILES[question.frame]['heading4']}", ""])
    for phase, desc in sec4_plan:
        lines.append(f"- {phase}：{desc}")
    lines.extend(["", "## 最后一条判断", "", build_last_line(question), ""])
    return "\n".join(lines)


TRACK_LABELS = {
    "AI算法与数据": "AI / 算法 / 数据",
    "嵌入式与硬件": "嵌入式 / 硬件 / 车端",
    "客户端前端与图形音视频": "客户端 / 前端 / 图形 / 音视频",
    "Java后端与云原生": "Java / 后端 / 云原生",
    "C++与系统": "C++ / Linux / 系统",
    "测试运维与安全": "测试 / 运维 / 安全",
}

SCHOOL_MARKERS = [
    "C9",
    "华五",
    "QS200",
    "985",
    "211",
    "双一流",
    "中九",
    "末9",
    "双非",
    "一本",
    "二本",
    "三本",
    "民办",
    "海硕",
    "硕九",
]

DOMAIN_MARKERS = [
    "无人机",
    "地面站",
    "机器人",
    "自动驾驶",
    "车载",
    "ROS2",
    "ROS",
    "音视频",
    "Qt",
    "上位机",
    "工业软件",
    "CV",
    "NLP",
    "大模型",
    "推荐",
    "图形",
    "游戏",
    "UE5",
    "嵌入式",
    "Linux",
    "驱动",
    "单片机",
    "STM32",
    "BSP",
    "FPGA",
    "存储",
    "网络",
    "编译器",
    "测试",
    "运维",
    "网安",
    "安全",
]

CONSTRAINT_MARKERS = [
    "无实习",
    "0实习",
    "无项目",
    "0项目",
    "无 paper",
    "无paper",
    "基础薄弱",
    "零基础",
    "gap",
    "被裁",
    "外包",
    "导师不放实习",
    "调剂",
    "二战",
    "工作4个月",
    "工作半年",
    "工作1年",
    "工作2年",
    "工作3年",
    "工作5年",
    "工作7年",
    "工作14年",
]

ENGINEERING_BG_MARKERS = [
    "通信",
    "电子",
    "控制",
    "自动化",
    "机械",
    "测绘",
    "物联网",
    "车载",
    "无人机",
    "嵌入式",
    "单片机",
    "驱动",
    "Linux",
    "Qt",
    "音视频",
    "图形",
    "FPGA",
    "存储",
    "网络",
]

URGENT_MARKERS = [
    "秋招",
    "春招",
    "找工作",
    "上岸",
    "offer",
    "实习",
    "明年",
    "半年",
    "三个月",
    "一个月",
    "入职",
]

WEAK_MARKERS = [
    "无实习",
    "0实习",
    "无项目",
    "0项目",
    "基础薄弱",
    "零基础",
    "不会",
    "混日子",
    "技术停滞",
]

HEADING_TEMPLATES = {
    "选择题": [
        ["先说我的判断", "我为什么更偏这个答案", "如果我是你，接下来会怎么做", "什么情况下我会反过来建议你"],
        ["我的倾向", "别被表面选项带偏", "更稳的走法", "这几个坑先别踩"],
        ["直接给你答案", "为什么不是另一个选项", "现在最该推进的事", "什么时候另一条路会更合适"],
    ],
    "学习路线题": [
        ["先别急着铺路线图", "你现在最该补的不是全部", "更适合你的推进顺序", "这些弯路先别走"],
        ["先说我的建议", "为什么你现在不能乱学", "按这个顺序推进更稳", "做到什么程度才算能投"],
        ["这题别学成大杂烩", "你真正要先定的东西", "如果是我，我会这样学", "哪些动作现在最浪费时间"],
    ],
    "求职困境题": [
        ["先把结论放前面", "你现在卡住的大概率不是天赋", "怎么止损比怎么焦虑更重要", "先别再做这些动作"],
        ["先别急着放弃", "问题通常出在这几层", "下一步怎么救", "这几个误区最伤"],
        ["我的判断", "你不是完全没机会", "真正该补的地方", "接下来别再横跳"],
    ],
    "转型题": [
        ["这条路能不能走", "你手里最值钱的筹码是什么", "更适合你的切入点", "下一步别再铺得太散"],
        ["先说能不能转", "为什么我不建议你硬拐", "更稳的入口在哪里", "哪些坑会把你越带越偏"],
        ["直接说结论", "你现在最该利用的背景", "我更建议你这样切", "接下来三步怎么落地"],
    ],
    "升学题": [
        ["先说我的判断", "读研/读博到底能不能解决你现在的问题", "如果不想继续拖，接下来怎么走", "什么时候我才会反过来建议你继续读"],
        ["先别把升学当默认答案", "你现在真正缺的是什么", "更现实的走法", "哪些情况适合继续读"],
        ["我的倾向", "问题不在学历名字本身", "你更该补的东西", "再读下去得满足什么条件"],
    ],
    "在职发展题": [
        ["先说我的判断", "你现在最值钱的东西是什么", "下一步应该怎么切", "别一着急就这么干"],
        ["这时候别轻易从零重来", "哪些经验还能迁移", "更稳的换法", "最容易把自己玩死的操作"],
        ["直接说结论", "为什么我不建议你硬换", "怎么把当前经验变现", "什么时候才值得大换轨"],
    ],
    "认知题": [
        ["直接回答你", "这件事真正重要的地方", "它对找工作到底意味着什么"],
        ["先给结论", "别被一句话带偏", "真正该怎么理解和使用它"],
        ["这事怎么理解更准", "为什么很多人容易理解偏", "对职业规划的实际影响"],
    ],
    "职业发展题": [
        ["先说我的判断", "你这个问题里真正要拆的是什么", "如果我是你，我会怎么推进", "这几个坑先别踩"],
        ["我的看法", "别把问题想得太虚", "更接地气的走法", "什么时候要果断调整"],
        ["直接说结论", "为什么我会这么建议", "接下来先做哪几件事", "别再被这些东西拖住"],
    ],
}


def has_any(text: str, keywords: list[str]) -> bool:
    lowered = text.lower()
    return any(keyword.lower() in lowered for keyword in keywords)


def extract_hits(text: str, keywords: list[str], limit: int = 3) -> list[str]:
    lowered = text.lower()
    hits: list[str] = []
    for keyword in keywords:
        if keyword.lower() in lowered and keyword not in hits:
            hits.append(keyword)
        if len(hits) >= limit:
            break
    return hits


def pretty_track(question: Question) -> str:
    if question.track:
        return TRACK_LABELS.get(question.track, question.track)
    return question.primary_category


def background_sentence(question: Question) -> str:
    school_hits = extract_hits(question.title, SCHOOL_MARKERS, 2)
    domain_hits = extract_hits(question.title, DOMAIN_MARKERS, 3)
    constraint_hits = extract_hits(question.title, CONSTRAINT_MARKERS, 2)
    pieces: list[str] = []

    if school_hits:
        pieces.append("背景里带着 " + "、".join(school_hits))
    if question.stage:
        pieces.append(f"现在节点在 {question.stage}")
    if domain_hits:
        pieces.append("手里已经有 " + "、".join(domain_hits) + " 这类信息")
    if constraint_hits:
        pieces.append("当前最大的卡点是 " + "、".join(constraint_hits))

    if not pieces:
        return "你这个题别急着先找标准答案。题目里真正重要的，通常不是方向名字，而是你现阶段能拿什么去换下一步机会。"
    return "你这个题里，关键信息其实给得挺全了：" + "；".join(pieces) + "。"


def recommended_paths(question: Question) -> list[str]:
    title = question.title

    if has_any(title, ["无人机", "地面站", "机器人", "自动驾驶", "车载", "ROS", "ROS2"]):
        return ["Linux C++ 应用 / 设备软件", "机器人 / 自动驾驶相关 C++ 工程", "嵌入式 Linux / 车端软件"]
    if has_any(title, ["Qt", "上位机", "工业软件"]):
        return ["Qt / 上位机 / 工业软件", "桌面端 / 客户端工具链", "补 Linux C++ 后再切更底层方向"]
    if has_any(title, ["音视频", "RTC", "WebRTC", "FFmpeg", "腾讯会议", "直播"]):
        return ["音视频 C++ 工程", "实时通信 / 网络传输", "客户端 + 性能优化路线"]
    if has_any(title, ["图形", "渲染", "UE5", "游戏", "引擎"]):
        return ["图形 / 渲染 / 游戏客户端", "工具链 / 编辑器", "C++ 客户端工程"]
    if has_any(title, ["CV", "NLP", "大模型", "算法", "推荐", "模型"]):
        return ["模型部署 / 推理服务", "AI 应用工程 / 平台工程", "继续做算法但补工程落地"]
    if has_any(title, ["网安", "安全", "渗透"]):
        return ["安全开发 / 安全工程", "运维安全 / 平台侧安全", "如果转开发，先从后端或平台工程切"]
    if has_any(title, ["测试", "测开", "运维"]):
        return ["测试开发 / 自动化平台", "运维平台 / SRE", "如果转开发，先选最邻近的平台后端"]

    if question.track == "C++与系统":
        return ["Linux C++ 开发", "系统 / 网络 / 存储相关岗位", "和现有项目最接近的设备或平台软件岗"]
    if question.track == "Java后端与云原生":
        return ["Java 后端", "业务服务端", "云原生 / 平台工程"]
    if question.track == "AI算法与数据":
        return ["算法 / 推荐 / CV / NLP", "模型部署 / AI 工程", "数据 / 评测 / 平台类岗位"]
    if question.track == "嵌入式与硬件":
        return ["嵌入式 Linux", "驱动 / BSP / 固件", "车端 / 设备端软件"]
    if question.track == "客户端前端与图形音视频":
        return ["客户端 / 前端", "图形 / 音视频", "Qt / 工具链 / 桌面端"]
    if question.track == "测试运维与安全":
        return ["测试开发", "运维 / 平台工程", "安全工程"]
    return []


def specific_hint_paragraphs(question: Question) -> list[str]:
    title = question.title
    hints: list[str] = []

    if has_any(title, ["导师"]):
        hints.append("涉及导师或研究方向时，我通常更看三件事：课题和就业主线是不是完全错位、导师放不放实习、你能不能在组里拿到真正能写进简历的项目。单看导师名气，意义没那么大。")
    if has_any(title, ["华为OD", "od"]):
        hints.append("OD 可以当过渡站，但别把它当终点。只要接，你就得提前想清楚：这份经历一年后能不能支撑你往更正规的研发岗跳。")
    if has_any(title, ["国企", "外企", "银行", "中科院"]):
        hints.append("这类选择别只看牌子。真正要比的是：岗位是否真做研发、代码量和 ownership 有多少、团队技术氛围如何，以及这份经历下一跳的识别度。")
    if has_any(title, ["无实习", "0实习"]):
        hints.append("没有实习不等于没机会，但这会逼着你把项目做得更像真实研发。如果项目也很虚，面试官基本很难相信你能直接上手。")
    if has_any(title, ["无项目", "0项目"]):
        hints.append("如果项目也空，那先别在方向细分上纠结太久。先把一个能写进简历、能讲 10 分钟以上的项目补起来，比继续看十篇路线图更有用。")
    if re.search(r"\d+岁", title):
        hints.append("年龄本身不是最先卡你的东西。真正决定你能不能转过去的，是你愿不愿意用接下来的几个月，把证据链重新搭起来，并接受从相邻入口重新切。")
    if has_any(title, ["大厂"]):
        hints.append("大厂不是一种岗位，而是一堆完全不同的岗位集合。很多人不是能力不够，而是把大厂当成单一目标，结果投递、准备、项目都一直发散。")

    return hints[:2]


def build_action_points(question: Question) -> list[str]:
    points: list[str] = []
    paths = recommended_paths(question)
    must_build = gather_must_build(question)

    if paths:
        points.append("先把方向收成 1 到 2 条，不要继续全都想要：" + " / ".join(paths[:2]))
    if must_build:
        points.append("优先补最能决定过筛的那几样东西：" + " / ".join(must_build[:3]))
    if question.scene in {"求职与Offer选择", "转码与非科班"} or has_any(question.title, ["秋招", "春招", "找工作", "实习"]):
        points.append("按目标岗位重写简历和项目描述，不要再用一份泛简历乱投。")
    if has_any(question.title, ["无实习", "0实习", "无项目", "0项目"]):
        points.append("尽快补一个能说清问题、方案、调试过程和结果的项目，哪怕规模不大，也比空白强。")
    if question.scene == "在职发展与跳槽" or has_any(question.title, ["跳槽", "被裁", "社招", "外包"]):
        points.append("别从零重学一整套陌生栈，先围绕可迁移经验去补最短短板。")

    unique: list[str] = []
    for item in points:
        if item not in unique:
            unique.append(item)
    return unique[:4]


def build_pitfall_points(question: Question) -> list[str]:
    points = gather_mistakes(question)
    title = question.title
    extras: list[str] = []
    if has_any(title, ["Java"]) and has_any(title, ["C++", "cpp"]):
        extras.append("别因为听说哪门语言岗位多，就把原来最能复用的积累直接清零。")
    if has_any(title, ["考研", "读研", "读博"]):
        extras.append("别把继续读书当成默认正确答案，尤其是在你连未来想走哪条线都没定的时候。")
    if has_any(title, ["offer", "国企", "外企", "大厂"]):
        extras.append("别只看公司名字或城市，岗位内容和下一跳识别度往往更关键。")
    if has_any(title, ["Qt", "嵌入式", "音视频", "图形"]):
        extras.append("别把方向名词混着学。不同岗位的项目和面试重点差得很大。")
    if has_any(title, ["无实习", "0实习", "无项目", "0项目"]):
        extras.append("别继续囤课。现在最缺的不是资料，而是能证明你会做事的材料。")

    for item in extras:
        if item not in points:
            points.append(item)
    return points[:4]


def build_cognition_answer(question: Question) -> tuple[list[str], list[str], list[str], list[str]]:
    title = question.title
    opening: list[str]
    analysis: list[str] = []
    actions: list[str] = []
    closing: list[str] = []

    if "一个意思" in title:
        opening = [
            "不是完全一个意思，但很多公司会混着用。",
            "更接地气地说，研发岗通常是一个更大的集合词，开发岗往往是其中最常见的一类落地角色。你真正要看的不是名字，而是这岗位到底写不写代码、碰不碰核心系统、有没有明确的工程产出。",
        ]
        analysis.append("如果一个 JD 只写“研发工程师”，那就继续往下看职责和技术栈；如果职责非常虚，只谈协调和支持，不谈代码和系统，那这个岗位对后续跳槽的帮助通常也会打折。")
    elif "对吗" in title:
        opening = [
            "这个说法通常只对一半，不能直接拿来当结论。",
            "技术问题一旦被说成一句绝对判断，往往都会丢掉上下文。真正该看的是：这个说法放在什么岗位、什么项目、什么工程约束下成立。",
        ]
        analysis.append("你如果把这种话直接背到面试里，反而容易显得很虚。更好的讲法是：先说它在哪些情况下成立，再说什么时候不成立。")
    elif has_any(title, ["有前景吗", "有没有前景", "有前途吗", "机会多吗"]):
        opening = [
            "有前景，但前提不是“这个方向名字听起来高级”，而是你能不能进到真正做这件事的岗位里。",
            "很多方向的问题，不是行业没机会，而是普通人的进入门槛、项目要求和城市分布跟想象不一样。这个要提前想清楚。",
        ]
        analysis.append("判断前景时，我会先看三件事：岗位量、门槛和可迁移性。只看长期故事，不看进入成本，最后很容易把自己带偏。")
    elif "好习惯" in title:
        opening = [
            "可以用，但别让它替你思考。",
            "像 AI 辅助写代码这种工具，真正有价值的地方在于提效、查漏和开思路，不在于帮你跳过基础。你如果把它当外挂还行，当大脑就很危险。",
        ]
        analysis.append("最稳的用法是：先自己想，再让工具补；关键逻辑、接口设计、边界条件和调试过程，最好还是自己兜住。")
    elif has_any(title, ["算不算", "是不是一个好的去处"]):
        opening = [
            "能去，但要看你把它当跳板、保底还是长期主线。",
            "很多所谓“好不好去”的问题，没有统一答案。关键是这份经历能不能帮你积累下一跳真正认的能力。",
        ]
        analysis.append("如果这份岗位能给你真实代码、真实项目、真实排障经验，它就有价值；如果只是名字好看、内容很虚，那后面你还是得补课。")
    else:
        opening = [
            "这类问题别急着看结论，先把上下文补齐。",
            "很多一句话判断之所以容易误导人，不是因为它完全错，而是因为它把岗位差异、阶段差异和工程语境都省略了。",
        ]
        analysis.append("真正靠谱的判断方式，是先看它放在哪类岗位成立，再看它对你接下来的求职有没有实际帮助。")

    analysis.extend(specific_hint_paragraphs(question))
    if question.track:
        analysis.append(
            f"放到求职里看，这个问题最后还是会回到 {pretty_track(question)} 这条线上：你到底有没有和这类岗位匹配的项目、基础和表达。"
        )
    actions = build_action_points(question)
    closing = build_pitfall_points(question)
    return opening, analysis[:3], actions, closing[:3]


def build_choice_answer(question: Question) -> tuple[list[str], list[str], list[str], list[str]]:
    title = question.title
    hardware_bg = has_any(title, ENGINEERING_BG_MARKERS)
    urgent = has_any(title, URGENT_MARKERS)
    weak = has_any(title, WEAK_MARKERS)
    ai_bg = has_any(title, ["CV", "NLP", "大模型", "算法", "推荐", "模型"])

    opening: list[str]
    analysis: list[str] = []
    actions: list[str] = build_action_points(question)
    reverse: list[str] = []

    if has_any(title, ["Java"]) and has_any(title, ["C++", "cpp"]):
        if hardware_bg:
            opening = [
                "如果只给一个答案，我更偏你继续往 C++ 这条线走。",
                "不是因为 C++ 更高级，而是因为你的背景大概率和 Linux、设备、系统、音视频、车端这些入口更接得上。你现在最值钱的，是把已有工程背景接到岗位，而不是把自己重新练成一个没有上下文的 Java 初学者。",
            ]
            reverse.append("只有一种情况我会反过来建议你转 Java：你离招聘窗口已经很近、项目和实习又几乎空白，而且目标只是先尽快上岸。")
        elif urgent and weak:
            opening = [
                "如果你现在最优先的是尽快找工作，我会更偏向 Java / 后端。",
                "原因不是它一定比 C++ 好，而是它的上手路径更直，项目和面试材料更容易在短时间内补出来。前提是你要接受：这是先上岸，再慢慢扩线，不是一步到位选终身方向。",
            ]
            reverse.append("如果你已经有比较像样的 C++ / Linux / 项目积累，或者明确想进设备、车端、音视频、系统岗，那就别为了所谓“岗位多”把原来的积累全丢了。")
        else:
            opening = [
                "这类题我不会按语言热度来选，我会看哪条线更能复用你现在手里的东西。",
                "如果你现有项目、课程、实习明显更靠近 Linux / 系统 / 设备侧，那就守住 C++；如果你几乎没有这类积累，而且目标就是尽快去业务后端上岸，那 Java 会更现实。",
            ]
            reverse.append("你最后真正该比较的，不是语言名字，而是你能不能在 3 到 6 个月里补出像样的岗位证据链。")
    elif has_any(title, ["考研", "读研", "保研"]) and has_any(title, ["就业", "工作", "找工作", "上岸"]):
        if question.stage in {"大一", "大二", "大三", "本科"} and not urgent:
            opening = [
                "如果你现在离正式就业窗口还远，而且手里的项目、实习和基础都还不够，我不反对继续读研。",
                "但前提是：你得知道自己读研是为了补时间和证据链，而不是单纯把决策往后拖。方向没定、项目不做、实习不碰，读几年照样会回到同一个问题。",
            ]
            reverse.append("如果你只是因为现在心虚才想继续考，那我反而更建议先把项目、实习和岗位判断补起来。很多人的问题不是学历不够，而是材料太空。")
        else:
            opening = [
                "如果你已经站在求职窗口附近，或者已经工作了一段时间，我一般不建议再把读书当成逃生按钮。",
                "读研当然可能有帮助，但它能解决的更多是时间问题，不会自动解决方向、项目和岗位匹配问题。你现在最缺什么，要先想清楚。",
            ]
            reverse.append("只有当你目标岗位确实门槛更高，而且你也愿意把研究方向和就业入口严丝合缝对齐，我才会建议你继续往上读。")
    elif has_any(title, ["测开", "测试"]) and has_any(title, ["开发", "后端"]):
        opening = [
            "如果你长期想走纯研发主线，我更偏开发岗；如果你对自动化、平台、稳定性、本质上也喜欢工程问题，测开不丢人。",
            "问题不在于测开是不是“次一等”，而在于你以后想把自己积累成什么样的人。想走业务研发，就尽量别在早期把主线带偏；想走质量平台或基础设施，测开反而可能更合适。",
        ]
        reverse.append("只有当测开岗位实际上做的是自动化平台、质量工程、工具链，而且技术深度不浅时，我才会把它放到和开发岗同一层级去看。")
    elif has_any(title, ["国企", "外企"]) and has_any(title, ["大厂"]):
        opening = [
            "这类题我不会先看平台名字，我会先看岗位内容。",
            "如果大厂给你的是真研发、能碰核心系统、能积累强项目，那我更偏大厂；如果所谓大厂只是边缘岗位，而另一边虽然平台没那么亮，但能做真实研发，那就别被名字绑架。",
        ]
        reverse.append("你最后真正该比较的，是岗位内容、团队氛围、代码量、成长速度和下一跳识别度，不是海报上的 logo。")
    elif has_any(title, ["嵌入式"]) and has_any(title, ["后端", "Java"]):
        if hardware_bg:
            opening = [
                "如果你本身就是电子、控制、通信、机械、电气这种背景，我更偏向嵌入式 / 设备侧。",
                "这不是说后端不好，而是你的专业背景和项目经验更容易在嵌入式这条线里形成优势。硬切后端，相当于把原来最能讲的东西打薄了。",
            ]
            reverse.append("如果你对硬件和调试真的没兴趣，而且你的目标就是尽快在互联网业务研发上岸，那再转后端也可以，但要接受从头补项目和八股。")
        else:
            opening = [
                "如果你没有明显的硬件 / 系统背景，只是听说嵌入式没那么卷，我不会盲推你过去。",
                "嵌入式不是避风港，它只是另一套门槛。要不要去，看你愿不愿意面对板子、调试、驱动、系统问题，而不是看它听起来稳不稳。",
            ]
            reverse.append("只有当你本来就有 Linux、单片机、驱动或设备项目，或者你明确喜欢系统和硬件交界的问题，我才会更主动建议你往嵌入式收。")
    elif has_any(title, ["音视频"]) and has_any(title, ["AI 应用", "AI应用", "大模型", "算法"]):
        if has_any(title, ["一直在学音视频", "音视频项目", "分布式IM", "腾讯会议", "WebRTC", "FFmpeg"]):
            opening = [
                "如果你已经有音视频积累，我更建议先把音视频这条线走深，而不是因为 AI 热就突然换主线。",
                "音视频不是轻方向，它本身就有门槛、有工程深度、也有不错的迁移性。你手里已经有筹码时，最怕的是为了追热点把原来最能打的点打散。",
            ]
            reverse.append("只有当你已经做过比较像样的 AI 项目，或者你明确想往模型应用工程走，而且愿意从零补一整套工程链路，我才会建议你切到 AI 应用。")
        else:
            opening = [
                "如果你两边都没有很深的积累，我会先看哪条路更容易在短期内做出像样项目。",
                "纯从上岸角度看，音视频通常更工程、更垂直；AI 应用更吃项目质量和对数据、模型、评测的理解。你别被风口带着跑，先看自己能补出哪条线的证据链。",
            ]
            reverse.append("真正适合转 AI 应用的人，至少得愿意面对模型、数据、评测和部署这整条链，而不是只会调几个 API。")
    else:
        opening = [
            "这种选择题，我更建议你先按“哪条线更能复用你现在的积累”来选，而不是按热度或者想象选。",
            "说白了，普通人做选择时最怕的不是选错，而是每条线都只摸一点，结果哪条线都不成形。",
        ]
        reverse.append("如果另一条线能明显更快帮你做出项目、实习或者简历证据链，那它就值得重新考虑。")

    analysis.append(background_sentence(question))
    analysis.extend(specific_hint_paragraphs(question))
    if paths := recommended_paths(question):
        analysis.append("说到底，你不是非要二选一，而是要先把主线收成更像岗位入口的 1 到 2 条，比如：" + " / ".join(paths[:3]) + "。")
    return opening, analysis[:3], actions, reverse[:2] or build_pitfall_points(question)[:2]


def build_learning_answer(question: Question) -> tuple[list[str], list[str], list[str], list[str]]:
    opening = [
        "先别继续找最全学习路线了。你现在更需要的，不是再收集一份更长的清单，而是先把岗位入口定下来。",
        f"如果你想走 {pretty_track(question)} 这条线，那学习顺序一定要围着岗位来排，而不是围着课程目录来排。很多人学不出来，不是因为不努力，而是因为一直在并行铺太多东西。",
    ]
    analysis = [
        background_sentence(question),
        "路线题最怕的就是先学语言、再学框架、再学一点算法、再看一点操作系统，最后哪样都沾了点，但面试官一追项目和工程细节就空了。",
    ]
    analysis.extend(specific_hint_paragraphs(question))
    if paths := recommended_paths(question):
        analysis.append("你现在更需要的不是一张更长的表，而是先确认自己更像哪类岗位入口：" + " / ".join(paths[:3]) + "。")

    actions = build_action_points(question)
    if recommended_paths(question):
        actions.insert(0, "先决定你到底是准备投哪类岗位：" + " / ".join(recommended_paths(question)[:3]))

    pitfalls = build_pitfall_points(question)
    return opening, analysis[:3], actions[:4], pitfalls[:3]


def build_job_search_answer(question: Question) -> tuple[list[str], list[str], list[str], list[str]]:
    title = question.title
    opening = [
        "先把结论放前面：大多数这种情况，还不到“彻底放弃这个方向”的程度。",
        "更常见的情况是，你现在的证据链还不够像目标岗位候选人。方向当然可能有问题，但通常不是第一层问题。很多时候，真正卡你的是项目太虚、路线太散、投递节奏太晚或者表达太弱。",
    ]

    if has_any(title, ["被裁", "外包"]):
        opening.append("如果你已经被裁或者在外包里待过一段时间，接下来最重要的不是面子，而是先把下一跳能复用的技能链守住。别为了逃离当前状态，直接去学一条和自己经历完全断开的新路。")

    analysis = [background_sentence(question)]
    analysis.extend(specific_hint_paragraphs(question))
    analysis.append("如果你现在还在反复问“是不是不适合做开发”，那我会先让你回头看简历和项目，而不是先否定自己。很多人并不是不适合，只是还没有拿出像样材料。")

    actions = build_action_points(question)
    if has_any(title, ["面试", "挂了", "不顺", "全挂"]):
        actions.append("把最近 3 到 5 次面试挂点写出来，分清是项目、基础、表达还是岗位错配，不要只笼统地说“面试不顺”。")

    pitfalls = build_pitfall_points(question)
    return opening[:3], analysis[:3], actions[:4], pitfalls[:4]


def build_transition_answer(question: Question) -> tuple[list[str], list[str], list[str], list[str]]:
    opening = [
        "能转，但我不建议你硬拐。",
        "对大多数转型问题来说，最稳的走法永远不是从零重开一条完全陌生的赛道，而是从离你现有背景最近的入口切进去。这样你原来的经历不会白费，补课成本也可控。",
    ]

    paths = recommended_paths(question)
    if paths:
        opening.append("如果我是你，我会优先从这些更接得上的入口里挑：" + " / ".join(paths[:3]) + "。")

    analysis = [background_sentence(question)]
    analysis.extend(specific_hint_paragraphs(question))
    analysis.append("很多人转型失败，不是因为方向本身错，而是起手就想一步切到最热门、最远、最不像自己的那条路。这个成本通常太高。")

    actions = build_action_points(question)
    pitfalls = build_pitfall_points(question)
    return opening[:3], analysis[:3], actions[:4], pitfalls[:4]


def build_study_answer(question: Question) -> tuple[list[str], list[str], list[str], list[str]]:
    title = question.title

    if has_any(title, ["导师", "保研"]):
        opening = [
            "我的判断是：方向当然重要，但导师和组里的真实环境，很多时候比方向名字更影响你后面能不能顺利就业。",
            "如果一个方向听起来很对口，但导师不放实习、项目偏纯论文、你很难拿到工程产出，那它对就业的帮助很可能还不如一个稍微不那么“对口”但更能让你做事的组。",
        ]
    elif has_any(title, ["读博", "博士"]):
        opening = [
            "如果你不是明确想走研究路线，我 generally 不建议把读博当成拖延就业的方式。",
            "读博当然能拉长时间线，但也会把路径锁得更深。很多人读到一半才发现自己真正想要的是工程岗位，那时候回头成本会更高。",
        ]
    else:
        opening = [
            "我不会把继续读书当默认正确答案。",
            "读研能解决时间问题，但不会自动解决方向问题。如果你现在连未来想走哪条线都没想清楚，那继续读很容易只是把决策往后推。",
        ]

    analysis = [background_sentence(question)]
    analysis.extend(specific_hint_paragraphs(question))
    analysis.append("真正该判断的是：继续读能不能帮你补到项目、实习、研究方向和岗位入口的那层证据链。如果不能，学历再高也很难替你兜底。")

    actions = build_action_points(question)
    pitfalls = build_pitfall_points(question)
    return opening[:3], analysis[:3], actions[:4], pitfalls[:4]


def build_work_answer(question: Question) -> tuple[list[str], list[str], list[str], list[str]]:
    opening = [
        "如果你已经工作了一段时间，我不建议你因为焦虑就从零重练一整套完全陌生的栈。",
        "更稳的走法，一般都是先盘点当前经验里哪些还能迁移，再围绕下一跳岗位补最短的短板。这样转得慢一点，但成功率通常高得多。",
    ]
    if has_any(question.title, ["被裁", "外包", "OD"]):
        opening.append("你现在最需要的不是一个听起来很帅的新方向，而是一个能尽快把你重新拉回正常职业轨道的可执行方案。")

    analysis = [background_sentence(question)]
    analysis.extend(specific_hint_paragraphs(question))
    analysis.append("工作几年之后再做方向调整，最怕的不是晚，而是乱。你一乱，原来的行业经验、项目经验和岗位认知都会快速贬值。")

    actions = build_action_points(question)
    pitfalls = build_pitfall_points(question)
    return opening[:3], analysis[:3], actions[:4], pitfalls[:4]


def build_generic_answer(question: Question) -> tuple[list[str], list[str], list[str], list[str]]:
    opening = [
        "这类题别急着先问市场怎么说，先看你自己的条件和约束怎么摆。",
        "职业规划真正有用的答案，通常都不是一句口号，而是能不能把你现在手里的东西，顺着一条主线慢慢变成岗位认可的材料。",
    ]
    analysis = [background_sentence(question)]
    analysis.extend(specific_hint_paragraphs(question))
    analysis.append("你现在最需要做的，往往不是再多看十个方向，而是先把最像自己的那条线走得更深一点。")
    actions = build_action_points(question)
    pitfalls = build_pitfall_points(question)
    return opening[:3], analysis[:3], actions[:4], pitfalls[:4]


def enrich_actions(question: Question, actions: list[str]) -> list[str]:
    title = question.title
    enriched = list(actions)

    if has_any(title, ["研一", "研二", "大三", "大四", "秋招", "春招"]):
        enriched.append("给自己设一个明确窗口：未来 2 到 3 个月只围绕一条主线补项目、投递和面试，不再频繁改方向。")
    if has_any(title, ["Java", "C++", "cpp"]):
        enriched.append("先别争语言优劣，先看哪门语言能让你把现有项目、课程和实习经历讲成一条连续故事。")
    if has_any(title, ["Qt", "音视频", "嵌入式", "Linux", "驱动", "算法", "AI"]):
        enriched.append("项目别再停留在“会做过”。要能讲清楚你做了什么、踩过什么坑、怎么调通、最后效果怎样。")
    if has_any(title, ["求职", "面试", "offer", "实习"]):
        enriched.append("开始投之前，先拿 3 个目标岗位 JD 对照你现在的简历，把最明显的短板先补掉。")

    unique: list[str] = []
    for item in enriched:
        if item not in unique:
            unique.append(item)
    return unique[:5]


def build_why_paragraph(question: Question) -> str:
    title = question.title
    track = pretty_track(question)

    if has_any(title, ["Java"]) and has_any(title, ["C++", "cpp"]):
        return "这类题最容易被网上那种“Java 岗多”“C++ 更有壁垒”的一句话带偏。对你真正有用的判断标准其实只有一个：未来几个月里，哪条线更容易让你拿出像样项目、像样简历和像样面试回答。"
    if has_any(title, ["考研", "读研", "保研", "读博"]):
        return "升学问题之所以总让人犹豫，不是因为书不能读，而是因为很多人没想清楚自己到底是缺时间、缺方向，还是缺能被岗位识别的材料。这个顺序一旦判断反了，后面会浪费很多年。"
    if has_any(title, ["无实习", "0实习", "无项目", "0项目", "面试不顺", "被裁"]):
        return "这类题通常不需要一个更宏大的职业故事，反而更需要先把当前最致命的短板补上。因为招聘从来不是看你想得多远，而是看你现在像不像一个能用的人。"
    if has_any(title, ["Qt", "音视频", "嵌入式", "Linux", "驱动", "图形", "游戏"]):
        return f"{track} 这种方向有一个共同点：名字下面其实是非常具体的工程入口。你只要能把入口找准，后面越做越深；但一旦方向名词混着学，很容易一年过去了还在门外转。"
    return "职业规划里最怕的，从来不是起点普通，而是一直没有把主线收住。只要主线不收，学习、项目、投递和面试都会一起发散。"


def detect_frame(title: str) -> str:
    text = title.lower()
    if has_any(text, ["是什么", "一个意思", "对吗", "怎么看待", "如何看待", "是不是", "算不算", "有前景", "有前途", "好习惯", "真的吗"]):
        return "认知题"
    if has_any(text, ["转码", "转行", "非科班", "跨专业"]):
        return "转型题"
    if has_any(text, ["考研", "保研", "读博", "读研", "二战", "调剂", "导师", "本校硕"]):
        return "升学题"
    if has_any(text, ["还是", "vs", "怎么选", "哪个更好", "该选哪条路", "值不值得", "要不要", "该不该", "怎么选择"]):
        return "选择题"
    if has_any(text, ["没offer", "无offer", "找不到工作", "求职无果", "面试不顺", "全挂", "挂了", "怎么办", "还有机会", "出路", "无实习", "被裁"]):
        return "求职困境题"
    if has_any(text, ["学习路线", "怎么学", "如何学习", "入门", "技术栈", "怎么准备", "项目推荐", "达到什么水平", "从哪里开始"]):
        return "学习路线题"
    if has_any(text, ["跳槽", "转正", "职业发展", "瓶颈", "工作之余", "社招", "在职", "外包"]):
        return "在职发展题"
    return "职业发展题"


def pick_headings(question: Question) -> list[str]:
    bank = HEADING_TEMPLATES.get(question.frame, HEADING_TEMPLATES["职业发展题"])
    return stable_pick(bank, question.url)


def append_block(lines: list[str], heading: str, paragraphs: list[str] | None = None, bullets: list[str] | None = None) -> None:
    lines.extend(["", f"## {heading}", ""])
    for paragraph in paragraphs or []:
        lines.append(paragraph)
        lines.append("")
    for bullet in bullets or []:
        lines.append(f"- {bullet}")


def build_blocks(question: Question) -> tuple[list[tuple[str, list[str], list[str]]], str]:
    if question.frame == "认知题":
        opening, analysis, actions, closing = build_cognition_answer(question)
    elif question.frame == "选择题":
        opening, analysis, actions, closing = build_choice_answer(question)
    elif question.frame == "学习路线题":
        opening, analysis, actions, closing = build_learning_answer(question)
    elif question.frame == "求职困境题":
        opening, analysis, actions, closing = build_job_search_answer(question)
    elif question.frame == "转型题":
        opening, analysis, actions, closing = build_transition_answer(question)
    elif question.frame == "升学题":
        opening, analysis, actions, closing = build_study_answer(question)
    elif question.frame == "在职发展题":
        opening, analysis, actions, closing = build_work_answer(question)
    else:
        opening, analysis, actions, closing = build_generic_answer(question)

    actions = enrich_actions(question, actions)
    headings = pick_headings(question)
    blocks: list[tuple[str, list[str], list[str]]] = []

    blocks.append((headings[0], opening, []))
    analysis_plus = list(analysis)
    analysis_plus.append(build_why_paragraph(question))
    blocks.append((headings[1], analysis_plus[:4], []))

    if actions:
        action_heading = headings[2] if len(headings) > 2 else "接下来怎么推进"
        blocks.append((action_heading, [], actions))

    if closing:
        close_heading = headings[3] if len(headings) > 3 else "这几个点先别做错"
        blocks.append((close_heading, [], closing))

    final_line = "别继续把问题想得太抽象。把主线收住，把证据链做出来，很多焦虑自然会下降。"
    if question.frame == "选择题":
        final_line = "最后还是那句话：别按热度选，按你手里的筹码和窗口期选。普通人真正赢的，往往不是最热门，而是最能持续积累。"
    elif question.frame == "转型题":
        final_line = "转型真正怕的，从来不是起点一般，而是同时开太多线程。先找最近的入口切进去，再慢慢升级，成功率会高很多。"
    elif question.frame == "求职困境题":
        final_line = "先把问题诊断准，再决定要不要换方向。很多人不是没机会，只是材料还没做成像样的岗位证据链。"
    elif question.frame == "升学题":
        final_line = "继续读还是先就业，都不是身份选择题，本质还是证据链选择题。能帮你补出下一跳材料的方案，才是更对的方案。"
    elif question.frame == "在职发展题":
        final_line = "已经工作的人做调整，最重要的不是酷，而是稳。能迁移的经验尽量别浪费，先把下一跳的把握做出来。"
    elif question.frame == "认知题":
        final_line = "技术判断一旦脱离岗位和工程语境，很多话都会变成半对半错。你真正要练的，是把概念放回真实场景里理解。"

    return blocks, final_line


def build_article(question: Question) -> str:
    source_tags = " / ".join(question.sections[:3]) if question.sections else "源问题库"
    lines: list[str] = [
        f"# {question.title}",
        "",
        f"> 适合人群：{audience_line(question)}",
        f"> 原始问题：[{question.raw_title}]({question.url})",
        f"> 问题标签：{question.primary_category}｜{question.frame}｜{source_tags}",
        "",
        background_sentence(question),
        "很多职业规划问题，真正难的都不是信息少，而是容易把注意力放错地方。",
        "所以这篇不按固定套路展开，直接围着你这个题里最真实的背景、目标和限制来讲。",
    ]

    blocks, final_line = build_blocks(question)
    for heading, paragraphs, bullets in blocks:
        append_block(lines, heading, paragraphs, bullets)

    lines.extend(["", "## 最后一句", "", final_line, ""])
    return "\n".join(lines)


def parse_questions() -> tuple[list[Question], dict[str, int], int]:
    text = SOURCE_PATH.read_text(encoding="utf-8")
    raw_items = 0
    seen: dict[str, Question] = {}
    category_counter: Counter[str] = Counter()
    current_section = "未分类"
    ordered_keys: list[str] = []

    for line in text.splitlines():
        section_match = SECTION_RE.match(line)
        if section_match:
            current_section = section_match.group(1).strip()
            continue

        item_match = ITEM_RE.match(line)
        if not item_match:
            continue

        raw_items += 1
        raw_title = item_match.group(2).strip()
        title = normalize_title(raw_title)
        url = normalize_url(item_match.group(3))
        if url in seen:
            if current_section not in seen[url].sections:
                seen[url].sections.append(current_section)
            continue

        track = detect_track(title)
        scene = detect_scene(title)
        category = track or scene
        frame = detect_frame(title)
        stage = detect_stage(title)
        q = Question(
            index=len(seen) + 1,
            title=title,
            raw_title=raw_title,
            url=url,
            bvid=extract_bvid(url, len(seen) + 1),
            primary_category=category,
            track=track,
            scene=scene,
            frame=frame,
            stage=stage,
            sections=[current_section],
        )
        q.filename = f"{q.index:04d}-{q.bvid}-{safe_slug(q.title)}-final.md"
        seen[url] = q
        ordered_keys.append(url)
        category_counter[category] += 1

    questions = [seen[key] for key in ordered_keys]
    return questions, dict(category_counter), raw_items


def ensure_dirs() -> None:
    for path in [DRAFT_DIR, PUBLISHED_DIR]:
        path.mkdir(parents=True, exist_ok=True)


def write_text(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content.rstrip() + "\n", encoding="utf-8")


def build_brief(total: int) -> str:
    return dedent(
        f"""\
        # 写作Brief

        ## 基本信息
        - 主题：职业规划问题拆解系列
        - 目标读者：计算机相关专业学生、转码人群、校招与在职转向人群
        - 预计字数：单篇 700-1200 字，系列总量 {total} 篇
        - 截止时间：{SERIES_DATE}

        ## 核心需求
        - 文章目的：把职业规划问题库里的问题拆成可执行文章，方便按问题检索和复用
        - 必须包含的内容：每个问题单独成文、保留原始问题链接、输出可检索目录
        - 必须排除的内容：不写死 HC、薪资、批次时间，不做无法验证的市场判断

        ## 特殊要求
        - 是否需要真实测试：否
        - 是否需要配图：否
        - 其他要求：对重复问题按 canonical B 站链接去重，避免同一问题重复成文
        """
    )


def build_knowledge_base(total: int, raw_items: int, category_counter: dict[str, int]) -> str:
    lines = [
        f"# {SERIES_NAME}",
        "",
        "## 元信息",
        f"- 信息收集时间：{SERIES_DATE}",
        f"- 原始问题条目数：{raw_items}",
        f"- 去重后唯一问题数：{total}",
        "- 去重规则：按 B 站 canonical 视频链接（去 query 参数）去重",
        f"- 源文件：`{SOURCE_PATH}`",
        "- 当前处理策略：文章只输出稳定职业规划判断，不写死具体 HC、薪资、批次和单家公司时效信息",
        "",
        "## 当前外部核验入口（2026-05-08 复核）",
        "- 腾讯校园招聘：https://join.qq.com/",
        "- 华为校园招聘：https://career.huawei.com/reccampportal/portal5/index.html?v=x1x120241120",
        "- 字节跳动校园招聘：https://jobs.bytedance.com/campus/m/page-AgCQiO",
        "- 小米校园招聘：https://hr.xiaomi.com/campus/recruitment",
        "",
        "## 关键结论",
        "- 这份职业规划库是一个多标签问题池，同一问题会在不同标签下重复出现。",
        "- 直接按条目逐篇成文会出现大量重复，因此本轮按唯一视频链接去重。",
        "- 对职业规划类文章，优先输出稳定判断框架：岗位主线、时间成本、证据链、进入点和风险，而不是追逐短期热点结论。",
        "",
        "## 类别分布",
    ]
    for category in CATEGORY_ORDER:
        if category in category_counter:
            lines.append(f"- {category}：{category_counter[category]} 篇")
    lines.extend(
        [
            "",
            "## 复用建议",
            "- 如果后续要做 PDF、公众号合集或主题周更，优先按目录文件里的类别分组继续二次整理。",
            "- 如果后续需要增强时效性，建议按具体公司或岗位方向再补官方招聘页和岗位 JD 核验。",
            "",
        ]
    )
    return "\n".join(lines)


def build_readme(total: int, raw_items: int, category_counter: dict[str, int]) -> str:
    lines = [
        f"# {SERIES_NAME}",
        "",
        f"> 生成时间：{SERIES_DATE}",
        f"> 原始问题条目：{raw_items}",
        f"> 去重后文章数量：{total}",
        "> 去重规则：按 canonical B 站链接去重，避免同一问题在多标签下重复成文。",
        "",
        "## 使用说明",
        "",
        "- 先看 `00-目录-final.md`，再按类别目录进入。",
        "- 每篇文章都保留了原始问题链接，便于回看问题来源。",
        "- 这组文章以稳定职业规划框架为主，不写死具体 HC、薪资和时间窗口。",
        "",
        "## 类别目录",
        "",
    ]
    for category in CATEGORY_ORDER:
        if category in category_counter:
            lines.append(
                f"- [{CATEGORY_INDEX_FILES[category]}]({CATEGORY_INDEX_FILES[category]})：{category_counter[category]} 篇"
            )
    return "\n".join(lines)


def build_main_index(total: int, raw_items: int, category_counter: dict[str, int]) -> str:
    lines = [
        f"# {SERIES_NAME}",
        "",
        "## 说明",
        "",
        f"- 源文件：`{SOURCE_PATH}`",
        f"- 原始问题条目数：{raw_items}",
        f"- 去重后成文数：{total}",
        "- 去重逻辑：同一 B 站问题在多个标签下重复出现时，只保留一篇正文，避免重复成文。",
        "- 系列定位：把零散职业规划提问，拆成可检索、可复用、可继续扩展的文章库。",
        "",
        "## 推荐阅读顺序",
        "",
        "1. 先按大类找最接近自己的主线",
        "2. 再在对应目录里按问题标题检索最贴近当前状态的那几篇",
        "3. 如果仍然纠结，再回到“升学 / 转码 / 求职 / 在职发展”这些横向目录复盘",
        "",
        "## 类别统计",
        "",
    ]
    for category in CATEGORY_ORDER:
        if category in category_counter:
            lines.append(f"- {category}：{category_counter[category]} 篇")
    lines.extend(["", "## 类别目录", ""])
    for category in CATEGORY_ORDER:
        if category in category_counter:
            file_name = CATEGORY_INDEX_FILES[category]
            lines.append(f"- [{file_name}]({file_name})")
    return "\n".join(lines)


def build_category_index(category: str, questions: list[Question]) -> str:
    lines = [
        f"# {category}目录",
        "",
        f"- 共 {len(questions)} 篇",
        "- 推荐用法：先看和你背景最接近的 3 到 5 篇，再回头收束自己的主线。",
        "",
    ]
    for question in questions:
        lines.append(f"- [{question.title}]({question.filename})")
    return "\n".join(lines)


def build_manifest(questions: list[Question]) -> str:
    payload = []
    for question in questions:
        item = asdict(question)
        item["draft_path"] = str(DRAFT_DIR / question.filename)
        item["published_path"] = str(PUBLISHED_DIR / question.filename)
        payload.append(item)
    return json.dumps(payload, ensure_ascii=False, indent=2)


def write_indexes(questions: list[Question], raw_items: int, category_counter: dict[str, int]) -> None:
    total = len(questions)
    readme = build_readme(total, raw_items, category_counter)
    main_index = build_main_index(total, raw_items, category_counter)
    manifest = build_manifest(questions)

    for base_dir in [DRAFT_DIR, PUBLISHED_DIR]:
        write_text(base_dir / "README.md", readme)
        write_text(base_dir / "00-目录-final.md", main_index)
        write_text(base_dir / "manifest.json", manifest)

        grouped: defaultdict[str, list[Question]] = defaultdict(list)
        for question in questions:
            grouped[question.primary_category].append(question)

        for category in CATEGORY_ORDER:
            if category not in grouped:
                continue
            content = build_category_index(category, grouped[category])
            write_text(base_dir / CATEGORY_INDEX_FILES[category], content)


def generate() -> None:
    ensure_dirs()
    questions, category_counter, raw_items = parse_questions()

    write_text(BRIEF_PATH, build_brief(len(questions)))
    write_text(KB_PATH, build_knowledge_base(len(questions), raw_items, category_counter))

    for question in questions:
        article = build_article(question)
        write_text(DRAFT_DIR / question.filename, article)
        write_text(PUBLISHED_DIR / question.filename, article)

    write_indexes(questions, raw_items, category_counter)

    print(f"raw_items={raw_items}")
    print(f"unique_articles={len(questions)}")
    for category in CATEGORY_ORDER:
        if category in category_counter:
            print(f"{category}={category_counter[category]}")


if __name__ == "__main__":
    generate()
