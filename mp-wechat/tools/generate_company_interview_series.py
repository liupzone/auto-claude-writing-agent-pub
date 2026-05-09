#!/usr/bin/env python3
from __future__ import annotations

import hashlib
import math
import re
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont


ROOT = Path(__file__).resolve().parents[2]
SOURCE_DIR = ROOT / "Campus_recruitment_interview_questions"

SERIES_NAME = "2025校招面试题按来源拆分系列"
BRIEF_PATH = ROOT / "mp-wechat/_briefs/2026-04-25-2025校招面试题按来源拆分-brief.md"
KB_PATH = ROOT / "mp-wechat/_knowledge_base/2026-04-25-2025校招面试题按来源拆分-来源清单.md"
PUBLISHED_DIR = ROOT / f"mp-wechat/_published/2026-04-25-{SERIES_NAME}"
IMAGE_DIR = ROOT / f"mp-wechat/images/{SERIES_NAME}"

VIDEO_SUFFIX = "面试题视频讲解"
GENERIC_FOLDERS = {
    ".git",
    "logos",
    "面经",
    "技术分享视频讲解",
    "简历修改意见视频指导",
    "LeetCode经典题目视频讲解",
    "c++相关面试题视频讲解",
    "golang相关面试题视频讲解",
}

DISPLAY_NAME_MAP = {
    "bilibili": "B站",
    "Todesk": "ToDesk",
    "shopee": "Shopee",
}

PRIORITY_ORDER = [
    "腾讯",
    "阿里",
    "百度",
    "京东",
    "美团",
    "字节",
    "华为",
    "网易",
    "小红书",
    "微软",
    "大疆",
    "快手",
    "拼多多",
    "米哈游",
    "英伟达",
    "理想",
    "小米",
    "B站",
    "虾皮",
    "Shopee",
    "蚂蚁",
    "滴滴",
    "高德",
    "小鹏",
]

CATEGORY_RULES = [
    ("C++/底层", ["c++", "lambda", "bind", "mutable", "override", "final", "构造函数", "析构函数", "this指针", "vector", "string", "move", "forward", "虚拟继承", "多态", "内存对齐", "栈上", "堆上", "继承", "operator new"]),
    ("Go/服务端", ["golang", "goroutine", "channel", "gpm", "gmp", "defer", "sync.map", "go程序启动", "协程", "work stealing", "读写锁"]),
    ("Java/Spring", ["java", "spring", "springboot", "ioc", "bean", "jvm", "hashmap", "concurrentmap", "aop", "注解", "arraylist", "hash table"]),
    ("数据库/缓存", ["mysql", "redis", "索引", "事务", "mvcc", "幻读", "聚簇索引", "联合索引", "aof", "rdb", "缓存", "zset", "跳表", "慢查询"]),
    ("网络/传输", ["tcp", "udp", "http", "https", "cdn", "webrtc", "dhcp", "报文", "拥塞窗口", "接收窗口", "close_wait", "time_wait", "数字证书", "直播协议", "连接断开"]),
    ("OS/并发", ["进程", "线程", "虚拟内存", "写时复制", "fork", "条件变量", "cpu占用", "malloc", "free", "系统调用", "epoll", "reactor", "写锁", "死锁", "乐观锁", "悲观锁"]),
    ("系统设计/场景", ["分布式", "一致性", "消息队列", "海量数据", "削峰", "取消订单", "url映射", "文件服务器", "慢接口", "幂等", "会议系统", "设计", "微服务", "注册与发现", "日志"]),
    ("算法/数据结构", ["手撕", "链表", "二叉树", "队列", "栈", "lru", "dfs", "bfs", "排序", "dp", "数组", "交集", "最近公共祖先", "右视图", "环形队列"]),
    ("前端/浏览器", ["css", "js", "vue", "dom", "虚拟 dom", "bfc", "flex", "typescript", "commonjs", "esmodule", "闭包", "盒模型", "冒泡", "requestanimationframe"]),
    ("AI/工程化", ["大模型", "tokenizer", "模型", "训练流程", "mindspore", "昇腾"]),
]

CATEGORY_TAGS = {
    "C++/底层": "C++",
    "Go/服务端": "Go",
    "Java/Spring": "Java",
    "数据库/缓存": "MySQL/Redis",
    "网络/传输": "网络",
    "OS/并发": "OS/并发",
    "系统设计/场景": "系统设计",
    "算法/数据结构": "算法",
    "前端/浏览器": "前端",
    "AI/工程化": "AI",
    "综合": "综合",
}

THEME_OVERRIDES = {
    "腾讯": ("#139A74", "#22D3A7", "#06261F"),
    "阿里": ("#FF6A00", "#FDBA74", "#2A1205"),
    "百度": ("#2563EB", "#EF4444", "#081B3C"),
    "字节": ("#0B5CFF", "#38BDF8", "#07142B"),
    "美团": ("#FACC15", "#FB923C", "#302404"),
    "华为": ("#D9485F", "#F87171", "#290A11"),
    "网易": ("#DC2626", "#FB7185", "#24070A"),
    "京东": ("#E11D48", "#FB7185", "#290A12"),
    "B站": ("#00A1D6", "#67E8F9", "#062230"),
    "微软": ("#2563EB", "#22C55E", "#0B1735"),
    "英伟达": ("#65A30D", "#A3E635", "#142005"),
}
FALLBACK_THEMES = [
    ("#2563EB", "#06B6D4", "#091A32"),
    ("#EA580C", "#FACC15", "#2B1206"),
    ("#7C3AED", "#22D3EE", "#190A31"),
    ("#BE123C", "#FB7185", "#280913"),
    ("#0F766E", "#5EEAD4", "#082120"),
    ("#334155", "#94A3B8", "#0F172A"),
]

FONT_REGULAR = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
FONT_BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
FONT_MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
WIDTH = 1200
HEIGHT = 675


@dataclass
class Question:
    title: str
    url: str | None = None
    body: str | None = None
    category: str = "综合"


@dataclass
class SourceArticle:
    folder_name: str
    display_name: str
    source_type: str
    readme_path: Path
    questions: list[Question] = field(default_factory=list)
    category_counter: Counter = field(default_factory=Counter)
    cover_dir: Path | None = None
    article_path: Path | None = None


def clean_line(value: str) -> str:
    value = value.strip()
    value = value.replace("（", "(").replace("）", ")")
    value = re.sub(r"\s+", " ", value)
    return value


def safe_name(value: str) -> str:
    value = value.replace("/", "-").replace(" ", "")
    value = re.sub(r"[^\w\u4e00-\u9fff-]+", "-", value)
    value = re.sub(r"-+", "-", value).strip("-")
    return value


def classify_question(title: str, body: str | None) -> str:
    text = f"{title} {body or ''}".lower()
    for category, keywords in CATEGORY_RULES:
        if any(keyword.lower() in text for keyword in keywords):
            return category
    return "综合"


def contains_any(text: str, keywords: list[str]) -> bool:
    return any(keyword in text for keyword in keywords)


def explanation_defaults(category: str) -> tuple[str, str, str]:
    if category == "C++/底层":
        return (
            "语言细节背后的对象模型、生命周期和资源管理机制。",
            "先讲概念和语义，再落到编译器/对象内存布局，最后补适用场景和踩坑点。",
            "为什么这么设计、和其他关键字或容器相比有什么取舍、线程安全边界在哪里。",
        )
    if category == "Go/服务端":
        return (
            "Go 运行时、调度模型和并发原语的真实行为。",
            "先给结论，再解释 GMP/Channel/锁的底层机制，最后补典型服务端使用场景。",
            "阻塞时调度会发生什么、什么时候会逃逸到系统调用、性能瓶颈在哪里。",
        )
    if category == "Java/Spring":
        return (
            "Java 容器、集合或框架机制，而不是只背一层定义。",
            "先解释概念，再说关键实现细节，最后结合工程里的使用和常见误区。",
            "线程安全怎么保证、生命周期发生在哪、和相似组件相比为什么选它。",
        )
    if category == "数据库/缓存":
        return (
            "数据库、索引、事务和缓存机制放进真实链路后的行为。",
            "先把核心概念讲清，再补实现原理，最后用查询优化或缓存一致性场景收口。",
            "边界条件、失效场景、故障恢复和高并发下的补偿策略。",
        )
    if category == "网络/传输":
        return (
            "网络协议里的状态变化、可靠性机制和业务场景取舍。",
            "先顺着协议流程讲一遍，再解释为什么这么做，最后补适用场景和常见异常。",
            "为什么不是别的次数、丢包/超时后会怎样、线上如何排查。",
        )
    if category == "OS/并发":
        return (
            "操作系统抽象和并发原语在运行时到底怎么工作。",
            "先说资源和状态，再讲调度或内存行为，最后补典型排障和工程实践。",
            "上下文切换成本、锁竞争、内存可见性和线上故障定位怎么做。",
        )
    if category == "系统设计/场景":
        return (
            "面试官在看你能不能把基础知识拉通成一条业务链路。",
            "先定义问题和目标，再拆方案、关键组件、异常兜底和一致性策略。",
            "容量怎么估、故障怎么退化、消息丢失或重复怎么处理。",
        )
    if category == "算法/数据结构":
        return (
            "数据结构选择、复杂度和边界处理能力。",
            "先说思路，再讲关键数据结构或状态定义，最后补时间复杂度和容易写错的边界。",
            "能不能换一种写法、空间能否继续优化、极端输入下会不会出错。",
        )
    if category == "前端/浏览器":
        return (
            "浏览器机制、前端运行时和页面渲染链路，而不是背一个术语。",
            "先定义概念，再说它在浏览器里的位置，最后补性能影响和常见场景。",
            "和相邻机制有什么区别、什么时候会触发重排重绘、线上怎么排查。",
        )
    if category == "AI/工程化":
        return (
            "模型能力如何真正落到训练、推理和工程部署上。",
            "先讲目标和核心概念，再拆训练或推理链路，最后补成本、延迟和工程约束。",
            "为什么选这个方案、如何优化吞吐和显存、线上落地难点是什么。",
        )
    return (
        "这题通常在看你能不能把一个基础概念讲完整，而不是只给关键词。",
        "先给结论，再拆原理，最后补场景、边界和一个实际例子。",
        "如果场景变化了怎么处理、这个方案的代价是什么、还有哪些替代思路。",
    )


def specific_explanation(title: str, body: str | None, category: str) -> tuple[str, str, str]:
    text = f"{title} {body or ''}".lower()
    compact_text = text.replace(" ", "")

    if "栈上" in text and "对象" in text:
        return (
            "对象创建位置控制，本质是限制外部通过 `new` 在堆上构造对象。",
            "先说常见做法是把 `operator new` 设为 `private/delete`，再解释为什么这能卡住堆分配，最后补只能堆上创建的反向写法。",
            "析构函数放在什么访问级别、工厂函数是否能绕过、和单例/RAII 场景怎么结合。",
        )
    if "lambda" in text and "bind" in text:
        return (
            "可调用对象封装方式的差异，重点是可读性、捕获语义和优化空间。",
            "先说明 lambda 更贴近现场上下文，`bind` 更像参数预绑定；再补占位符、转发和闭包对象的生成方式。",
            "引用捕获的生命周期风险、和 `std::function` 组合后的额外开销。",
        )
    if "mutable" in text:
        return (
            "`mutable` 允许在 `const` 语境下修改某些成员，常见于缓存、锁和惰性计算。",
            "回答时先区分它修饰成员变量和 lambda 捕获的两种用法，再说明为什么它不会改变对象的逻辑常量性。",
            "什么时候会把代码写得更难维护、和 `const_cast` 的边界差别是什么。",
        )
    if "vector" in text and ("扩容" in text or "底层" in text):
        return (
            "`vector` 的核心是连续内存和按倍数扩容带来的摊还复杂度。",
            "先讲三指针/容量概念，再讲扩容时的拷贝或移动成本，最后补迭代器失效和 `reserve` 的使用场景。",
            "扩容倍率为什么不是固定值、移动构造失败会怎样、什么时候不该用 `vector`。",
        )
    if "string" in text and "手撕" in text:
        return (
            "这题在看你是否理解自管理资源类的最小实现，而不只是会用标准库。",
            "回答时把成员变量、深拷贝、析构、拷贝控制和异常安全串起来，最好顺手提到 Rule of Three/Five。",
            "自赋值、移动语义、小字符串优化和异常安全怎么处理。",
        )
    if ("进程" in text and "线程" in text) or ("线程" in text and "进程" in text):
        return (
            "资源隔离和调度粒度的对比，关键是地址空间、切换成本和通信方式。",
            "先用“进程是资源分配单位，线程是 CPU 调度单位”打底，再从共享资源、崩溃影响、通信成本和使用场景展开。",
            "协程和线程是什么关系、多进程为什么更稳、什么时候线程反而不合适。",
        )
    if "虚拟内存" in text:
        return (
            "虚拟地址到物理地址映射的意义，重点是隔离、按需加载和内存管理弹性。",
            "先讲页表和地址映射，再补缺页中断、页置换和进程隔离带来的好处。",
            "大页、TLB、内存抖动和频繁缺页时怎么排查。",
        )
    if "写时复制" in text or "fork" in text:
        return (
            "写时复制的核心是“先共享，写入时再复制”，用来降低复制成本。",
            "先讲 `fork` 后父子进程共享页表，再解释发生写操作时页错误和真正复制的过程。",
            "哪些场景下收益不大、频繁写入会不会反而更慢、和快照机制有什么关系。",
        )
    if "epoll" in text or "reactor" in text:
        return (
            "IO 多路复用和事件驱动模型，核心是减少线程阻塞和无效轮询。",
            "先讲 `select/poll/epoll` 的差异，再解释事件注册、就绪通知和 Reactor 的分发链路。",
            "LT/ET 模式怎么选、线程池怎么接入、惊群和连接关闭怎么处理。",
        )
    if "cpu占用" in text or "排查" in text:
        return (
            "线上排障思路，而不是某一个命令本身。",
            "先讲定位对象是进程、线程还是某段代码，再把 `top`、`pidstat`、`perf`、火焰图或日志链路串起来。",
            "CPU 高是死循环、锁竞争还是 GC 抖动，怎么快速区分。",
        )
    if "慢查询" in text:
        return (
            "SQL 诊断能力，重点是执行计划和索引命中情况。",
            "回答时先说 `EXPLAIN` 看扫描行数和索引使用，再讲索引设计、SQL 改写、分页优化和冷热拆分。",
            "覆盖索引怎么用、深分页为什么慢、加索引会不会反而拖慢写入。",
        )
    if "tcp" in compact_text and "udp" in compact_text:
        return (
            "协议能力对比，核心是可靠性、顺序性、连接管理和适用业务场景。",
            "先从连接方式和传输保障讲起，再补流量控制、拥塞控制、头部开销和典型场景。",
            "直播、游戏、DNS 为什么偏 UDP，TCP 粘包和重传机制怎么解释。",
        )
    if "三次握手" in text or "四次挥手" in text:
        return (
            "TCP 建连和断连过程中的状态转换以及可靠性保障。",
            "先按 SYN/ACK/FIN 顺序把流程讲清，再解释为什么建连是三次、断连通常是四次，最后补状态机里的 TIME_WAIT/CLOSE_WAIT。",
            "为什么不能两次握手、TIME_WAIT 太多怎么处理、半关闭状态什么时候出现。",
        )
    if "tcp" in text and ("可靠" in text or "滑动窗口" in text or "拥塞" in text):
        return (
            "TCP 可靠传输靠的是序号、确认、重传、滑动窗口和拥塞控制这套组合拳。",
            "回答时按“保证不丢、保证有序、保证不过载”三个层次展开，最后补超时、重复 ACK 和拥塞窗口变化。",
            "快重传和超时重传差别、rwnd 和 cwnd 谁生效、长肥网络里为什么容易跑不满。",
        )
    if "close_wait" in text or "time_wait" in text or "连接断开" in text:
        return (
            "连接关闭状态机，重点是主动关闭和被动关闭两边分别在做什么。",
            "先交代谁先发 FIN，再说应用层何时 `close`，最后补状态滞留对服务端资源的影响。",
            "CLOSE_WAIT 为什么常常说明程序没关 fd、TIME_WAIT 为什么不能直接删掉。",
        )
    if "cdn" in text:
        return (
            "内容分发网络的本质是把静态或流媒体内容尽量提前搬到边缘节点。",
            "先讲调度、边缘缓存和回源，再补命中率、热点资源、静态内容刷新和带宽成本。",
            "缓存失效怎么做、动态内容能不能走 CDN、弱网和跨地域场景怎么优化。",
        )
    if "https" in text or "tls" in text or "证书" in text:
        return (
            "传输加密、身份验证和会话建立过程。",
            "先对比 HTTP 和 HTTPS，再讲 TLS 握手、证书校验、对称/非对称加密分工，最后补性能优化。",
            "中间人攻击如何拦、证书过期会怎样、TLS 1.3 为什么更快。",
        )
    if "redis" in text and "单线程" in text:
        return (
            "Redis 的快不只是线程少，而是内存访问、事件循环和数据结构选择一起决定的。",
            "先讲单线程主要指命令执行线程，再补 IO 多路复用、内存操作快和避免锁开销。",
            "为什么后续版本开始引入多线程 IO、耗时命令为什么仍然会卡主线程。",
        )
    if "redis" in text and "mysql" in text and "一致性" in text:
        return (
            "缓存和数据库双写一致性，工程上通常追求最终一致而不是绝对强一致。",
            "先说旁路缓存模式，再讲延迟双删、binlog/Canal 订阅、消息队列重试和幂等兜底。",
            "删缓存失败怎么办、消息重复消费怎么处理、热点 key 会不会被击穿。",
        )
    if "rdb" in text or "aof" in text or "持久化" in text:
        return (
            "Redis 持久化策略的权衡，核心是恢复速度、数据完整性和运行时开销。",
            "先分清 RDB 快照和 AOF 日志，再讲混合持久化、rewrite 和不同业务的选择标准。",
            "宕机后最多丢多少数据、AOF 膨胀怎么处理、重启恢复为什么有快慢差别。",
        )
    if "缓存雪崩" in text or "穿透" in text or "击穿" in text:
        return (
            "缓存故障的三种典型模式，以及它们为什么会把流量打到数据库。",
            "回答时把穿透、击穿、雪崩分开定义，再给出空值缓存、布隆过滤器、互斥重建、随机过期和限流降级。",
            "热点 key 的预热怎么做、布隆过滤器误判怎么办、互斥锁会不会把系统锁死。",
        )
    if "跳表" in text:
        return (
            "跳表是有序链表加多层索引，优势在于实现简单且适合范围查询。",
            "先解释随机层高和查找路径，再补为什么 Redis `zset` 会用跳表而不是只用平衡树。",
            "插入删除复杂度、层高怎么控制、和红黑树相比有什么取舍。",
        )
    if "事务隔离级别" in text or "幻读" in text or "mvcc" in text:
        return (
            "事务隔离本质是在一致性和并发性能之间做权衡。",
            "先讲四个隔离级别，再补 MVCC、快照读、当前读和间隙锁怎么分别解决问题。",
            "MySQL 默认级别为什么是可重复读、幻读在 InnoDB 里到底怎么被挡住。",
        )
    if "聚簇索引" in text or "联合索引" in text or "索引失效" in text or "b+树" in compact_text:
        return (
            "索引题的关键不是背定义，而是知道查询为什么快、什么时候会失效。",
            "先讲 InnoDB B+ 树和回表，再补最左前缀、范围查询、隐式转换、函数操作这些失效场景。",
            "为什么 B+ 树适合磁盘、覆盖索引怎么减少 IO、联合索引字段顺序怎么定。",
        )
    if "hashmap" in text or "concurrentmap" in text or "concurrenthashmap" in text or "hashtable" in text:
        return (
            "集合底层结构和线程安全策略对比，重点是碰撞处理和并发访问。",
            "先讲 `HashMap` 的数组+链表/红黑树，再讲 `ConcurrentHashMap` 的 CAS + 桶级同步思路，最后补 `Hashtable` 的历史局限。",
            "扩容时为什么容易出问题、为什么不允许 `null`、高并发下性能差异从哪来。",
        )
    if "springboot" in text or ("spring" in text and "区别" in text):
        return (
            "Spring 和 Spring Boot 的差异，核心是基础框架 vs 自动配置与工程化脚手架。",
            "先讲 IOC/AOP 等公共能力，再补自动装配、starter、内嵌容器和配置简化。",
            "自动装配是怎么触发的、为什么说 Boot 不是替代 Spring，而是基于 Spring 的工程增强。",
        )
    if "ioc" in text or "bean" in text:
        return (
            "Spring 容器如何接管对象创建和依赖注入。",
            "先定义 IOC/DI，再按扫描、实例化、依赖注入、初始化回调、放入容器这个顺序解释 Bean 生命周期。",
            "循环依赖什么时候能解决、`@PostConstruct` 和 BeanPostProcessor 在哪一步执行。",
        )
    if "ddd" in text:
        return (
            "DDD 不是术语堆砌，关键是用聚合边界去控制复杂业务。",
            "先讲实体、值对象、聚合和聚合根，再用订单、库存、用户这类例子说明一致性边界。",
            "为什么不是所有项目都适合重 DDD、聚合拆太大或太小分别有什么问题。",
        )
    if "setnx" in text or "分布式锁" in text:
        return (
            "分布式锁的重点是互斥、过期释放和误删保护。",
            "先讲 `SET key value NX PX ttl` 的原子写法，再补唯一值、Lua 解锁和续期机制。",
            "主从切换会不会丢锁、Redlock 要不要讲、锁超时和业务执行时间不匹配怎么办。",
        )
    if "消息队列" in text or "削峰" in text or "幂等" in text or "取消订单" in text:
        return (
            "这类题本质在看异步链路的解耦、削峰和一致性控制。",
            "先定义为什么要异步，再拆生产者、Broker、消费者、幂等、重试和补偿流程。",
            "消息丢失、重复消费、顺序性和死信队列分别怎么处理。",
        )
    if "url映射" in text or "短 url" in text:
        return (
            "短链或 URL 映射题的核心是编码方案、唯一性和跳转性能。",
            "先讲生成短码的方法，再补冲突处理、过期策略、缓存和统计链路。",
            "高并发写入如何去重、黑名单或恶意跳转如何控制。",
        )
    if "goroutine" in text or "gpm" in text or "gmp" in text or "channel" in text or "defer" in text:
        return (
            "Go 题常常不是问语法，而是问 runtime 调度和并发语义。",
            "先讲 G、M、P 或 Channel 的基本职责，再补阻塞、抢占、唤醒和内存同步的关键点。",
            "什么时候会和系统线程解绑、无缓冲和有缓冲 Channel 行为差异、`defer` 的执行顺序和成本。",
        )
    if "队列" in text or "链表" in text or "二叉树" in text or "lru" in text or "右视图" in text or "最近公共祖先" in text:
        return (
            "手撕题真正拉开差距的往往是数据结构选择和边界处理。",
            "先把核心结构说清，再写关键操作，最后主动补复杂度和特殊输入场景。",
            "空指针、单节点、重复值、环或深度过大这些边界怎么防。",
        )
    if "bfc" in text or "闭包" in text or "dom" in text or "flex" in text or "typescript" in text or "commonjs" in text:
        return (
            "前端题的重点是浏览器行为和工程语义，不是名词翻译。",
            "先下定义，再讲浏览器或编译时到底做了什么，最后补性能影响和常见业务用法。",
            "和相似概念的差异、会不会引发重排重绘、线上调试时怎么验证。",
        )
    if "tokenizer" in text or "大模型" in text or "训练流程" in text:
        return (
            "这类题在看你是否理解模型链路，而不只是知道几个热门名词。",
            "先讲输入如何编码、训练或推理主流程，再补吞吐、显存和部署层面的权衡。",
            "为什么选这个 tokenizer、推理延迟怎么压、工程上如何做缓存和批处理。",
        )
    return explanation_defaults(category)


def normalize_body_line(line: str) -> str:
    line = line.replace("\\", "")
    line = re.sub(r"[*`#]", "", line)
    line = re.sub(r"^\d+\.\s*", "", line)
    line = re.sub(r"^[-+]\s*", "", line)
    line = re.sub(r"^(答法思路|思路|答案|一句话总结|总结一句话|一句话|总结)\s*[:：]\s*", "", line)
    return clean_line(line)


def direct_answer_from_body(body: str | None) -> str | None:
    if not body:
        return None

    clauses: list[str] = []
    table_header_words = {"特性", "问题", "隔离级别", "协议", "方向", "考点", "描述", "解决方案"}

    for raw in body.splitlines():
        line = raw.strip()
        if not line or line.startswith(("```", ">")):
            continue
        if re.match(r"^\|\s*[-: ]+\|", line):
            continue

        if "|" in line and line.count("|") >= 2:
            cells = [normalize_body_line(cell) for cell in line.split("|") if normalize_body_line(cell)]
            if not cells:
                continue
            if len(cells) >= 2 and cells[0] in table_header_words:
                continue
            if len(cells) == 2:
                line = f"{cells[0]}：{cells[1]}"
            else:
                line = f"{cells[0]}：{'；'.join(cells[1:])}"
        else:
            line = normalize_body_line(line)

        if not line:
            continue
        clauses.append(line.rstrip("：:"))
        if len("；".join(clauses)) >= 260:
            break

    if not clauses:
        return None

    text = "；".join(clauses)
    text = re.sub(r"；{2,}", "；", text).strip("；")
    text = text.replace("。；", "；")
    text = text.replace("：；", "：")
    if not text.endswith(("。", "！", "？")):
        text += "。"
    return text


def answer_segments(answer: str) -> list[str]:
    text = answer.rstrip("。")
    text = text.replace("回答时按", "")
    text = text.replace("回答时先", "先")
    text = text.replace("回答时把", "先把")
    text = text.replace("回答时", "")
    text = re.sub(
        r"(先说|先讲|先定义|先说明|先解释|先交代|先从|先用|先把|按“|按\"|按)",
        "|",
        text,
    )
    text = re.sub(
        r"(再讲|再解释|再补|最后补充|最后补|最后用|最后结合|最后按|最后主动补|最后)",
        "|",
        text,
    )
    raw_segments = re.split(r"[|；]", text)
    segments = [clean_line(part.strip("，。、“”\"")) for part in raw_segments if clean_line(part.strip("，。、“”\""))]
    return segments


def direct_answer_specific(question: Question) -> str | None:
    title = question.title.lower()
    compact = title.replace(" ", "")

    if "栈上" in compact and "对象" in compact:
        return "常见做法是把类的 `operator new` 声明为 `private` 或直接 `delete`，这样外部就不能在堆上 `new` 这个类，对象自然只能在栈上创建。如果还想进一步限制释放方式，也可以结合析构函数的访问权限一起控制。"
    if "线程与协程的区别" in compact:
        return "线程由操作系统内核直接调度，切换开销更高；协程通常由用户态运行时调度，更轻量，也更适合高并发场景。简单说，线程更重、协程更轻，但协程最终还是要依赖线程来执行。"
    if "并发与并行的区别" in compact:
        return "并发强调的是同一时间段内处理多件事，不一定真的同时执行；并行强调的是多个任务在同一时刻真正同时运行，一般依赖多核 CPU。可以把并发理解成“切换着做”，把并行理解成“同时做”。"
    if "孤儿进程" in compact and "僵尸进程" in compact:
        return "孤儿进程是父进程退出后还在运行、被 `init` 或 systemd 接管的进程；僵尸进程则是子进程已经退出，但父进程还没调用 `wait` 回收它的退出信息。孤儿进程还能继续运行，僵尸进程本身已经不运行，只占一个进程表项。"
    if "切片的底层原理" in compact:
        return "切片本质上是一个轻量描述符，内部通常包含指向底层数组的指针、长度和容量。多个切片可以共享同一段底层数组，所以修改元素时可能互相影响；一旦扩容，运行时会重新分配更大的数组并把数据拷过去。"
    if "map的底层实现" in compact or "map底层实现" in compact:
        return "Map 底层一般是哈希表，通过 key 的哈希值把数据分布到不同桶里；发生哈希冲突时，同一个桶里还要继续查找。为了兼顾性能和扩容，运行时通常还会做渐进式扩容和桶内重排。"
    if "数据统计页面加载速度变快" in compact:
        return "提升这类页面的加载速度，通常会从三方面入手：先减少一次性返回的数据量，比如分页、懒加载、按需请求；再优化查询和缓存，避免每次都做慢 SQL；最后优化前端渲染，减少大表格和大图表的首屏压力。"
    if "auto关键字" in compact:
        return "`auto` 的作用是让编译器根据初始化表达式自动推导变量类型，这样能减少冗长的类型书写，也能避免某些模板类型写错。需要注意的是，`auto` 会忽略顶层 `const` 和引用语义，必要时要显式写成 `auto&`、`const auto&` 或 `auto&&`。"
    if "reactor和proactor的区别" in compact or "reactor和proctor的区别" in compact:
        return "Reactor 是“事件就绪后我来处理”，内核告诉你哪个 IO 可以读写了，实际读写仍然由应用自己完成；Proactor 是“异步操作完成后我再处理结果”，内核或底层系统先把 IO 做完，再通知应用处理完成事件。"
    if "lambda和bind的区别" in compact:
        return "lambda 更适合直接写在调用现场，可读性更好，也更容易捕获上下文；`bind` 更像是把函数和部分参数预先绑定成一个新的可调用对象。现在大多数 C++ 工程里会更偏向用 lambda，因为语义更直观。"
    if "lambda引用捕获的风险" in compact:
        return "引用捕获最大的风险是被捕获对象已经销毁，但 lambda 还在继续使用这个引用，这样就会产生悬空引用。尤其是在异步回调、线程池和延迟执行场景里，生命周期问题最容易出错。"
    if "手撕string" in compact:
        return "手写 `string` 最少要把构造、析构、拷贝构造和拷贝赋值写完整，核心是深拷贝和资源释放。进一步答的话，还要补自赋值保护、异常安全以及移动语义，这样这个类才算实现得比较完整。"
    if "vector底层原理" in compact or ("vector" in compact and "扩容" in compact):
        return "`vector` 底层是一段连续内存，通常会维护起始地址、当前大小和容量。扩容时会重新申请更大的内存，把原来的元素拷贝或移动过去，所以旧迭代器可能失效；正因为底层连续，它的随机访问效率很高。"
    if "mutable关键字" in compact:
        return "`mutable` 的作用是让成员变量在 `const` 对象或 `const` 成员函数里依然可以被修改。它常见于缓存、访问计数、互斥锁这种逻辑上不改变对象对外语义、但内部状态需要更新的场景。"
    if "map和unordered_map" in compact:
        return "`map` 底层通常是红黑树，元素有序，查找和插入复杂度一般是 O(logn)；`unordered_map` 底层是哈希表，平均查找和插入是 O(1)，但元素无序，也可能遇到哈希冲突。需要有序遍历时选 `map`，更看重性能时通常选 `unordered_map`。"
    if "虚假唤醒" in compact:
        return "虚假唤醒的意思是线程即使没有真正满足条件，也可能从条件变量的 `wait` 返回，所以等待条件变量时一定要用循环反复检查条件，而不能只用一次 `if` 判断。这样即使被误唤醒，也不会直接往下执行错误逻辑。"
    if "虚拟内存" in compact:
        return "虚拟内存是操作系统给每个进程提供的一套独立虚拟地址空间，程序访问的是虚拟地址，真正使用时再通过页表映射到物理内存。这样做既实现了进程隔离，也方便了按需加载和内存管理。"
    if "写时复制" in compact or ("fork" in compact and "细节" in compact):
        return "写时复制的核心是“先共享，写入时再复制”。`fork` 之后父子进程最开始共享同一份物理页，只有某一方真正写入时，才会因为页错误触发内核复制出新的页面。"
    if "cpu占用率较高" in compact or ("cpu" in compact and "排查" in compact):
        return "排查 CPU 占用高，通常先用 `top`、`pidstat` 这类工具定位异常进程和线程，再结合 `perf`、火焰图或日志去找具体热点代码。最终要判断是死循环、锁竞争、频繁 GC 还是系统调用开销过高。"
    if "linux系统是如何收发网络数据包" in compact:
        return "收包时，网卡先通过 DMA 把数据写到内存，再由中断或软中断触发内核协议栈处理，最后把数据放进 socket 缓冲区交给应用读取；发包时则相反，数据从用户态进入 socket，再经过协议栈封装，最后交给网卡发出去。"
    if "malloc是如何分配内存" in compact or "malloc底层实现" in compact:
        return "`malloc` 本身是用户态库函数，底层通常通过运行时分配器管理内存块，再在需要时向操作系统申请更大的堆区或映射区。它不是简单地每次都直接调系统调用，而是会尽量复用已经拿到的内存，降低分配开销。"
    if "close_wait" in compact:
        return "CLOSE_WAIT 表示对端已经发来了 FIN，本端也已经确认了，但应用层还没有真正关闭连接。只有本端应用调用 `close`，内核才会继续发送 FIN，连接状态才会往后推进。"
    if "recv返回值" in compact:
        return "`recv` 返回大于 0 表示成功读到了对应字节数；返回 0 通常说明对端已经正常关闭连接；返回 -1 说明出错，但在非阻塞 IO 场景下像 `EAGAIN`、`EWOULDBLOCK` 这类错误通常是可接受的，只是说明当前暂时没数据。"
    if "epoll线程安全分析" in compact:
        return "epoll 本身的事件注册和就绪通知机制是线程安全的，但是否能在线程间安全使用，关键还要看你怎么管理 fd、事件回调和共享状态。底层多路复用没有问题，真正容易出错的是上层并发访问和资源生命周期。"
    if "多态+内存对齐" in compact or "多态相关" in compact:
        return "多态的核心是通过虚函数表在运行时做动态绑定，而内存对齐则是为了让对象按机器访问习惯排布，提高访问效率。实际对象大小往往不只是成员大小相加，还会受到虚指针和对齐填充的影响。"
    if "std::move与std::forward的区别" in compact:
        return "`std::move` 的作用是把对象显式转换成右值引用，表达“这个对象可以被移动”；`std::forward` 则主要用于完美转发，保留模板参数原本的值类别。简单说，`move` 是主动转成右值，`forward` 是按原样转发。"
    if "菱形继承" in compact:
        return "菱形继承的问题在于两个中间父类都继承自同一个基类时，最底层子类里可能会出现两份基类子对象，导致成员访问二义性。常见解决办法是使用虚继承，让多个分支最终只保留一份共享的基类子对象。"
    if "const和static的使用" in compact:
        return "`const` 主要用来表达只读语义，修饰变量、成员函数或参数时都在强调“不会改”；`static` 则表示静态存储期或类级共享属性。一个偏不可变语义，一个偏生命周期和作用域控制。"
    if "cookie和session的区别" in compact:
        return "Cookie 存在客户端浏览器里，大小受限制，适合存轻量标识；Session 通常存在服务端，用来保存用户登录态和会话数据。简单说，Cookie 更偏客户端标识，Session 更偏服务端状态。"
    if "友元函数" in compact or "友元类" in compact:
        return "友元函数和友元类的作用是让外部函数或其他类可以访问当前类的私有成员。它的好处是某些需要紧密协作的逻辑可以直接访问内部状态，但代价是会打破封装，所以一般只在确实需要时才用。"
    if "系统调用能否引起线程切换" in compact:
        return "系统调用本身有可能引起线程切换，尤其是在阻塞型系统调用里，比如读磁盘、等网络、等锁时，当前线程可能会被挂起，CPU 再去调度其他线程。至于 `malloc`，它本身不是系统调用，它是库函数，只是在需要向操作系统申请新内存时，底层可能会触发 `brk` 或 `mmap` 这类系统调用。"
    if "多个协程读写map会怎样" in compact:
        return "多个协程如果同时读写普通 map，会有数据竞争风险，严重时甚至会直接触发运行时错误。想保证安全，通常要么加锁，要么换成 `sync.Map`，要么通过 channel 把访问收敛到单协程里。"
    if "sync.map" in compact and "区别" in compact:
        return "`sync.Map` 是并发安全的，适合读多写少、key 生命周期不稳定的场景；普通 `map` 本身不保证并发安全，但在加锁后通常更灵活、性能也更可控。大多数业务里如果并发模型明确，还是更常见“map + mutex”的组合。"
    if "切片和数组的区别" in compact:
        return "数组长度是类型的一部分，大小固定，值语义更强；切片则是对底层数组的一层引用封装，长度可变，使用也更灵活。数组更偏底层结构，切片才是 Go 里日常最常用的动态序列。"
    if "channel的底层结构" in compact or "channel的用途" in compact:
        return "Channel 底层可以理解成一个带锁的环形队列，外加发送等待队列和接收等待队列。发送方和接收方会围绕这个缓冲区以及等待队列进行协作，所以它既能传递数据，也能天然承担同步和通信的作用。"
    if "select两个channel" in compact:
        return "select 监听 channel 越多，内部在选择就绪分支时要做的遍历和调度开销就越大，所以 channel 数量增加后延迟可能出现抖动。另外如果不同分支的负载差异明显，也会进一步放大这种抖动。"
    if "面对对象的三大特征" in compact or "面向对象的三大特征" in compact:
        return "面向对象三大特征一般指封装、继承和多态。封装是把数据和行为收进类里并控制访问边界，继承是复用父类能力并建立层次关系，多态则是在同一接口下根据对象实际类型表现出不同实现。"
    if "协程的使用需要注意哪两个方面" in compact:
        return "协程使用时最需要注意的通常有两个方面：第一是生命周期管理，避免 goroutine 泄漏；第二是共享数据访问，避免因为竞争条件导致错误。实际开发里常见做法是结合 `context`、channel 和锁来控制这两点。"
    if "调用一个函数" in compact and "具体过程" in compact:
        return "调用一个函数时，首先会把参数按调用约定传递到寄存器或栈上，然后保存返回地址和必要上下文，再跳转到目标函数执行。函数结束后会恢复栈帧和寄存器状态，最后把返回值交还给调用方。"
    if "auto,auto&,auto&&" in compact:
        return "`auto` 是按值推导，通常不会保留引用语义；`auto&` 会保留左值引用，适合避免拷贝；`auto&&` 则是通用引用，既能绑定左值也能绑定右值，在模板和转发场景里更常见。"
    if "if/switch中的初始化器" in compact:
        return "if 或 switch 初始化器允许你先在条件语句里定义一个局部变量，再基于这个变量判断分支。它的优势是把变量作用域限制在当前语句内部，代码更紧凑，也更不容易污染外层作用域。"
    if "bufferpool" in compact:
        return "Buffer Pool 可以理解成数据库在内存中的页缓存，主要缓存表数据页和索引页。它的意义是减少磁盘 IO，提高读写性能，同时也能配合刷盘策略和淘汰策略平衡性能与一致性。"
    if "golang互斥锁的基本原理" in compact or ("golang" in compact and "互斥锁" in compact):
        return "Go 里的互斥锁本质上是用状态位和等待队列来实现并发互斥。无竞争时通常能通过原子操作直接加锁；有竞争时，拿不到锁的协程会进入等待状态，等持锁方释放后再被唤醒继续执行。"
    if "volatile关键字的作用" in compact:
        return "`volatile` 的作用是告诉编译器，这个变量的值可能会被外部异步修改，所以不要随意做寄存器缓存优化。它能约束一部分可见性问题，但不能保证原子性，也不能替代真正的线程同步。"
    if "大小端数据如何转换" in compact:
        return "网络传输里通常统一使用网络字节序，也就是大端序。如果主机本身是小端，就需要在发送前用 `htonl`、`htons` 之类的函数把主机字节序转换成网络字节序，接收后再用 `ntohl`、`ntohs` 转回来。"
    if "根据字段查找到某条数据在哪张表" in compact:
        return "分表后想定位数据在哪张表，核心是统一分片规则。常见做法是根据用户 ID 或其他分片键做取模、范围映射或一致性哈希，查询时按同样规则先算出目标分表，再去对应表里查。"
    if "map在什么时候触发扩容" in compact:
        return "Map 通常会在装载因子过高或者桶内冲突太严重时触发扩容。有些实现还会区分真正扩容和等量重排，前者增加桶数量，后者主要是为了把过于拥挤的桶重新整理。"
    if "hash冲突" in compact and "解决" in compact:
        return "哈希冲突就是不同 key 经过哈希计算后落到了同一个桶里。常见解决办法有拉链法、开放寻址法和再哈希，工程实现里最常见的还是链表或桶结构配合扩容来降低冲突影响。"
    if "等待多个协程的结束" in compact or ("add和wait" in compact and "底层实现" in compact):
        return "Go 里等多个协程结束，最常见的方法就是 `sync.WaitGroup`。`Add` 负责增加计数，`Done` 等价于减一，`Wait` 会在计数归零前阻塞；底层核心还是一个并发安全计数器加唤醒机制。"
    if "docker怎样build镜像" in compact:
        return "构建 Docker 镜像一般就是先写 Dockerfile，再执行 `docker build -t 镜像名 .`。构建时 Docker 会按层执行指令，并尽量复用已经存在的缓存层来减少重复构建时间。"
    if "怎样进入运行的容器" in compact:
        return "进入正在运行的容器，最常见的方式是 `docker exec -it 容器名 /bin/bash`，如果容器里没有 bash，也可以换成 `/bin/sh`。`exec` 是在已有容器里再启动一个交互进程，不会重启容器。"
    if "介绍一下raft协议" in compact or "raft协议" in compact:
        return "Raft 是一种分布式一致性协议，节点角色主要分成 Leader、Follower 和 Candidate。它通过选举机制选出 Leader，再由 Leader 负责日志复制和提交，从而保证多节点最终看到一致的数据状态。"
    if "golang并发原语是什么" in compact:
        return "Go 常见并发原语包括 `Mutex`、`RWMutex`、`WaitGroup`、`Once`、`Cond` 和原子操作。它们分别解决互斥访问、读写分离、等待协程完成、单次初始化、条件唤醒和无锁同步这些问题。"
    if "golanggc三色标记法" in compact or "三色标记法" in compact:
        return "三色标记法会把对象分成白、灰、黑三类。白色表示还没访问到，灰色表示已经访问到但引用还没扫描完，黑色表示对象和它引用的对象都已经扫描完成；最终剩下的白色对象就可以被回收。"
    if "golang程序启动时发生什么" in compact:
        return "Go 程序启动后，运行时会先做一系列初始化，比如内存分配器、调度器、GC 相关结构和主协程环境，之后才会真正进入 `main.main` 执行业务代码。也就是说，runtime 会先把执行环境准备好。"
    if "虚函数表和虚函数表指针的创建时机" in compact:
        return "虚函数表通常在编译期就已经为类准备好了，而对象里的虚函数表指针会在构造阶段被写入。简单说，vtable 是类级别准备的，vptr 是对象创建时初始化的。"
    if "gin框架常用中间件" in compact:
        return "gin 常用中间件包括请求日志、异常恢复 `Recovery`、跨域处理、鉴权、限流和统一错误处理等。它们的本质都是把通用逻辑抽到业务处理前后，避免在每个接口里重复写。"
    if "context的使用场景" in compact:
        return "`context` 最常见的用途有三个：传递超时/截止时间、传递取消信号，以及在一条请求链路里传递少量上下文信息。它特别适合 HTTP 请求、数据库调用和多协程协同退出这类场景。"
    if "inode是什么" in compact:
        return "inode 可以理解成文件的元数据结构，里面记录了文件大小、权限、时间戳以及数据块位置等信息。文件名本身通常不直接存在 inode 里，而是目录项把文件名映射到 inode 编号。"
    if "路径和偏移量确定读写磁盘的位置" in compact:
        return "路径首先要通过目录层级解析到目标文件的 inode，再根据 inode 找到文件对应的数据块；偏移量则决定最终访问的是哪个数据块以及块内的哪个位置。把这两步结合起来，才能定位到真正的磁盘读写位置。"
    if "enum和enumclass的区别" in compact:
        return "`enum` 的枚举值会直接暴露到外层作用域里，也可能发生隐式类型转换；`enum class` 作用域更严格，类型也更安全，默认不会自动转成整数。现代 C++ 里通常更推荐使用 `enum class`。"
    if "printf是怎么实现的" in compact:
        return "`printf` 的核心就是先解析格式字符串，再根据占位符类型从可变参数列表里依次取值，最后把这些值格式化输出。底层依赖的是 `va_list`、`va_start`、`va_arg` 这套可变参数机制。"
    if "golangchannel的底层实现" in compact or "channel的底层实现" in compact:
        return "Channel 底层可以理解成一个带锁的环形缓冲区，再配合发送等待队列和接收等待队列。发送时要么直接把数据写进缓冲区，要么唤醒等待接收方；接收时则从缓冲区取数据，或者直接和等待发送方配对。"
    if "channel在项目中的4种典型应用" in compact:
        return "Channel 在项目里最常见的几个用途是：做协程间数据传递、做任务或消息队列、做并发同步通知，以及做超时控制或取消信号传递。它既能传值，也能顺手承担同步职责。"
    if "文件服务器如何选型" in compact:
        return "文件服务器选型核心要看文件规模、访问模式、吞吐要求和一致性要求。小规模场景可以直接用本地磁盘或 NFS；如果文件量大、并发高、还需要高可用，通常会考虑对象存储、分布式文件系统或 CDN 配合缓存方案。"
    if "redis缓存和本地缓存该如何取舍" in compact:
        return "本地缓存访问速度最快，适合单机热点数据，但实例之间不共享，更新一致性更难控制；Redis 是集中式缓存，便于多实例共享和统一失效，但多了一次网络访问。实际系统里常常会把本地缓存和 Redis 组合使用。"
    if "缓存数据量很大" in compact and "放不下" in compact:
        return "如果缓存数据量已经大到单机内存放不下，常见做法有分片缓存、冷热分层、只缓存热点数据，或者把部分数据下沉到本地缓存和数据库联合读取。核心思路是不要试图把所有数据都塞进同一层缓存里。"
    if "几个常见的linux操作" in compact or "linux操作" in compact and "常见" in compact:
        return "常见 Linux 操作通常要熟悉文件命令如 `ls`、`cat`、`grep`、`find`，进程命令如 `ps`、`top`、`kill`，网络命令如 `netstat`、`ss`，以及磁盘命令如 `df`、`du`。面试里更看重你是否知道这些命令分别用来排什么问题。"
    if "怎么样的回答会让面试官更满意" in compact:
        return "更让面试官满意的回答，一般有三个特点：先给明确结论，再把原理和场景讲清，最后主动补边界条件或取舍。这样既能体现思路清楚，也能说明你不是只会背概念。"
    if "如何设计一个朋友圈" in compact:
        return "设计朋友圈这类系统，核心要先拆发布、收件箱、点赞评论、可见性和推送几个模块。数据量大时，一般还要考虑 feed 流的推拉模式、冷热分层、异步写扩散以及缓存加速。"
    if "面向对象编程的三大核心概念和5大基本原则" in compact:
        return "面向对象三大核心概念一般可以答封装、继承和多态；如果再往后讲基本原则，常见就是单一职责、开闭原则、里氏替换、接口隔离和依赖倒置，也就是常说的 SOLID。"
    if "vector处理大规模数据时的优化" in compact:
        return "vector 处理大规模数据时，最常见的优化是提前 `reserve` 容量，减少反复扩容带来的拷贝开销；如果对象比较重，还可以尽量使用移动语义或 `emplace_back`。另外要注意避免频繁头部插入，因为这会导致整体搬移。"
    if "vector和array的区别" in compact:
        return "`array` 大小固定，长度是类型的一部分，通常更接近静态容器；`vector` 大小可变，底层是连续内存，支持动态扩容。需要固定大小且更强调编译期确定性时更适合 `array`，一般业务里更常用 `vector`。"
    if "map可以寻址吗" in compact:
        return "map 元素通常不能直接取地址，因为 map 扩容和重排时元素位置可能变化，运行时不保证地址稳定。如果确实需要稳定地址，通常会把值设计成指针类型，再把这个指针放进 map。"
    if "map的两种扩容方式" in compact:
        return "map 常见有两类扩容：一种是桶数量翻倍的真正扩容，另一种是等量扩容，也就是桶数不变但做重排整理。前者解决容量不够，后者主要解决桶过于拥挤或溢出桶过多的问题。"
    if "atomic应用场景以及五种操作方法" in compact:
        return "atomic 适合计数器、状态位切换、无锁标记这类简单并发同步场景。常见操作可以答加载、存储、交换、比较并交换以及加减更新；它开销小，但适用范围通常只限于单变量同步。"
    if "切片的深拷贝与浅拷贝" in compact:
        return "切片直接赋值通常只是浅拷贝，因为复制的只是切片头部信息，底层数组还是共享的；真正的深拷贝需要重新分配一个新切片，再用 `copy` 把底层元素逐个拷过去。"
    if "为什么使用注册中心而不是用配置文件" in compact:
        return "注册中心的优势在于服务实例可以动态上下线，消费者不需要手工维护地址列表；配置文件更适合静态环境，但在服务频繁扩缩容和故障切换场景下维护成本会明显更高。"
    if "非虚函数和虚函数的调用原理" in compact:
        return "非虚函数调用在编译期就能确定目标地址，通常直接生成普通函数调用；虚函数调用则要先通过对象里的虚函数表指针找到虚表，再从虚表中取出目标函数地址，所以它支持运行时多态。"
    if "fflush与fsync的区别" in compact:
        return "`fflush` 只是把用户态缓冲区里的数据刷到内核缓冲区，不保证真正落盘；`fsync` 会要求内核把数据和必要元数据真正同步到磁盘。简单说，`fflush` 到内核，`fsync` 到磁盘。"
    if "发给10个协程" in compact and "升序" in compact:
        return "想让 10 个协程按升序打印数字，核心是控制执行顺序。常见做法是用 channel 把协程串起来，让上一个协程打印完再唤醒下一个；也可以用条件变量或共享状态配合唤醒顺序来实现。"
    if "golang中哪些数据类型是线程安全的" in compact:
        return "Go 里不能简单地说某种内置类型天然线程安全，大多数类型的并发安全取决于访问方式。像 channel、原子变量和 `sync.Map` 在特定语义下可以安全并发使用，但普通 map、slice、结构体字段在并发写时通常都不安全。"
    if "golang逃逸情况分析" in compact or "golang内存逃逸有了解吗" in compact:
        return "内存逃逸是指本来可能分配在栈上的变量，因为生命周期超出当前函数、被外部引用或大小不确定，最终被分配到了堆上。逃逸分析就是编译器判断变量该放栈还是放堆的机制。"
    if "sql语句求每个班级大于18的人数" in compact or "查出每个班不及格的人数" in compact:
        return "这类 SQL 聚合题最常见的写法是 `SUM(CASE WHEN 条件 THEN 1 ELSE 0 END)` 再配合 `GROUP BY 班级`。核心思路就是先按班级分组，再在聚合过程中做条件统计。"
    if "goroutine怎么做同步控制" in compact:
        return "goroutine 做同步控制，最常见的方式有 `Mutex`、`RWMutex`、`WaitGroup`、channel 和 `context`。用锁解决共享资源互斥，用 WaitGroup 等待任务结束，用 channel 和 context 做协同通知与退出控制。"
    if "redis线程安全问题如何解决" in compact:
        return "Redis 单实例执行命令本身通常是串行的，但真正的线程安全问题更多出现在客户端并发访问、分布式多实例以及缓存和数据库联动场景里。常见解决办法是把单条操作做成原子命令，复杂逻辑用 Lua 或事务，跨实例场景再配合分布式锁。"
    if "如何定位goroutine溢出" in compact:
        return "定位 goroutine 暴涨，通常先看监控里的协程数量变化，再结合 `pprof` 的 goroutine dump 找堆积点，重点排查是否有 channel 长期阻塞、网络请求不超时、任务没退出或递归创建协程这类问题。"
    if "recover怎么使用的" in compact or ("recover" in compact and "defer" in compact):
        return "`recover` 只能在 `defer` 里生效，用来捕获当前协程里已经发生的 panic，防止程序继续向上崩溃。相比普通“函数最后执行”的逻辑，`defer` 的优势是它在函数异常退出时也会执行，所以特别适合资源释放和 panic 兜底。"
    if "如何控制goroutine的生命周期" in compact:
        return "控制 goroutine 生命周期，最常见的办法是通过 `context` 传递取消信号，或者通过关闭 channel、设置退出标记来通知协程结束。核心就是让 goroutine 有明确的退出条件，而不是无限阻塞或无限循环。"
    if "map、slice未初始化操作会怎样" in compact:
        return "未初始化的 `slice` 是 `nil`，但通常还能安全做 `len`、`cap` 和 `append`；未初始化的 `map` 读操作没问题，但一旦写入就会直接 panic。真发生 panic 时，应该先用 `recover` 做兜底，再定位是哪类未初始化访问导致的。"
    if "c++类型推导用法" in compact:
        return "C++ 类型推导最常见的就是 `auto`、`decltype` 和模板推导。它的价值在于减少冗长类型书写、避免手写类型出错，但使用时一定要清楚引用、`const` 和值类别是否会被保留。"
    if "mysql为什么采用b+树存储" in compact:
        return "MySQL 选择 B+ 树，主要是因为它更适合磁盘存储和范围查询。B+ 树内部节点只存键和指针，单个节点能容纳更多分支，树高更低；所有数据都在叶子节点，叶子节点之间还有链表连接，所以范围扫描效率也更高。"
    if "mysql是怎么执行一条sql语句" in compact:
        return "一条 SQL 语句进入 MySQL 后，通常会先经过连接器、解析器、优化器，再到执行器真正执行。执行过程中如果涉及 InnoDB，还会进一步走索引定位、Buffer Pool 命中、回表或事务日志这些底层流程。"
    if "tcp如何保证传输可靠性" in compact:
        return "TCP 可靠传输主要靠序号、确认应答、超时重传、滑动窗口和拥塞控制这几套机制共同保证。简单说，它既保证数据不丢、不乱序，也尽量避免一下子把网络压垮。"
    if "手撕定时器实现" in compact:
        return "实现定时器，常见思路有最小堆、时间轮或者有序链表。面试里最常答的是最小堆方案：堆顶放最早到期的任务，取堆顶判断是否到期，到期就执行，没到期就继续等待。"
    if "redis持久化aof和rdb的区别" in compact:
        return "RDB 是定时把内存状态做快照落盘，恢复速度快，但可能丢最后一段时间的数据；AOF 是把写命令追加到日志里，数据更完整，但文件更大、恢复也更慢。实际生产里常常会配合混合持久化一起使用。"
    if "c++什么时候生成默认的构造函数" in compact:
        return "如果类里没有显式声明任何构造函数，编译器通常会为它隐式生成默认构造函数。这个默认构造函数主要负责调用成员对象和基类的默认构造，但并不会自动替你把所有普通内置类型成员初始化成 0。"
    if "写文件时进程宕机" in compact:
        return "数据有可能丢失，因为很多时候应用写文件只是先写进了用户态缓冲区或内核页缓存，还没有真正落盘。只有在调用 `fsync`、`fdatasync` 或依赖文件系统刷盘策略真正把数据写到磁盘之后，持久性才更有保障。"
    if "手撕unique_ptr" in compact:
        return "`unique_ptr` 的核心是独占所有权，同一时刻只能有一个指针拥有对象。实现时通常就是一个裸指针加析构时自动释放逻辑，同时禁用拷贝，只允许移动，这样才能保证所有权唯一。"
    if "如何定义只能在堆上生成对象的类" in compact:
        return "想让对象只能在堆上创建，常见做法是把析构函数设成 `private` 或 `protected`，这样外部就不能定义栈对象，因为栈对象离开作用域时析构函数必须可见。然后再通过工厂函数或静态方法统一返回堆上创建的对象。"
    if "c++多继承是什么" in compact:
        return "多继承就是一个类同时继承多个父类，这样可以一次拿到多个父类的接口和实现。问题主要在于可能带来命名冲突、二义性和菱形继承结构，所以实际使用时通常会更谨慎。"
    if "c++weak_ptr" in compact or "weak_ptr如何实现" in compact:
        return "`weak_ptr` 不拥有对象，它只是观察 `shared_ptr` 管理的对象，所以不会增加强引用计数。它最常见的用途是打破循环引用，使用前一般要先通过 `lock()` 拿到一个临时的 `shared_ptr`。"
    if "手撕shared_ptr" in compact or "shared_ptr底层实现" in compact:
        return "`shared_ptr` 的核心是共享所有权，它底层通常会维护一个控制块，里面记录强引用计数、弱引用计数和删除器。每拷贝一次 `shared_ptr`，强引用计数就加一；销毁时减一，减到零才真正释放对象。"
    if "手撕lrucache" in compact:
        return "LRU Cache 最经典的实现就是哈希表加双向链表。哈希表负责 O(1) 定位节点，双向链表负责 O(1) 把最近访问的节点移动到头部、把最久未使用的节点从尾部淘汰。"
    if "redis如何实现分布式锁" in compact or "redis自旋锁如何实现" in compact:
        return "Redis 分布式锁最常见的做法是 `SET key value NX PX ttl`，这样能原子地完成“只有不存在时才加锁”和“设置过期时间”。释放锁时一般要比对唯一 value，再用 Lua 保证删除动作原子，避免误删别人的锁。"
    if "channel底层结构分析" in compact or "有缓存的channel的数据接收和发送流程" in compact:
        return "Channel 底层可以理解成一个带锁的环形缓冲区，再配合发送等待队列和接收等待队列。有缓冲 channel 发送时先尝试写进缓冲区，接收时先从缓冲区取；如果缓冲区状态不满足，就把协程挂到对应等待队列里。"
    if "关闭的channel数据的发送与接收" in compact:
        return "向已经关闭的 channel 发送数据会直接 panic；从已经关闭的 channel 接收数据不会 panic，如果缓冲区里还有数据，会先把剩余数据读完，之后再继续接收就会拿到元素类型的零值，同时 `ok` 为 `false`。"
    if "开辟多个写协程向一个channel中写数据" in compact:
        return "多个写协程同时往一个 channel 写数据时，整体并不保证全局有序，谁先成功写进去取决于调度时机和 channel 状态。channel 只保证单个发送操作本身的原子性，不保证多个生产者之间的顺序。"
    if "客户端分别通过tcp和udp发三个包" in compact:
        return "通过 TCP 发三个包，服务端未必就按三次 `recv` 收到三包，因为 TCP 是面向字节流的，可能被合并也可能被拆分；通过 UDP 发三个包，服务端通常会按三个独立数据报去接收，因为 UDP 保留报文边界。"
    if "const与static关键字的用法" in compact:
        return "`const` 用来表达只读语义，限制变量、参数或成员函数不被修改；`static` 则表示静态存储期或类级共享属性。和 `this` 的关系在于：静态成员函数没有 `this` 指针，普通成员函数默认会隐式带一个 `this`。"
    if "继承下的构造函数和析构函数执行顺序" in compact:
        return "构造时一定是先构造基类，再构造成员对象，最后执行子类自己的构造函数体；析构顺序正好相反，先执行子类析构，再析构成员对象，最后析构基类。"
    if "override,final的作用" in compact or ("override" in compact and "final" in compact):
        return "`override` 用来明确声明当前虚函数是重写父类的，如果签名不匹配，编译期会直接报错；`final` 可以修饰类或虚函数，表示不允许继续被继承或重写。它们的主要价值是提高可读性和编译期安全性。"
    if "c++pimpl" in compact:
        return "Pimpl 的核心是把类的具体实现细节藏到一个私有实现类指针后面。这样做的好处通常有两个：一是降低头文件依赖，减少编译开销；二是隐藏实现细节，提高 ABI 稳定性。"
    if "c++17的常用特性" in compact:
        return "C++17 常见特性可以答结构化绑定、`if constexpr`、折叠表达式、`std::optional`、`std::variant`、`std::string_view` 以及并行算法支持等。面试里更重要的是能结合场景说明这些特性解决了什么问题。"
    if "networkio的流程" in compact:
        return "网络 IO 的流程通常是应用先发起读写请求，内核负责和网卡、协议栈交互，数据准备好之后再通知应用处理。Reactor 模式就是把“监听事件”和“处理事件”拆开，通过 IO 多路复用统一感知连接是否可读可写。"
    if "文件服务器如何选型" in compact:
        return "文件服务器选型最核心的是看文件规模、吞吐要求、访问模式和可用性要求。静态资源多时会优先考虑对象存储和 CDN；内部共享文件可以考虑 NFS；如果并发高、容量大且要求高可用，则更适合分布式文件系统。"
    if "map为什么有哈希冲突" in compact:
        return "哈希冲突是因为不同 key 经过哈希函数计算后，可能落到同一个桶里。解决方法常见有拉链法、开放寻址法和再哈希，工程实现里最常见的还是桶加链表或桶加重排这种方式。"
    if "redis缓存和本地缓存该如何取舍" in compact:
        return "本地缓存访问最快，适合单机热点数据，但更新一致性难控制；Redis 适合多实例共享缓存，管理更集中，但多了一次网络访问。很多系统会把两者结合起来，用 Redis 做主缓存、本地缓存做热点加速。"
    if "缓存数据量很大" in compact and "放不下" in compact:
        return "缓存放不下时，通常不会继续硬塞，而是做分片缓存、冷热分层或者只缓存热点数据。必要时还会把一部分数据下沉到本地缓存、数据库或对象存储，再通过多级缓存结构减少核心缓存压力。"
    if "channel在项目中的4种典型应用" in compact:
        return "channel 在项目里的典型应用一般可以答四类：协程间数据传递、任务队列、并发同步通知，以及超时/取消信号控制。它最大的优势是把“传值”和“同步”统一到了一个语义里。"
    if "defer的应用场景" in compact or "讲讲defer关键字" in compact or "defer的作用与底层原理" in compact:
        return "`defer` 最常见的应用就是资源释放、解锁、关闭文件以及 panic 兜底。它的执行顺序是后注册先执行，底层本质上是运行时把延迟调用挂到当前函数返回路径上。"
    if "视频文件上传到文件服务器和业务服务器的差异" in compact:
        return "视频文件直接传业务服务器，优势是实现简单，但业务服务会承受更大的带宽和存储压力；直接传文件服务器或对象存储，可以把大文件流量从业务层剥离出去，业务层只负责鉴权、记录元数据和回调确认。"
    if "mysql数据表导入的方式迁移数据" in compact:
        return "MySQL 迁移数据常见方式有 `mysqldump`、`LOAD DATA`、主从同步、binlog 回放以及数据同步工具。选哪种方式主要取决于数据量大小、是否需要不停机、以及是否要求实时增量同步。"
    if "mysql与redis的差别" in compact:
        return "MySQL 是关系型数据库，强调持久化、事务和复杂查询；Redis 是内存型键值存储，更强调低延迟和高并发访问。一般来说，MySQL 更适合存主数据，Redis 更适合做缓存和高速读写场景。"
    if "一图详解mysql软件架构" in compact:
        return "MySQL 软件架构大致可以分成连接层、服务层和存储引擎层。连接层负责鉴权和连接管理，服务层负责解析、优化和执行，存储引擎层负责真正的数据读写和事务、日志等底层实现。"
    if "mysql查询一条数据的过程" in compact:
        return "查询一条数据时，SQL 会先经过连接器、解析器、优化器，再由执行器真正执行。如果走索引，执行器会让存储引擎通过索引定位记录；如果查询字段不被索引覆盖，还可能发生回表。"
    if "分布式一致性是什么" in compact:
        return "分布式一致性说的是多个节点上的数据在并发更新、网络延迟和故障情况下，怎样仍然维持逻辑上的一致状态。常见解决思路包括主从复制、一致性协议、分布式事务以及最终一致性补偿机制。"
    if "用golang的channel实现并发控制" in compact and "奇偶数" in compact:
        return "这种题常见做法是准备两个 channel，分别控制奇数协程和偶数协程的执行时机。一个协程打印完之后给另一个 channel 发信号，这样两个协程就能交替输出升序数字。"
    if "怎么样的回答会让面试官更满意" in compact:
        return "更让面试官满意的回答，通常要先给结论，再把原理和场景讲清，最后主动补边界条件和取舍。这样既体现思路完整，也能说明你不是只会背关键词。"
    if "设计模式应用：组合模式" in compact:
        return "组合模式的核心是把单个对象和对象组合统一成同一种接口来处理。这样调用方就不用区分当前面对的是叶子节点还是整棵子树，非常适合树形结构、目录结构和菜单组件这类场景。"
    if "堆和栈在操作系统底层的实现" in compact:
        return "栈通常由操作系统为线程自动维护，按固定方向连续增长和回收；堆则更像一块由运行时或分配器管理的大块动态内存区域，需要通过分配算法来切分、复用和回收。"
    if "什么是内存泄露" in compact and "检测" in compact:
        return "内存泄漏就是本来已经不再需要的内存没有被释放，导致进程占用持续增长。常见检测方法包括 Valgrind、ASan/LSan、堆快照分析，以及长期运行中的内存曲线监控。"
    if "智能指针种类以及使用场景" in compact:
        return "常见智能指针有 `unique_ptr`、`shared_ptr` 和 `weak_ptr`。`unique_ptr` 适合独占所有权场景，`shared_ptr` 适合共享生命周期管理，`weak_ptr` 主要用来打破循环引用。"
    if "restful风格api设计规范" in compact:
        return "RESTful API 设计通常强调资源化命名、统一用 HTTP 动词表达操作、状态码语义清晰，以及接口尽量无状态。简单说，URL 表示资源，GET/POST/PUT/DELETE 表示动作。"
    if "go中协程间通信的方法有哪些" in compact:
        return "Go 协程间通信最常用的是 channel，因为它既能传值也能做同步。除此之外，也可以通过共享内存配合 `Mutex`、`RWMutex`、`Cond`、`WaitGroup` 或原子操作来完成协同。"
    if "golang内存逃逸现象是什么" in compact or "golang逃逸情况分析" in compact or "golang内存逃逸有了解吗" in compact:
        return "内存逃逸是指变量本来可能分配在栈上，但因为生命周期超出了当前函数、被外部引用或大小在编译期无法确定，最终被分配到了堆上。逃逸分析就是编译器用来判断这一点的机制。"
    if "算法求字符串位置" in compact:
        return "求字符串位置，最直接的方法是双指针或暴力匹配；如果数据量大、匹配频繁，也可以用 KMP 来降低重复回退带来的开销。具体用哪种方式，要看题目输入规模和约束。"
    if "算法最长公共序列" in compact:
        return "最长公共子序列一般用动态规划。定义 `dp[i][j]` 表示两个字符串前 `i` 个字符和前 `j` 个字符的最长公共子序列长度，如果当前字符相等就取左上角加一，不相等就取上方和左方较大值。"
    if "算法求最长回文子串" in compact:
        return "最长回文子串常见做法是中心扩展。把每个字符和每对相邻字符都当作回文中心，向两边扩展，扩展过程中记录能达到的最长区间。"
    if "水平触发和边缘触发的区别" in compact:
        return "水平触发只要缓冲区还有数据，就会持续通知；边缘触发只在状态从“无”变成“有”的瞬间通知一次，所以需要应用一次性把数据尽量读干净。简单说，水平触发更稳，边缘触发效率更高但更容易写错。"
    if "请简述多态实现的原理" in compact:
        return "多态实现的核心是虚函数表。对象里通常会保存一个指向虚表的指针，真正调用虚函数时，会先通过这个虚表指针找到对应函数地址，再完成运行时绑定。"
    if "如何解决头文件循环包含的问题" in compact:
        return "解决头文件循环包含，最常见的方法就是前向声明加指针或引用，把真正的 `#include` 放到 `.cpp` 文件里。如果两个类必须互相依赖完整定义，那通常说明设计耦合太高，需要重新拆分职责。"
    if "如何使用gdb调试不带调试信息的可执行程序" in compact:
        return "没有调试信息时，gdb 依然可以调试程序，只是你看到的更多是汇编和地址而不是源码行号。常见做法是结合 `objdump`、`nm`、`readelf` 看符号，再在 gdb 里按地址断点、查看寄存器和栈帧。"
    if "如何利用ai提高生产力" in compact:
        return "想用 AI 提高生产力，核心不是把所有事都交给 AI，而是把它用在检索资料、生成初稿、写重复代码、整理文档和辅助复盘这些高重复环节。最终的判断、取舍和验收仍然要由人来完成。"
    if "goroutine怎么做同步控制" in compact:
        return "goroutine 做同步控制，最常见的方法有 `Mutex`、`RWMutex`、`WaitGroup`、channel 和 `context`。锁更适合互斥共享资源，WaitGroup 适合等待结束，channel 和 context 更适合做协同通知与退出控制。"
    if "对性别创建索引为什么快不了" in compact:
        return "像性别这种区分度很低的字段，创建索引通常收益很小，因为大量记录都会命中同样的值，优化器可能觉得走索引后还要回表，成本反而更高，所以很多时候会直接选择全表扫描。"
    if "c++调用c函数" in compact or "c调用c++函数" in compact:
        return "C++ 调用 C 函数通常没问题，关键是声明时要用 `extern \"C\"` 关闭名字修饰；反过来 C 调用 C++ 函数时，也需要把导出的接口包装成 C 风格符号，否则链接阶段找不到对应名字。"
    if "redis线程安全问题如何解决" in compact:
        return "Redis 单实例命令执行通常是串行的，但真正的线程安全问题更多出现在客户端并发访问、分布式多实例和缓存联动场景里。解决思路一般是尽量用原子命令，复杂操作用 Lua 或事务，跨实例场景再配合分布式锁。"
    if "获取goroutine里面的一个函数执行的返回值" in compact:
        return "想拿到 goroutine 里函数的返回值，最常见的方式是把结果写进 channel，然后由外部协程从 channel 里取出来。这样既能拿到值，也能顺带完成协程间同步。"
    if "如何在defer中修改方法返回值" in compact:
        return "想在 `defer` 里修改返回值，前提是函数用了命名返回值。因为命名返回值在函数返回前仍然是可访问变量，所以 `defer` 执行时可以直接改它，最终返回给调用方的就是修改后的值。"
    if "类对象的大小由哪些因素决定" in compact:
        return "类对象大小主要由成员变量大小、内存对齐填充，以及是否存在虚函数导致的虚指针共同决定。静态成员不算在对象实例大小里，因为它们不属于某个具体对象。"
    if "extern的作用" in compact and "extern“c”" in compact:
        return "`extern` 用来声明这个符号定义在别处，当前文件只是引用它；`extern \"C\"` 则是关闭 C++ 名字修饰，方便和 C 代码或 C 风格接口链接。全局 extern 变量一般落在数据段或 BSS 段，取决于是否显式初始化。"
    if "指针与引用的区别" in compact:
        return "指针本质上是一个地址变量，可以为空、可以改指向；引用本质上是已有对象的别名，定义时必须初始化，之后也不能改绑到别的对象。简单说，指针更灵活，引用更像更安全的别名。"
    if "用户态与内核态的区别" in compact:
        return "用户态权限较低，不能直接执行特权操作；内核态权限更高，可以访问硬件和执行特权指令。程序从用户态切到内核态，通常发生在系统调用、中断或异常处理时。"
    if "lambda表达式底层实现原理" in compact:
        return "lambda 底层通常会被编译器转换成一个匿名闭包类，对捕获的变量保存成成员，再通过重载 `operator()` 让这个对象表现得像函数一样可调用。"
    if "10万条数据分页查询优化方案" in compact:
        return "大数据量分页时，最常见的问题是深分页导致大量扫描。优化思路一般是尽量使用覆盖索引、基于主键或时间字段做游标翻页，必要时再配合分表分库或缓存，避免每次都从头扫到目标位置。"
    if "panic与匿名函数的异常捕获和处理" in compact:
        return "Go 里想捕获 `panic`，必须配合 `defer` 和 `recover`。如果是在匿名函数里处理异常，通常会在匿名函数内部放一个 `defer`，再在里面调用 `recover`，否则 panic 会继续往外层抛。"
    if "go中协程间通信的方法有哪些" in compact:
        return "Go 协程间通信最常见的方法是 channel，它既能传数据也能做同步；除此之外，也可以通过共享内存配合锁、条件变量、WaitGroup 或原子操作来协同，但 Go 官方更推崇“通过通信共享内存”。"
    if "调用一个函数" in compact and "具体过程" in compact:
        return "调用一个函数时，参数会先按调用约定传递到寄存器或栈上，再保存返回地址和必要的现场信息，然后跳转到目标函数执行。函数结束时再恢复现场，把返回值交还给调用方。"
    if "golang协程调度" in compact or ("线程上下文切换" in compact and "协程" in compact):
        return "Go 协程调度本质上是 G、M、P 三者协作。真正一定会发生线程上下文切换的典型场景通常是阻塞系统调用、线程被抢占、线程主动让出 CPU，或者调度器把某个 G 切到别的 M 上执行。"
    if "golang协程的使用需要注意哪两个方面" in compact:
        return "协程使用时最需要注意的通常是生命周期管理和共享数据访问。前者主要防止 goroutine 泄漏，后者主要防止竞态条件，所以实际开发里常常要结合 `context`、channel、锁和超时控制一起使用。"
    if "c++多态相关" in compact or "c++多态解决了什么问题" in compact:
        return "多态解决的核心问题，是让调用方只依赖统一接口，而把具体实现留到运行时根据对象实际类型决定。这样可以降低耦合、提升扩展性，也是面向对象设计里很重要的一环。"
    if "golang互斥锁的基本原理" in compact:
        return "Go 里的互斥锁底层就是状态位加等待队列。无竞争时通过原子操作快速加锁，有竞争时把协程挂起，等持锁方释放后再唤醒等待协程继续执行。"
    if "tcp窗口的滑动过程" in compact:
        return "TCP 滑动窗口的核心就是发送方不必每发一个包都停下来等确认，而是可以在窗口范围内连续发送；随着 ACK 返回，窗口再向前滑动，从而在保证可靠性的同时提高吞吐。"
    if "nagle算法" in compact:
        return "Nagle 算法的目的是减少小包数量，它会尽量把多次小数据合并后再发送。好处是降低网络开销，缺点是可能增加交互时延，所以低时延场景常常会考虑关闭它。"
    if "tcp报文结构" in compact:
        return "TCP 报文头里最关键的字段包括源端口、目的端口、序号、确认号、窗口大小、标志位以及校验和。正是这些字段一起决定了连接管理、可靠传输和流量控制。"
    if "dhcp的具体流程" in compact:
        return "DHCP 典型流程可以概括成四步：Discover、Offer、Request、Ack。也就是客户端先广播找服务器，服务器给出可用地址，客户端确认要这个地址，最后服务器正式确认租约生效。"
    if "微服务注册与发现以及健康检查" in compact:
        return "服务注册与发现的核心是让实例上线后自动登记地址，下线或异常时及时摘除；健康检查则是用来判断实例当前是否还能正常提供服务。这样消费者就不用手工维护地址列表。"
    if "mysql索引机制与回表时机" in compact:
        return "二级索引查到的通常只是索引列和主键值，如果查询字段不在索引里，就还要再根据主键去聚簇索引查一次完整数据，这一步就叫回表。只有查询字段都被索引覆盖时，才能避免回表。"
    if "mysql数据落盘流程" in compact:
        return "MySQL 写入数据时，通常不会直接一步写到磁盘，而是先写内存页、redo log buffer，再按刷盘策略把日志和数据页逐步落盘。这样做是为了在性能和持久性之间做平衡。"
    if "redis的两种发布订阅的实现" in compact:
        return "Redis 的发布订阅最基础的就是普通 Pub/Sub，发布到某个 channel 后，订阅这个 channel 的客户端都会立即收到消息；另一类常见的是基于 Stream 或更可靠队列模型做的持久化消息流，它更适合需要消费确认和回放的场景。"
    if "开放性问题，设计微信的海量数据存储系统" in compact:
        return "这种题核心是分层存储和按业务拆分。通常会把冷热数据分开、用分库分表支撑高并发写入，再配合缓存、消息队列、异步归档和对象存储来降低核心数据库压力。"
    if "栈里面除了局部变量" in compact:
        return "栈里除了局部变量，一般还会有函数参数、返回地址、保存的寄存器、栈帧指针以及某些编译器生成的临时变量。它本质上是函数调用现场的整体上下文。"
    if "项目有没有做压测" in compact:
        return "如果面试问项目有没有做压测，比较完整的回答应该包括压测工具、压测场景、并发量、核心指标以及最后发现了哪些瓶颈。比如可以说用 `wrk` 压接口，重点看 QPS、P99 延迟和错误率，再结合监控看 CPU、内存和数据库负载。"
    if "虚析构函数的作用" in compact:
        return "虚析构函数的作用是保证通过父类指针删除子类对象时，子类析构函数也能被正确调用。否则只执行父类析构，子类资源就可能泄漏。"
    if "mutex底层原理" in compact:
        return "Mutex 的底层核心是状态位和等待队列。无竞争时通常通过原子操作直接拿锁；有竞争时就把线程或协程挂到等待队列里，等锁释放后再唤醒。"
    if "static_cast与dynamic_cast的区别" in compact:
        return "`static_cast` 主要是编译期转换，不做运行时安全检查，效率更高；`dynamic_cast` 依赖 RTTI 在运行时检查类型关系，更安全，但也有额外开销。需要向下转型且不确定类型时，更适合用 `dynamic_cast`。"
    if "类成员初始化顺序" in compact:
        return "类成员初始化顺序取决于成员在类里声明的先后顺序，而不是初始化列表里书写的顺序。实际构造时，先构造基类，再按成员声明顺序初始化成员，最后执行构造函数体。"
    if "map基本原理" in compact:
        return "map 的核心就是哈希表：先对 key 求哈希，再根据哈希值定位到桶，冲突时在桶里继续查找或重排。为了保证性能，运行时一般还会配合扩容和渐进式迁移。"
    if "go常见的三种序列化和反序列化" in compact:
        return "Go 常见的序列化方式可以答 JSON、protobuf 和 gob。JSON 通用、可读性好但体积大；protobuf 更紧凑、性能更高，适合服务间通信；gob 更偏 Go 内部生态，跨语言能力不如 protobuf。"
    if "get、post、put、delete" in compact:
        return "GET 通常用于查询资源，POST 常用于创建资源或触发提交动作，PUT 更偏完整更新，DELETE 用于删除资源。它们的区别不仅在名字，还体现在语义和幂等性上。"
    if "k8spod有了解吗" in compact or "pod有了解吗" in compact:
        return "Pod 是 Kubernetes 里最小的调度单位，里面可以包含一个或多个紧密协作的容器。Pod 内的容器共享网络、存储和部分运行环境，所以它更像是一组需要一起部署和运行的容器集合。"
    if "dockerfile中实现编译和运行阶段" in compact:
        return "这类场景一般会用多阶段构建和缓存分层。把依赖安装和编译步骤放在变化较少的前面，这样只要依赖没变，Docker 构建时就能直接复用缓存层，不需要每次都重新编译。"
    if "unique_ptr是怎么实现的" in compact and "删除器" in compact:
        return "`unique_ptr` 的实现核心是独占所有权，所以通常只保存一个裸指针并在析构时释放，同时禁用拷贝、只允许移动；`shared_ptr` 则需要额外维护引用计数控制块。删除器设计上的差异在于：`unique_ptr` 的删除器是类型的一部分，零成本但类型会变；`shared_ptr` 的删除器通常放在控制块里，灵活性更高。"
    if "逃逸分析的原理" in compact:
        return "逃逸分析是编译器判断变量该放栈上还是堆上的过程。只要变量生命周期超出当前函数、被外部引用，或者大小在编译期不容易确定，就更容易发生逃逸；好处是语义安全，代价是堆分配和 GC 压力会更大。"
    if "restful风格api设计规范" in compact:
        return "RESTful API 设计通常强调资源化命名、统一用 HTTP 动词表达操作、状态码语义清晰，以及接口尽量无状态。简单说，URL 表示资源，GET/POST/PUT/DELETE 表示动作。"
    if "数据库的事务是什么" in compact and "持久性的要求" in compact:
        return "事务本质上是一组要么全部成功、要么全部失败的操作，它靠 ACID 四个特性来保证正确性。至于持久性，MySQL 主要通过 redo log、刷盘策略和崩溃恢复机制来保证事务提交后的结果不会轻易丢失。"
    if "100w粉丝如何存储" in compact:
        return "粉丝量特别大时，通常不会把所有关系都堆在一张表里，而是会做分库分表、冷热分层和异步推送。Redis 更适合承接热点粉丝集合和在线推送队列，数据库则负责做持久化存储和最终一致。"
    if "长链和短链的相互转换" in compact:
        return "长链转短链的核心是给原始 URL 生成一个唯一短码，并把短码和原链接映射存下来；短链访问时，再根据短码查出原始链接并做重定向。重点在唯一性、查找效率和防刷控制。"
    if "goroutine怎么做同步控制" in compact:
        return "goroutine 做同步控制，最常见的方法有 `Mutex`、`RWMutex`、`WaitGroup`、channel 和 `context`。锁更适合互斥共享资源，WaitGroup 适合等待结束，channel 和 context 更适合做协同通知与退出控制。"
    if "对性别创建索引为什么快不了" in compact:
        return "像性别这种区分度很低的字段，创建索引通常收益很小，因为大量记录都会命中同样的值，优化器往往会认为走索引后还要回表，成本反而更高，所以很多时候会直接选择全表扫描。"
    if "c++调用c函数" in compact or "c调用c++函数" in compact:
        return "C++ 调用 C 函数通常没问题，关键是声明时要用 `extern \"C\"` 关闭名字修饰；反过来 C 调 C++ 函数时，也需要把导出的接口包装成 C 风格符号，否则链接阶段可能找不到对应名字。"
    if "redis线程安全问题如何解决" in compact:
        return "Redis 单实例命令执行通常是串行的，但真正的线程安全问题更多出现在客户端并发访问、分布式多实例以及缓存和数据库联动场景里。解决思路一般是尽量用原子命令，复杂操作用 Lua 或事务，跨实例场景再配合分布式锁。"
    if "如何获取goroutine里面的一个函数执行的返回值" in compact:
        return "想拿到 goroutine 里函数的返回值，最常见的方式是把结果写进 channel，然后由外部协程从 channel 里取出来。这样既能拿到值，也能顺带完成协程间同步。"
    if "如何在defer中修改方法返回值" in compact:
        return "想在 `defer` 里修改返回值，前提是函数使用了命名返回值。因为命名返回值在函数返回前仍然是可访问变量，所以 `defer` 执行时可以直接修改它，最终返回给调用方的就是修改后的值。"
    if "类对象的大小由哪些因素决定" in compact:
        return "类对象大小主要由成员变量大小、内存对齐填充以及是否存在虚函数带来的虚指针共同决定。静态成员不算在对象实例大小里，因为它们不属于某个具体对象。"
    if "extern的作用" in compact and "extern“c”" in compact:
        return "`extern` 用来声明这个符号定义在别处，当前文件只是引用它；`extern \"C\"` 则是关闭 C++ 名字修饰，方便和 C 代码或 C 风格接口链接。全局 extern 变量一般落在数据段或 BSS 段，取决于是否显式初始化。"
    if "指针与引用的区别" in compact:
        return "指针本质上是一个地址变量，可以为空、可以改指向；引用本质上是已有对象的别名，定义时必须初始化，之后也不能改绑到别的对象。简单说，指针更灵活，引用更像更安全的别名。"
    if "用户态与内核态的区别" in compact:
        return "用户态权限较低，不能直接执行特权操作；内核态权限更高，可以访问硬件和执行特权指令。程序从用户态切到内核态，通常发生在系统调用、中断或异常处理时。"
    if "lambda表达式底层实现原理" in compact:
        return "lambda 底层通常会被编译器转换成一个匿名闭包类，对捕获的变量保存成成员，再通过重载 `operator()` 让这个对象表现得像函数一样可调用。"
    if "什么情况下会导致goroutine泄露" in compact or "如何定位goroutine溢出" in compact:
        return "goroutine 泄露常见于 channel 长期阻塞、网络请求不超时、任务循环没有退出条件或者下游消费者已经退出但上游还在持续发送。定位时通常会结合监控和 `pprof` 的 goroutine dump 去找堆积点。"
    if "forrange中赋值的变量" in compact or "forrange" in compact and "临时变量" in compact:
        return "`for range` 里的循环变量通常是每轮复用同一个临时变量，所以直接取它的地址，很多时候拿到的是同一个地址。想避免这个问题，通常要在循环体里再拷贝一份局部变量。"
    if "0万条数据分页查询优化方案" in compact:
        return "大数据量分页时，最常见的问题是深分页导致大量扫描。优化思路一般是尽量使用覆盖索引、基于主键或时间字段做游标翻页，必要时再配合分表分库或缓存，避免每次都从头扫到目标位置。"
    if "protobuf" in compact:
        return "protobuf 使用时最需要注意的通常是字段编号不能随便改，以及新增字段时要考虑向前向后兼容。字段号一旦上线就尽量不要复用，另外 optional、repeated、默认值和旧版本解析行为也要提前评估。"
    if "redis与mysql的应用场景" in compact or ("redis" in compact and "mysql" in compact and "应用场景" in compact):
        return "Redis 更适合做缓存、计数器、排行榜、分布式锁这类高并发低延迟场景；MySQL 更适合做持久化存储、事务处理和复杂查询。实际系统里常见的做法是 MySQL 存主数据，Redis 承担热点数据和高频读写压力。"
    if "常见数据结构" in compact:
        return "常见数据结构至少要掌握数组、链表、栈、队列、哈希表、树、堆、图这些经典结构。其中面试里最常用的是数组、链表、哈希表、二叉树、堆和图搜索，因为这些结构既考基础操作，也经常直接对应算法题。"
    if "http与grpc的区别" in compact or ("http" in compact and "grpc" in compact and "区别" in compact):
        return "HTTP 更通用，浏览器和服务端都能直接使用，请求语义清晰，调试也方便；gRPC 基于 HTTP/2，默认用 protobuf 做序列化，传输效率更高，更适合内部服务调用。简单说，对外接口常见 HTTP，对内高性能 RPC 场景更常见 gRPC。"
    if "tcp" in compact and "udp" in compact and "区别" in compact:
        return "TCP 是面向连接的协议，传输时有确认、重传、流量控制和拥塞控制，所以可靠但开销更大；UDP 是无连接的，不保证可靠到达，开销更小、时延更低，更适合直播、语音、游戏这类实时场景。"
    if "http" in compact and "https" in compact and "区别" in compact:
        return "HTTPS 本质上是在 HTTP 之上加了一层 TLS/SSL，加密了传输内容，也能通过证书校验服务端身份；HTTP 是明文传输，性能开销更小，但安全性明显弱于 HTTPS。"
    if "进程" in compact and "线程" in compact and "区别" in compact:
        return "进程是资源分配的基本单位，线程是 CPU 调度的基本单位。进程之间地址空间隔离，稳定性更好但切换成本更高；线程共享同一进程的内存和资源，通信更方便，但并发控制会更复杂。"
    if "线程的三种实现方式" in compact:
        return "线程实现方式通常可以分成内核级线程、用户级线程和混合型线程。内核级线程由操作系统直接调度，切换成本更高但阻塞影响更小；用户级线程切换快，但一个系统调用阻塞可能拖住整个进程；混合型线程则是在两者之间做折中。"
    if "进程的底层逻辑" in compact:
        return "进程底层上就是操作系统为程序运行准备的一套独立执行环境，至少包括地址空间、页表、文件描述符、寄存器上下文和调度信息。CPU 在进程切换时，本质上是在保存和恢复这些执行上下文。"
    if "spring" in compact and "springboot" in compact and "区别" in compact:
        return "Spring 是基础框架，提供 IOC、AOP、事务等核心能力；Spring Boot 是基于 Spring 的工程化增强，重点在自动配置、starter 依赖和内嵌容器，能显著减少项目搭建和配置成本。"
    if ("hashmap" in compact and "concurrentmap" in compact) or ("hashmap" in compact and "hashtable" in compact):
        return "HashMap 线程不安全，适合单线程场景；Hashtable 通过整表加锁保证线程安全，但性能较差；ConcurrentHashMap 则用更细粒度的并发控制来兼顾线程安全和性能，所以多线程场景通常优先选它。"
    if "jvm内存模型" in compact or "方法区存什么" in compact:
        return "JVM 方法区主要存放类元信息、运行时常量池、静态变量以及 JIT 编译后的一些代码数据。在 JDK8 之后，很多实现把方法区落到了元空间，不再使用早期永久代那套实现方式。"
    if "ioc" in compact and "bean" in compact:
        return "IOC 的核心就是把对象创建和依赖管理交给 Spring 容器。Bean 初始化大致会经过扫描配置、实例化对象、依赖注入、执行初始化回调，最后再放入容器供其他组件使用。"
    if "redis和mysql如何保证一致性" in compact or ("redis" in compact and "mysql" in compact and "一致性" in compact):
        return "Redis 和 MySQL 一致性通常只能追求最终一致。常见做法是旁路缓存模式：先更新 MySQL，再删除缓存；如果对一致性要求更高，可以结合延迟双删、binlog 订阅、消息队列重试和幂等机制一起做补偿。"
    if "三次握手" in compact or "四次挥手" in compact:
        return "TCP 建立连接时需要三次握手，流程是客户端发 SYN、服务端回 SYN+ACK、客户端再回 ACK，这样双方才能确认收发能力都正常；断开连接通常是四次挥手，因为双方的发送和接收关闭是分开的，所以需要分别发送 FIN 和 ACK。"
    if "redis" in compact and "单线程" in compact:
        return "Redis 说的单线程，主要是指执行命令的核心线程是单线程。它之所以还能很快，是因为数据都在内存里、没有复杂的锁竞争、事件处理采用了 IO 多路复用，而且底层数据结构也比较高效。"
    if "聚簇索引" in compact:
        return "聚簇索引是指数据行本身就按索引键的顺序存储在 B+ 树叶子节点里。在 InnoDB 里，主键索引默认就是聚簇索引，所以通过主键查询时通常能直接定位到数据。"
    if "联合索引" in compact and "失效" in compact:
        return "联合索引常见的失效场景包括没有命中最左前缀、中间字段被跳过、字段上做了函数或隐式类型转换，以及范围查询截断了后续列。底层原因是 B+ 树只能按已有索引前缀有序利用。"
    if "缓存雪崩" in compact or "穿透" in compact or "击穿" in compact:
        return "缓存穿透是请求了本来就不存在的数据，解决思路通常是缓存空值或加布隆过滤器；缓存击穿是热点 key 失效后瞬间大量请求打到数据库，通常要加互斥锁或提前刷新；缓存雪崩是大量 key 同时过期，通常靠随机过期、多级缓存和限流降级来缓解。"
    if "协程如何关闭" in compact:
        return "协程本身不会被外部强制关闭，常见做法是通过 `context`、关闭 channel、设置退出标记或者让任务函数自然返回来结束协程。比较推荐的方式是用 `context.WithCancel` 统一传递退出信号。"
    if "csp" in compact and "共享变量" in compact and "区别" in compact:
        return "CSP 强调的是通过 channel 传递消息来通信，数据所有权会跟着消息流转，所以更容易约束并发访问；共享变量通信则是多个协程直接访问同一份数据，需要显式加锁，性能可能更高，但更容易出现竞态条件。"
    if "值类型" in compact and "引用类型" in compact:
        return "Go 里严格说并没有 Java 那种“引用类型”分类，但从使用习惯看，数组、结构体这些更偏值语义，而切片、map、channel、func、interface、pointer 这类内部持有引用关系的数据结构，拷贝后仍然会共享底层数据或状态。"
    if "实现了某个接口" in compact:
        return "在 Go 里一个结构体是否实现某个接口，不需要显式声明，只要它的方法集满足接口要求就算实现了。判断时可以直接看方法签名是否完整一致，也可以在编译期通过类型赋值来验证。"
    if "tag有什么作用" in compact:
        return "结构体 tag 本质上是附在字段后面的元信息，常用于 JSON 序列化、表单解析、校验、ORM 映射这些场景。运行时可以通过反射读取 tag，再根据 tag 内容决定字段怎么处理。"
    if "waitgroup" in compact and "原理" in compact:
        return "WaitGroup 本质上是一个计数器加阻塞唤醒机制。`Add` 负责增加等待任务数，`Done` 等价于减一，`Wait` 会在计数归零前阻塞，底层依赖原子操作和信号量机制来实现并发安全的等待与唤醒。"
    if "同步原语" in compact:
        return "Go 常见同步原语包括 `Mutex`、`RWMutex`、`WaitGroup`、`Once`、`Cond` 以及 `atomic` 包中的原子操作。它们分别用于互斥访问、读写分离、协程等待、单次初始化、条件通知和无锁计数等场景。"
    if "chan" in compact and "缓冲区满" in compact:
        return "如果带缓冲的 channel 满了又不想阻塞，常见做法是配合 `select` 加 `default` 分支做非阻塞发送；如果确实要丢弃旧数据，也可以先尝试读走一部分再写入，或者改成覆盖式缓存结构，而不是让发送方一直卡住。"
    if "内存泄漏" in compact:
        return "常见内存泄漏场景包括 goroutine 一直不退出、channel 或 map 持续增长不释放、切片长期引用大对象底层数组、定时器或全局缓存没清理，以及闭包把本该回收的对象长时间持有住。"
    if "切片的复制过程" in compact:
        return "切片复制时，先复制的是切片头部信息，也就是指针、长度和容量；如果只是直接赋值，底层数组还是共享的。真正想复制数据，需要用 `copy` 或重新分配一个新切片，再把元素逐个拷过去。"
    if "swagger" in compact and "gin" in compact:
        return "在 gin 里接入 swagger，通常是先写接口注释，再用 `swag init` 生成文档文件，最后通过 `gin-swagger` 和 `swaggerFiles` 挂一个文档路由。这样启动服务后，就可以直接在浏览器里查看和调试接口。"
    if "channel" in compact and "避免阻塞主协程" in compact:
        return "想避免主协程被 channel 阻塞，常见做法有三种：把发送和接收放到不同协程里、使用带缓冲的 channel、或者配合 `select` 和 `default` 做非阻塞读写。核心思路就是不要让主协程卡在一个没人处理的收发操作上。"
    if "分块上传" in compact or "断点续传" in compact or "多线程上传" in compact:
        return "分块上传一般是先把大文件切成多个块，每块单独上传并记录块编号；断点续传则是在服务端保存上传进度，客户端重试时只补传缺失块；多线程上传本质上就是多个分块并行发送，最后由服务端按顺序合并。"
    if "formdata" in compact and "binary" in compact:
        return "FormData 更适合浏览器表单和多字段一起上传的场景，既能带文件也能带普通字段；binary 上传更直接，报文体里就是原始文件流，协议更轻，但通常需要额外约定文件名、类型和其他元数据。"
    if "读写锁" in compact:
        return "读写锁允许多个读操作并发进行，但写操作会独占锁。适合读多写少的场景，因为这样能减少不必要的互斥等待；如果写操作频繁，读写锁的收益就会明显下降。"
    if "ping" in compact and "原理" in compact:
        return "ping 的原理是发送 ICMP Echo Request 报文，对端收到后回一个 Echo Reply。根据是否收到回包以及往返时间，就能判断目标主机是否可达，以及大致的网络时延情况。"
    if "单例模式" in compact:
        return "单例模式的核心是保证一个类在进程里只有一个实例，并且提供统一访问入口。常见写法是把构造函数私有化，再通过静态方法返回同一个实例；并发场景下还要注意加锁或用语言自带的一次性初始化机制。"
    if "共享内存的用法以及使用场景" in compact:
        return "共享内存的核心是让多个进程映射到同一块物理内存区域，从而避免重复拷贝、直接交换数据。它非常适合高吞吐、低延迟的进程间通信场景，但必须额外配合同步机制保证并发安全。"
    if "生产者、消费者用有缓存channel通信场景" in compact:
        return "这种场景里，最关键的是让生产者和消费者都有明确的退出条件。常见做法是用 `context` 传递取消信号，或者在合适时机关闭 channel，再让接收方根据 `ok` 判断退出。"
    if "切片不断append是如何给它分配内存的" in compact:
        return "切片不断 `append` 时，运行时会先看当前容量够不够；如果够，就直接往原底层数组后面写；如果不够，就申请更大的新数组，把旧数据拷过去，再让切片指向新数组。"
    if "map并发安全吗" in compact and "sync.map" in compact:
        return "普通 map 在并发读写下不安全，严重时甚至会触发运行时错误；`sync.Map` 则是并发安全的，内部通过读写分层和原子操作优化读多写少场景。一般业务里如果访问模式清晰，`map + mutex` 仍然是很常见的做法。"
    if "golang切片原理" in compact:
        return "Go 切片本质上是一个描述符，里面包含指向底层数组的指针、长度和容量。多个切片可能共享同一段底层数组，所以修改元素时可能互相影响；只有扩容之后，才会重新分配新的底层数组。"
    if "const和constrxpr" in compact or "constexpr" in compact:
        return "`const` 表示只读，但值不一定要求编译期可确定；`constexpr` 则要求表达式在编译期就能求值，所以更适合常量表达式、数组长度和模板参数这类场景。"
    if "golang零拷贝场景" in compact:
        return "零拷贝的核心是减少用户态和内核态之间不必要的数据复制。常见场景包括文件传输、网络发送、大文件下载和高吞吐服务端转发，常用手段有 `sendfile`、`mmap` 和 DMA 协同。"
    if "爬虫反复爬取冷门数据造成热数据在缓存中剔除" in compact:
        return "这类问题本质上是缓存污染。常见解决办法是把热点数据和冷数据分层缓存、给冷门访问加频次阈值、对异常访问做限流，还可以把热点 key 固定在更高优先级缓存里，避免被冷数据挤掉。"
    if "怎么用chann来通信" in compact or "6个channel通信的典型案例" in compact:
        return "channel 最基础的用法就是一个协程发送、另一个协程接收；再往上可以扩展成生产者消费者、任务分发、结果汇总、超时控制、广播通知和顺序编排等典型并发场景。核心还是围绕“传值 + 同步”这两个能力展开。"
    if "异步日志中双缓冲区设计" in compact:
        return "双缓冲区设计的核心是让一个缓冲区负责接收新日志，另一个缓冲区负责后台刷盘。当前缓冲区写满后，两个缓冲区快速交换角色，这样前台线程不用频繁等待磁盘 IO，日志吞吐会更稳定。"
    if "微信pc端和微信端扫码登录的实现流程" in compact:
        return "扫码登录通常是先给 PC 端生成一个临时二维码标识，手机端扫码后再登录确认，服务端收到确认后把这个临时标识和用户身份绑定，最后 PC 端再通过轮询或长连接拿到登录成功结果。"
    if "深拷贝和浅拷贝的区别" in compact:
        return "浅拷贝通常只复制外层对象本身，内部引用的数据仍然共享；深拷贝则会把引用到的底层数据也一起复制出来，得到完全独立的一份对象。是否需要深拷贝，关键看你是否希望修改副本时影响原对象。"
    if "内联函数定义与宏定义的区别" in compact:
        return "内联函数本质上还是函数，会做类型检查，也遵守作用域和语义规则，只是编译器可能把调用展开；宏只是预处理阶段的文本替换，没有类型检查，写得不严谨时更容易出错。现代 C++ 一般更推荐优先用内联函数。"
    if "对cdn业务的了解" in compact:
        return "CDN 的核心作用是把静态资源缓存到离用户更近的边缘节点，这样请求可以就近命中，减少回源延迟和源站压力。它通常最适合图片、视频、JS/CSS 和下载资源这类高频静态内容。"
    if "手撕多线程reactor" in compact:
        return "多线程 Reactor 一般会把事件监听和业务处理拆开：少量线程负责 `epoll` 等待事件，拿到就绪连接后再把具体读写或业务任务分发给工作线程池。这样既能减少阻塞，也能提高高并发场景下的吞吐。"
    if "手撕string" in compact:
        return "手写 `string` 时，最核心的是把资源管理做好，至少要实现构造、析构、拷贝构造和拷贝赋值，并保证深拷贝。进一步还要考虑自赋值保护、异常安全和移动语义。"
    if "了解写时复制技术吗" in compact:
        return "写时复制的意思是复制动作先不真正发生，而是让多方先共享同一份内存，只有其中一方真的要写入时，才复制出新的页面。`fork` 之后父子进程就是靠这种机制减少内存复制开销的。"
    if "设计微信的海量数据存储系统" in compact:
        return "设计海量数据存储系统时，核心是先按冷热和业务类型分层，再通过分库分表、缓存、消息队列和对象存储把压力拆散。热数据走高性能存储和缓存，冷数据异步归档，这样才能同时兼顾吞吐、成本和可扩展性。"
    if "golang协程调度" in compact and "线程上下文切换" in compact:
        return "Go 协程调度依赖 G、M、P 三者协作：G 是协程，M 是内核线程，P 是调度上下文。真正一定会发生线程上下文切换的典型场景通常是阻塞系统调用、线程被抢占、线程主动让出 CPU，或者协程被切到别的 M 上执行。"
    if "c++pimpl" in compact:
        return "Pimpl 的核心是把类的实现细节藏到一个私有实现类指针后面。这样可以减少头文件依赖、降低重新编译成本，同时隐藏实现细节，提高 ABI 稳定性。"
    if "networkio的流程" in compact:
        return "网络 IO 的流程通常是应用先发起读写请求，内核负责协议栈和网卡交互，数据准备好之后再通知应用处理。Reactor 模式就是把“监听事件”和“处理事件”拆开，通过 IO 多路复用统一感知连接是否就绪。"
    if "微服务注册与发现以及健康检查" in compact:
        return "微服务注册与发现的核心是让服务实例上线后自动登记地址、下线或异常时及时摘除；健康检查则负责持续判断实例当前是否还能正常提供服务。这样消费者就不用手工维护地址列表。"
    if "手撕ringbuffer" in compact or "ringbuffer" in compact:
        return "RingBuffer 本质上是一个循环数组，通常要维护头指针、尾指针以及当前空满状态。写入时尾指针前进，读取时头指针前进，到数组末尾后再回到起点，所以它特别适合固定容量的高频读写场景。"
    if "默认拷贝构造函数" in compact:
        return "如果类里没有自己定义拷贝构造函数，编译器通常会隐式生成一个默认拷贝构造函数。这个默认版本一般执行逐成员拷贝，也就是浅拷贝；如果类内部持有堆资源，往往就需要自己实现深拷贝逻辑。"
    if "手撕std::vector" in compact or "手撕vector" in compact:
        return "手写 `vector` 的关键是自己维护指针、大小和容量三个状态，并在容量不够时重新申请更大的连续内存，再把旧元素拷贝或移动过去。答这题时最好顺手补一下扩容、析构、拷贝控制和迭代器失效。"
    if "为什么栈的分配速度比堆快" in compact:
        return "栈分配更快，主要是因为它通常只需要移动栈顶指针，不需要复杂的查找和管理；堆分配则要通过分配器去找合适内存块，还可能涉及碎片整理和锁竞争，所以开销通常更高。"
    if "c++11用过哪些特性" in compact:
        return "C++11 常见特性可以答右值引用、移动语义、`auto`、`nullptr`、`lambda`、智能指针、范围 for、线程库以及 `override/final`。面试里更重要的是能结合项目讲清你具体怎么用过。"
    if "select、poll、epoll的区别" in compact:
        return "`select` 和 `poll` 都需要每次遍历全部 fd，区别主要在于接口形式不同；`epoll` 则把 fd 集合和就绪通知交给内核维护，只在真正有事件发生时返回，所以在高并发场景下通常效率更高。"
    if "unique_ptr是怎么实现的" in compact and "删除器" in compact:
        return "`unique_ptr` 的实现核心是独占所有权，所以通常只保存一个裸指针并在析构时释放，同时禁用拷贝、只允许移动；`shared_ptr` 则需要额外维护引用计数控制块。删除器设计上的差异在于：`unique_ptr` 的删除器是类型的一部分，零成本但类型会变；`shared_ptr` 的删除器通常放在控制块里，灵活性更高。"
    if "std::sort使用了哪种排序算法" in compact:
        return "`std::sort` 常见实现使用的是 Introsort，也就是快速排序、堆排序和插入排序的组合。平时主要走快排，递归太深时切到堆排，小区间再退化成插排，从而兼顾平均性能和最坏情况。"
    if "shared_ptr底层实现" in compact:
        return "`shared_ptr` 底层通常由“对象指针 + 控制块”组成，控制块里会维护强引用计数、弱引用计数和删除器信息。每拷贝一次 `shared_ptr`，强引用计数就加一；减到零时才真正释放对象。"
    if "goroutine的使用场景" in compact:
        return "goroutine 最适合用在大量轻量并发任务上，比如网络请求、消息处理、异步任务和并发流水线。它比直接开线程更轻，调度成本也更低，但前提是要把生命周期和并发控制处理好。"
    if "select、poll、epoll的区别" in compact:
        return "`select` 和 `poll` 都需要每次遍历全部 fd，区别主要在于接口形式不同；`epoll` 则把 fd 集合和就绪通知交给内核维护，只在真正有事件发生时返回，所以在高并发场景下通常效率更高。"
    if "const和constrxpr" in compact or "constexpr" in compact:
        return "`const` 表示只读，但值不一定要求编译期可确定；`constexpr` 则要求表达式在编译期就能求值，所以更适合常量表达式、数组长度和模板参数这类场景。"
    if "golang零拷贝场景" in compact:
        return "零拷贝的核心是减少用户态和内核态之间不必要的数据复制。常见场景包括文件传输、网络发送、大文件下载和高吞吐服务端转发，常用手段有 `sendfile`、`mmap` 和 DMA 协同。"
    if "共享内存的用法以及使用场景" in compact:
        return "共享内存的核心是让多个进程映射到同一块物理内存区域，从而避免重复拷贝、直接交换数据。它非常适合高吞吐、低延迟的进程间通信场景，但必须额外配合同步机制保证并发安全。"
    if "生产者、消费者用有缓存channel通信场景" in compact:
        return "这种场景里，最关键的是让生产者和消费者都有明确的退出条件。常见做法是用 `context` 传递取消信号，或者在合适时机关闭 channel，再让接收方根据 `ok` 判断退出。"
    if "微信pc端和微信端扫码登录的实现流程" in compact:
        return "扫码登录通常是先给 PC 端生成一个临时二维码标识，手机端扫码后再登录确认，服务端收到确认后把这个临时标识和用户身份绑定，最后 PC 端再通过轮询或长连接拿到登录成功结果。"
    if "深拷贝和浅拷贝的区别" in compact:
        return "浅拷贝通常只复制外层对象本身，内部引用的数据仍然共享；深拷贝则会把引用到的底层数据也一起复制出来，得到完全独立的一份对象。是否需要深拷贝，关键看你是否希望修改副本时影响原对象。"
    if "内联函数定义与宏定义的区别" in compact:
        return "内联函数本质上还是函数，会做类型检查，也遵守作用域和语义规则，只是编译器可能把调用展开；宏只是预处理阶段的文本替换，没有类型检查，写得不严谨时更容易出错。现代 C++ 一般更推荐优先用内联函数。"
    if "redis缓存和本地缓存该如何取舍" in compact:
        return "本地缓存访问速度最快，适合单机热点数据，但实例之间不共享，更新一致性更难控制；Redis 是集中式缓存，便于多实例共享和统一失效，但多了一次网络访问。实际系统里常常会把本地缓存和 Redis 组合使用。"
    if "缓存数据量很大" in compact and "放不下" in compact:
        return "如果缓存数据量已经大到单机内存放不下，常见做法有分片缓存、冷热分层、只缓存热点数据，或者把部分数据下沉到本地缓存和数据库联合读取。核心思路是不要试图把所有数据都塞进同一层缓存里。"
    if "文件服务器如何选型" in compact:
        return "文件服务器选型核心要看文件规模、访问模式、吞吐要求和一致性要求。小规模场景可以直接用本地磁盘或 NFS；如果文件量大、并发高、还需要高可用，通常会考虑对象存储、分布式文件系统或 CDN 配合缓存方案。"
    if "channel在项目中的4种典型应用" in compact:
        return "channel 在项目里最常见的几个用途是：做协程间数据传递、做任务或消息队列、做并发同步通知，以及做超时控制或取消信号传递。它最大的优势是把“传值 + 同步”统一到了一个语义里。"
    if "gmp模型" in compact and "workstealing" in compact:
        return "Work Stealing 的核心是某个 P 的本地运行队列空了之后，会去其他 P 的本地队列里偷一部分可运行的 G 过来执行。这样做是为了让负载更均衡，避免某些线程空转、某些线程过忙。"
    if "restful风格api设计规范" in compact:
        return "RESTful API 设计通常强调资源化命名、统一用 HTTP 动词表达操作、状态码语义清晰，以及接口尽量无状态。简单说，URL 表示资源，GET/POST/PUT/DELETE 表示动作。"
    if "数据库的事务是什么" in compact and "持久性的要求" in compact:
        return "事务本质上是一组要么全部成功、要么全部失败的操作，它靠 ACID 四个特性来保证正确性。至于持久性，MySQL 主要通过 redo log、刷盘策略和崩溃恢复机制来保证事务提交后的结果不会轻易丢失。"
    if "100w粉丝如何存储" in compact:
        return "粉丝量特别大时，通常不会把所有关系都堆在一张表里，而是会做分库分表、冷热分层和异步推送。Redis 更适合承接热点粉丝集合和在线推送队列，数据库则负责做持久化存储和最终一致。"
    if "长链和短链的相互转换" in compact:
        return "长链转短链的核心是给原始 URL 生成一个唯一短码，并把短码和原链接映射存下来；短链访问时，再根据短码查出原始链接并做重定向。重点在唯一性、查找效率和防刷控制。"
    if "goroutine怎么做同步控制" in compact:
        return "goroutine 做同步控制，最常见的方法有 `Mutex`、`RWMutex`、`WaitGroup`、channel 和 `context`。锁更适合互斥共享资源，WaitGroup 适合等待结束，channel 和 context 更适合做协同通知与退出控制。"
    if "如何获取goroutine里面的一个函数执行的返回值" in compact:
        return "想拿到 goroutine 里函数的返回值，最常见的方式是把结果写进 channel，然后由外部协程从 channel 里取出来。这样既能拿到值，也能顺带完成协程间同步。"
    if "如何在defer中修改方法返回值" in compact:
        return "想在 `defer` 里修改返回值，前提是函数使用了命名返回值。因为命名返回值在函数返回前仍然是可访问变量，所以 `defer` 执行时可以直接修改它，最终返回给调用方的就是修改后的值。"
    return None


def answer_to_sentence(answer: str) -> str:
    text = answer.rstrip("。")
    text = text.replace("回答时按", "")
    text = text.replace("回答时先", "")
    text = text.replace("回答时把", "")
    text = text.replace("回答时", "")
    text = re.sub(r"^(先说明|先解释|先定义|先交代|先从|先用|先把|先说|先讲)", "", text)
    text = text.replace("再讲", "，再讲")
    text = text.replace("再解释", "，再解释")
    text = text.replace("再补", "，再补")
    text = text.replace("最后补充", "，最后补充")
    text = text.replace("最后补", "，最后补充")
    text = text.replace("最后用", "，最后用")
    text = text.replace("最后结合", "，最后结合")
    text = text.replace("最后按", "，最后按")
    text = re.sub(r"，{2,}", "，", text)
    text = text.replace("；，", "；")
    text = text.strip("，；")
    return text


def generic_category_answer(category: str) -> str:
    mapping = {
        "C++/底层": "核心在语言语义、对象模型和资源管理机制上，需要把底层行为、生命周期以及常见风险一起说清。",
        "Go/服务端": "核心在 runtime 调度和并发语义上，至少要把 G、M、P 的角色、阻塞唤醒过程以及常见并发原语的行为讲清。",
        "Java/Spring": "核心在概念、实现机制和工程使用场景上，尤其要把生命周期、并发安全和框架扩展点讲清。",
        "数据库/缓存": "核心在数据如何组织、如何访问以及如何保证一致性上，需要把底层结构、失效场景和高并发取舍一起说明白。",
        "网络/传输": "核心在协议流程、状态变化和业务场景取舍上，关键报文、状态机和异常场景都要交代清楚。",
        "OS/并发": "核心在资源、调度和并发行为本身上，要把运行过程、同步机制和排障方法一起讲清。",
        "系统设计/场景": "核心在方案拆解、一致性和异常处理上，需要把链路、组件职责以及兜底策略交代清楚。",
        "算法/数据结构": "核心在数据结构选择、关键步骤、复杂度和边界条件上，不能只停留在思路层面。",
        "前端/浏览器": "核心在浏览器机制和工程行为本身上，概念、运行流程和性能影响都要讲清。",
        "AI/工程化": "核心在模型链路和工程落地上，输入输出、运行流程以及性能约束都要说明白。",
        "综合": "核心是把概念定义、原理、使用场景和边界条件完整讲清。",
    }
    return mapping.get(category, "核心是把概念定义、原理、使用场景和边界条件完整讲清。")


def direct_answer_fallback(question: Question, core: str, answer: str, follow: str) -> str:
    specific = direct_answer_specific(question)
    if specific:
        return specific

    sentence = answer_to_sentence(answer)
    clean_title = question.title.replace("？", "").replace("?", "")
    meta_markers = ("先给结论", "拆原理", "补充场景", "这题通常在看", "具体可以概括", "更具体地说", "主要可以从", "通常做法是")

    if not sentence:
        return generic_category_answer(question.category)

    if core.startswith("这题通常在看") or any(marker in sentence for marker in meta_markers):
        return generic_category_answer(question.category)

    if any(keyword in clean_title for keyword in ["区别", "对比", "vs", "VS"]):
        return f"{core.rstrip('。')}。区别主要在于：{sentence}。"
    if any(keyword in clean_title for keyword in ["为什么"]):
        return f"{core.rstrip('。')}。原因主要有这几层：{sentence}。"
    if any(keyword in clean_title for keyword in ["如何", "怎么", "实现", "排查", "设计", "方案"]):
        return f"{sentence}。"
    if any(keyword in clean_title for keyword in ["什么是", "是什么", "原理", "作用", "含义", "了解"]):
        return f"{core.rstrip('。')}。{sentence}。"

    return f"{core.rstrip('。')}。{sentence}。"


def explain_question(question: Question) -> list[str]:
    core, answer, follow = specific_explanation(question.title, question.body, question.category)
    direct_answer = direct_answer_from_body(question.body) or direct_answer_fallback(question, core, answer, follow)
    return [
        f"考点：{core}",
        f"怎么讲：{answer}",
        f"答案：{direct_answer}",
        f"常见追问：{follow}",
    ]


def parse_video_questions(text: str) -> list[Question]:
    pattern = re.compile(r"^####\s*\d+\.\s*\[(.+?)\]\((.+?)\)", re.MULTILINE)
    questions: list[Question] = []
    for match in pattern.finditer(text):
        title = clean_line(match.group(1))
        url = clean_line(match.group(2))
        questions.append(Question(title=title, url=url))
    return questions


def parse_text_questions(text: str) -> list[Question]:
    matches = list(re.finditer(r"^##\s*\d+\.\s*(.+)$", text, re.MULTILINE))
    questions: list[Question] = []
    for index, match in enumerate(matches):
        title = clean_line(match.group(1))
        start = match.end()
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        body = text[start:end].strip()
        questions.append(Question(title=title, body=body or None))
    return questions


def list_sources() -> list[SourceArticle]:
    sources: list[SourceArticle] = []
    for entry in SOURCE_DIR.iterdir():
        if not entry.is_dir() or entry.name.startswith(".") or entry.name in GENERIC_FOLDERS:
            continue
        readme_path = entry / "readme.md"
        if not readme_path.exists():
            continue
        if entry.name.endswith(VIDEO_SUFFIX):
            base_name = entry.name[: -len(VIDEO_SUFFIX)]
            source_type = "视频讲解版"
        else:
            base_name = entry.name
            source_type = "文字讲解版"
        display_name = DISPLAY_NAME_MAP.get(base_name, base_name)
        sources.append(
            SourceArticle(
                folder_name=entry.name,
                display_name=display_name,
                source_type=source_type,
                readme_path=readme_path,
            )
        )

    priority_map = {name: index for index, name in enumerate(PRIORITY_ORDER)}
    sources.sort(
        key=lambda item: (
            priority_map.get(item.display_name, 999),
            item.display_name,
            0 if item.source_type == "文字讲解版" else 1,
            item.folder_name,
        )
    )
    return sources


def load_questions(article: SourceArticle) -> None:
    text = article.readme_path.read_text(encoding="utf-8")
    if article.source_type == "视频讲解版":
        article.questions = parse_video_questions(text)
    else:
        article.questions = parse_text_questions(text)
    for question in article.questions:
        question.category = classify_question(question.title, question.body)
        article.category_counter[question.category] += 1


def top_categories(article: SourceArticle, limit: int = 3) -> list[str]:
    if not article.category_counter:
        return ["综合"]
    ranked = sorted(
        article.category_counter.items(),
        key=lambda item: (-item[1], item[0]),
    )
    return [name for name, _ in ranked[:limit]]


def category_tags(article: SourceArticle, limit: int = 3) -> list[str]:
    return [CATEGORY_TAGS.get(category, category) for category in top_categories(article, limit)]


def article_title(article: SourceArticle) -> str:
    return f"{article.display_name}2025校招面试真题"


def write_article(article: SourceArticle, index: int) -> None:
    PUBLISHED_DIR.mkdir(parents=True, exist_ok=True)
    IMAGE_DIR.mkdir(parents=True, exist_ok=True)

    slug = safe_name(f"{index:02d}-{article.display_name}-{article.source_type}")
    article.cover_dir = IMAGE_DIR / slug
    article.cover_dir.mkdir(parents=True, exist_ok=True)
    title_slug = safe_name(article_title(article))
    article.article_path = PUBLISHED_DIR / f"{index:02d}-{title_slug}.md"

    lines = [
        f"# {article_title(article)}",
        "",
    ]

    for idx, question in enumerate(article.questions, start=1):
        if question.url:
            lines.append(f"## {idx}. [{question.title}]({question.url})")
        else:
            lines.append(f"## {idx}. {question.title}")
        lines.append("")
        for bullet in explain_question(question):
            lines.append(f"- {bullet}")
        lines.append("")

    article.article_path.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


def font(size: int, *, bold: bool = False, mono: bool = False) -> ImageFont.FreeTypeFont:
    if mono:
        return ImageFont.truetype(FONT_MONO, size)
    return ImageFont.truetype(FONT_BOLD if bold else FONT_REGULAR, size)


def measure(draw: ImageDraw.ImageDraw, text: str, fnt: ImageFont.FreeTypeFont) -> tuple[int, int]:
    box = draw.textbbox((0, 0), text, font=fnt)
    return box[2] - box[0], box[3] - box[1]


def wrap_text(draw: ImageDraw.ImageDraw, text: str, max_width: int, size: int, *, bold: bool = False) -> tuple[list[str], ImageFont.FreeTypeFont]:
    current = size
    while current >= 22:
        fnt = font(current, bold=bold)
        lines: list[str] = []
        buffer = ""
        for char in text:
            trial = buffer + char
            if measure(draw, trial, fnt)[0] <= max_width:
                buffer = trial
            else:
                if buffer:
                    lines.append(buffer)
                buffer = char
        if buffer:
            lines.append(buffer)
        if all(measure(draw, line, fnt)[0] <= max_width for line in lines):
            return lines, fnt
        current -= 2
    return [text], font(22, bold=bold)


def hex_to_rgb(value: str) -> tuple[int, int, int]:
    value = value.lstrip("#")
    return tuple(int(value[index : index + 2], 16) for index in (0, 2, 4))


def pick_theme(display_name: str) -> tuple[str, str, str]:
    if display_name in THEME_OVERRIDES:
        return THEME_OVERRIDES[display_name]
    digest = hashlib.md5(display_name.encode("utf-8")).hexdigest()
    return FALLBACK_THEMES[int(digest[:2], 16) % len(FALLBACK_THEMES)]


def draw_background(base: Image.Image, primary: str, accent: str, dark: str, seed: int) -> None:
    draw = ImageDraw.Draw(base, "RGBA")
    p = hex_to_rgb(primary)
    a = hex_to_rgb(accent)
    d = hex_to_rgb(dark)
    for y in range(HEIGHT):
        mix = y / HEIGHT
        row = tuple(int(d[i] * (1 - mix) + p[i] * mix * 0.55 + a[i] * 0.18) for i in range(3))
        draw.line((0, y, WIDTH, y), fill=(*row, 255))

    glow = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    glow_draw = ImageDraw.Draw(glow, "RGBA")
    for index in range(14):
        angle = (seed + index * 29) / 13
        x = 90 + (index * 79) % (WIDTH - 180)
        y = 60 + int((math.sin(angle) + 1) * 200)
        radius = 60 + (index * 9) % 70
        fill = primary if index % 2 == 0 else accent
        glow_draw.ellipse((x - radius, y - radius, x + radius, y + radius), fill=(*hex_to_rgb(fill), 34))
    glow = glow.filter(ImageFilter.GaussianBlur(34))
    base.alpha_composite(glow)

    for x in range(0, WIDTH, 72):
        draw.line((x, 0, x, HEIGHT), fill=(255, 255, 255, 13), width=1)
    for y in range(0, HEIGHT, 72):
        draw.line((0, y, WIDTH, y), fill=(255, 255, 255, 11), width=1)


def draw_cover(article: SourceArticle, index: int) -> None:
    assert article.cover_dir is not None
    primary, accent, dark = pick_theme(article.display_name)
    image = Image.new("RGBA", (WIDTH, HEIGHT), hex_to_rgb(dark) + (255,))
    draw_background(image, primary, accent, dark, index + len(article.questions))
    draw = ImageDraw.Draw(image, "RGBA")

    draw.rounded_rectangle((72, 58, 260, 106), radius=20, fill=(255, 255, 255, 40), outline=(255, 255, 255, 70), width=2)
    draw.text((95, 72), "2025校招面试题", font=font(24, bold=True), fill=(255, 255, 255, 240))

    title_lines, title_font = wrap_text(draw, article.display_name, 520, 68, bold=True)
    y_cursor = 150
    for line in title_lines[:2]:
        draw.text((76, y_cursor), line, font=title_font, fill=(255, 255, 255, 252))
        y_cursor += 78

    draw.rounded_rectangle((78, y_cursor + 8, 274, y_cursor + 56), radius=18, fill=(*hex_to_rgb(accent), 58), outline=(255, 255, 255, 70), width=2)
    draw.text((101, y_cursor + 21), article.source_type, font=font(24, bold=True), fill=(255, 255, 255, 240))

    subtitle = "每个 readme 单独成文，只保留题目和对应讲解"
    subtitle_lines, subtitle_font = wrap_text(draw, subtitle, 560, 30)
    sub_y = y_cursor + 88
    for line in subtitle_lines[:3]:
        draw.text((80, sub_y), line, font=subtitle_font, fill=(237, 244, 248, 212))
        sub_y += 40

    pill_x = 82
    pill_y = 510
    for tag in category_tags(article):
        pill_font = font(22, bold=True)
        text_w, text_h = measure(draw, tag, pill_font)
        box = (pill_x, pill_y, pill_x + text_w + 32, pill_y + text_h + 22)
        draw.rounded_rectangle(box, radius=18, fill=(9, 17, 32, 128), outline=(255, 255, 255, 62), width=2)
        draw.text((pill_x + 16, pill_y + 10), tag, font=pill_font, fill=(255, 255, 255, 238))
        pill_x = box[2] + 14

    stats_box = (78, 576, 620, 624)
    draw.rounded_rectangle(stats_box, radius=18, fill=(8, 15, 28, 138), outline=(255, 255, 255, 48), width=2)
    stat_text = f"题目数 {len(article.questions)}  ·  编号 {index:02d}  ·  {article.source_type}"
    draw.text((102, 590), stat_text, font=font(22), fill=(238, 245, 248, 232))

    panel = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    panel_draw = ImageDraw.Draw(panel, "RGBA")
    panel_draw.rounded_rectangle((736, 92, 1126, 588), radius=28, fill=(7, 16, 32, 110), outline=(255, 255, 255, 38), width=2)
    panel_draw.text((770, 122), "QUESTION FLOW", font=font(18, mono=True), fill=(226, 239, 247, 190))
    question_preview = article.questions[:6]
    preview_y = 170
    for idx, question in enumerate(question_preview, start=1):
        preview_text = re.sub(r"[?？]$", "", question.title)
        preview_text = preview_text[:19] + ("..." if len(preview_text) > 19 else "")
        panel_draw.text((770, preview_y), f"{idx:02d}  {preview_text}", font=font(21), fill=(255, 255, 255, 228))
        panel_draw.line((770, preview_y + 32, 1085, preview_y + 32), fill=(255, 255, 255, 28), width=2)
        preview_y += 63
    panel = panel.filter(ImageFilter.GaussianBlur(0.35))
    image.alpha_composite(panel)

    image.save(article.cover_dir / "01-封面图.png")


def write_brief(articles: list[SourceArticle]) -> None:
    BRIEF_PATH.parent.mkdir(parents=True, exist_ok=True)
    text = f"""# 2025校招面试题按来源拆分 brief

## 调整后的交付口径

1. 不再按公司合并来源
2. 每个来源目录下的 `readme.md` 单独成文
3. 正文只保留题目与对应讲解

## 这次的拆分方式

- `腾讯/readme.md` 单独一篇
- `腾讯面试题视频讲解/readme.md` 再单独一篇
- 其他公司同理

## 输出位置

- 文章：`mp-wechat/_published/2026-04-25-{SERIES_NAME}/`
- 封面图：`mp-wechat/images/{SERIES_NAME}/`
- 来源清单：`mp-wechat/_knowledge_base/2026-04-25-2025校招面试题按来源拆分-来源清单.md`

## 本次统计

- 文章数：{len(articles)}
- 统计口径：仅保留公司/来源目录，排除通用题库和非公司目录

## 正文要求

- 题目必须来自对应 `readme.md`
- 每道题下面补一段简明讲解
- 不合并别的目录，不再做公司总论式汇总
"""
    BRIEF_PATH.write_text(text.rstrip() + "\n", encoding="utf-8")


def write_knowledge_base(articles: list[SourceArticle]) -> None:
    KB_PATH.parent.mkdir(parents=True, exist_ok=True)
    rows = []
    for article in articles:
        rows.append(
            f"| {article.folder_name} | {article.display_name} | {article.source_type} | {len(article.questions)} | {article.readme_path.relative_to(ROOT).as_posix()} |"
        )
    text = f"""# 2025校招面试题按来源拆分-来源清单

> 生成时间：2026-04-25

## 统计规则

- 一个目录下一个 `readme.md`，就生成一篇文章
- 同公司出现在多个目录时，不合并，分别成文
- 已排除 `LeetCode经典`、`技术分享`、`简历修改`、`面经` 等非公司型目录

## 来源清单

| 目录名 | 展示名 | 类型 | 题目数 | 来源路径 |
| --- | --- | --- | ---: | --- |
{chr(10).join(rows)}
"""
    KB_PATH.write_text(text.rstrip() + "\n", encoding="utf-8")


def write_index(articles: list[SourceArticle]) -> None:
    PUBLISHED_DIR.mkdir(parents=True, exist_ok=True)
    lines = [
        f"# {SERIES_NAME}",
        "",
        "> 生成时间：2026-04-25",
        "> 每个来源目录单独成文，正文只保留题目与讲解。",
        "",
    ]
    for article in articles:
        assert article.article_path is not None
        assert article.cover_dir is not None
        article_name = article.article_path.name
        cover_rel = f"../../images/{SERIES_NAME}/{article.cover_dir.name}/01-封面图.png"
        lines.append(f"- [{article_name}]({article_name})｜封面：[{article.folder_name}]({cover_rel})")
    (PUBLISHED_DIR / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    articles = list_sources()
    for article in articles:
        load_questions(article)

    PUBLISHED_DIR.mkdir(parents=True, exist_ok=True)
    for old_file in PUBLISHED_DIR.glob("*.md"):
        old_file.unlink()

    write_brief(articles)
    write_knowledge_base(articles)
    for index, article in enumerate(articles, start=1):
        write_article(article, index)
        draw_cover(article, index)
    write_index(articles)
    print(f"Generated {len(articles)} source-based articles into {PUBLISHED_DIR}")


if __name__ == "__main__":
    main()
