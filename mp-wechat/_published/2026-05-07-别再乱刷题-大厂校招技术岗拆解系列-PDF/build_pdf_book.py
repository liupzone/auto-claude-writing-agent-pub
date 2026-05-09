#!/usr/bin/env python3
from __future__ import annotations

import html
import re
from dataclasses import dataclass
from pathlib import Path

import markdown
from weasyprint import HTML


BOOK_TITLE = "别再乱刷题：大厂校招技术岗拆解系列"
BOOK_DATE = "2026-05-07"
BOOK_VERSION = "v2.0"
AUTHOR_NAME = "CS攻城狮"
AUTHOR_DESC = "长期整理校招技术岗、技术栈拆解、面经复盘与岗位判断内容。"
COPYRIGHT_TEXT = "本书内容基于公开资料整理与作者归纳，仅供学习交流，不构成任何招聘承诺或官方岗位解释。"

BOOK_DIR = Path(__file__).resolve().parent
MP_WECHAT_DIR = BOOK_DIR.parent.parent
SERIES_DIR = MP_WECHAT_DIR / "_published" / "2026-05-07-大厂校招技术栈公司拆分系列"
SOURCE_DRAFT_DIR = MP_WECHAT_DIR / "_drafts" / "2026-05-01-大厂校招技术栈公司拆分"
BOOK_COVERS = {
    "full": BOOK_DIR / "00-总合集-封面图.png",
    "internet": BOOK_DIR / "01-互联网篇-封面图.png",
    "terminal": BOOK_DIR / "02-终端篇-封面图.png",
    "auto_robot": BOOK_DIR / "03-自动驾驶机器人篇-封面图.png",
}

INTRO_FILE = SOURCE_DRAFT_DIR / "10-总览-为什么同样叫技术岗不同公司考法完全不一样-draft-v1.md"
HORIZONTAL_MAP = {
    "backend": SERIES_DIR / "08-后端方向跨公司对比-final.md",
    "client": SERIES_DIR / "09-客户端方向跨公司对比-final.md",
    "cpp_system": SERIES_DIR / "10-C++系统方向跨公司对比-final.md",
}

INTERNET_COMPANIES = [
    "腾讯", "阿里", "字节", "百度", "京东", "快手", "拼多多", "蚂蚁", "携程", "小红书", "B站", "滴滴", "美团",
]
TERMINAL_COMPANIES = [
    "华为", "小米", "OPPO", "vivo", "科大讯飞", "微软", "米哈游",
]
AUTO_ROBOT_COMPANIES = [
    "地平线", "Momenta", "小鹏", "理想", "文远知行", "大疆", "宇树", "优必选", "追觅科技",
]


@dataclass
class CompanyBundle:
    order: int
    label: str
    dir_path: Path
    articles: list[Path]


@dataclass
class BookSpec:
    key: str
    title: str
    subtitle: str
    description: str
    company_labels: list[str]
    horizontal_keys: list[str]


BOOK_SPECS = [
    BookSpec(
        key="full",
        title=BOOK_TITLE,
        subtitle="29家公司 × 3篇横向对比，帮你先分线，再刷题，再投递",
        description="完整收录公司拆解、横向对比与总论篇，适合作为总导航与全量参考书。",
        company_labels=INTERNET_COMPANIES + TERMINAL_COMPANIES + AUTO_ROBOT_COMPANIES,
        horizontal_keys=["backend", "client", "cpp_system"],
    ),
    BookSpec(
        key="internet",
        title="别再乱刷题：大厂校招技术岗拆解系列·互联网篇",
        subtitle="互联网平台、交易、电商、内容公司到底该怎么分线准备",
        description="面向互联网平台、交易、电商和内容公司，重点解决后端、数据、前端、推荐和交易系统的差异。",
        company_labels=INTERNET_COMPANIES,
        horizontal_keys=["backend"],
    ),
    BookSpec(
        key="terminal",
        title="别再乱刷题：大厂校招技术岗拆解系列·终端篇",
        subtitle="终端、系统、平台工程、影像和端侧 AI 的准备方法",
        description="面向终端厂、平台工程和消费电子技术岗，重点覆盖客户端、嵌入式、BSP、影像、端侧 AI 等方向。",
        company_labels=TERMINAL_COMPANIES,
        horizontal_keys=["client", "cpp_system"],
    ),
    BookSpec(
        key="auto_robot",
        title="别再乱刷题：大厂校招技术岗拆解系列·自动驾驶机器人篇",
        subtitle="自动驾驶、机器人、飞控、具身智能岗位到底考什么",
        description="面向自动驾驶和机器人公司，重点覆盖 C++ 系统、感知、规划控制、平台工程和多模态方向。",
        company_labels=AUTO_ROBOT_COMPANIES,
        horizontal_keys=["cpp_system"],
    ),
]


OUTPUTS = {
    "full": {
        "front_matter": BOOK_DIR / "00-封面与目录.md",
        "md": BOOK_DIR / "别再乱刷题-大厂校招技术岗拆解系列-全文.md",
        "html": BOOK_DIR / "别再乱刷题-大厂校招技术岗拆解系列-全文.html",
        "pdf": BOOK_DIR / "别再乱刷题-大厂校招技术岗拆解系列.pdf",
    },
    "internet": {
        "front_matter": BOOK_DIR / "01-互联网篇-封面与目录.md",
        "md": BOOK_DIR / "别再乱刷题-互联网篇-全文.md",
        "html": BOOK_DIR / "别再乱刷题-互联网篇-全文.html",
        "pdf": BOOK_DIR / "别再乱刷题-互联网篇.pdf",
    },
    "terminal": {
        "front_matter": BOOK_DIR / "02-终端篇-封面与目录.md",
        "md": BOOK_DIR / "别再乱刷题-终端篇-全文.md",
        "html": BOOK_DIR / "别再乱刷题-终端篇-全文.html",
        "pdf": BOOK_DIR / "别再乱刷题-终端篇.pdf",
    },
    "auto_robot": {
        "front_matter": BOOK_DIR / "03-自动驾驶机器人篇-封面与目录.md",
        "md": BOOK_DIR / "别再乱刷题-自动驾驶机器人篇-全文.md",
        "html": BOOK_DIR / "别再乱刷题-自动驾驶机器人篇-全文.html",
        "pdf": BOOK_DIR / "别再乱刷题-自动驾驶机器人篇.pdf",
    },
}


CSS_STYLE = """
@page {
    size: A4;
    margin: 18mm 18mm 20mm 18mm;
    @bottom-center {
        content: counter(page);
        font-size: 10pt;
        color: #666;
    }
}

body {
    font-family: "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", "Noto Sans CJK SC", sans-serif;
    font-size: 11pt;
    line-height: 1.72;
    color: #222;
}

h1, h2, h3, h4 {
    color: #111;
    line-height: 1.35;
}

h1 {
    font-size: 24pt;
    margin-top: 0;
    padding-bottom: 8px;
    border-bottom: 2px solid #111;
    page-break-before: always;
}

h1:first-of-type {
    page-break-before: auto;
}

h2 {
    font-size: 17pt;
    margin-top: 20px;
    border-left: 5px solid #111;
    padding-left: 10px;
}

h3 {
    font-size: 13pt;
    margin-top: 16px;
}

p, li {
    orphans: 2;
    widows: 2;
}

ul, ol {
    padding-left: 24px;
}

blockquote {
    margin: 14px 0;
    padding: 10px 14px;
    color: #444;
    background: #f5f5f5;
    border-left: 4px solid #111;
}

code {
    font-family: "SFMono-Regular", "Consolas", monospace;
    font-size: 9.5pt;
    background: #f3f3f3;
    padding: 1px 4px;
    border-radius: 3px;
}

pre {
    background: #f6f6f6;
    border: 1px solid #ddd;
    padding: 12px;
    overflow-wrap: anywhere;
    white-space: pre-wrap;
    page-break-inside: avoid;
}

pre code {
    background: transparent;
    padding: 0;
}

table {
    width: 100%;
    border-collapse: collapse;
    margin: 14px 0;
    font-size: 10pt;
}

th, td {
    border: 1px solid #cfcfcf;
    padding: 8px 10px;
    vertical-align: top;
}

th {
    background: #efefef;
    font-weight: 700;
}

tr {
    page-break-inside: avoid;
}

hr {
    border: none;
    border-top: 1px solid #ddd;
    margin: 20px 0;
}

.cover-page,
.section-page,
.meta-page {
    page-break-after: always;
}

.cover-page {
    text-align: center;
    padding-top: 18mm;
}

.cover-image {
    width: 100%;
    max-width: 170mm;
    display: block;
    margin: 0 auto 18mm auto;
}

.book-title {
    font-size: 28pt;
    font-weight: 700;
    margin: 0 0 10mm 0;
    border: none;
    page-break-before: auto;
}

.book-subtitle {
    font-size: 14pt;
    color: #444;
    margin-bottom: 18mm;
}

.book-meta {
    font-size: 11pt;
    color: #666;
}

.meta-page {
    padding-top: 35mm;
}

.meta-title {
    font-size: 20pt;
    font-weight: 700;
    margin-bottom: 12mm;
}

.meta-block {
    margin-bottom: 10mm;
}

.section-page {
    display: block;
    padding-top: 55mm;
    text-align: center;
}

.section-label {
    font-size: 12pt;
    letter-spacing: 2px;
    color: #777;
    margin-bottom: 8mm;
}

.section-title {
    font-size: 26pt;
    font-weight: 700;
    margin-bottom: 8mm;
}

.section-desc {
    font-size: 12pt;
    color: #444;
    max-width: 120mm;
    margin: 0 auto;
}

.page-break {
    page-break-after: always;
}

.section-break {
    page-break-before: always;
}
"""


def numeric_prefix(path: Path) -> int:
    match = re.match(r"(\d+)-", path.name)
    return int(match.group(1)) if match else 9999


def sanitize_markdown(text: str) -> str:
    text = re.sub(r"\[(.*?)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip() + "\n"


def read_markdown(path: Path) -> str:
    return sanitize_markdown(path.read_text(encoding="utf-8"))


def discover_company_bundles() -> list[CompanyBundle]:
    bundles: list[CompanyBundle] = []
    for path in sorted(SERIES_DIR.iterdir(), key=lambda p: p.name):
        if not path.is_dir() or not re.match(r"^\d{2}-", path.name):
            continue
        order = int(path.name.split("-", 1)[0])
        label = path.name.split("-", 1)[1]
        articles = sorted([item for item in path.iterdir() if item.suffix == ".md"], key=numeric_prefix)
        overview = [item for item in articles if "公司总览" in item.name]
        others = [item for item in articles if item not in overview]
        bundles.append(CompanyBundle(order=order, label=label, dir_path=path, articles=overview + others))
    return bundles


def cover_src_for_book(spec: BookSpec) -> str:
    return BOOK_COVERS[spec.key].name


def build_copyright_page(spec: BookSpec, bundles: list[CompanyBundle]) -> str:
    return f"""<div class="meta-page">
  <div class="meta-title">版权页</div>
  <div class="meta-block"><strong>书名</strong><br>{html.escape(spec.title)}</div>
  <div class="meta-block"><strong>副标题</strong><br>{html.escape(spec.subtitle)}</div>
  <div class="meta-block"><strong>版本</strong><br>{BOOK_VERSION}</div>
  <div class="meta-block"><strong>整理时间</strong><br>{BOOK_DATE}</div>
  <div class="meta-block"><strong>收录范围</strong><br>{len(bundles)} 家公司，{len(spec.horizontal_keys)} 篇横向对比，1 篇总论</div>
  <div class="meta-block"><strong>说明</strong><br>{html.escape(COPYRIGHT_TEXT)}</div>
</div>"""


def build_author_page() -> str:
    return f"""<div class="meta-page">
  <div class="meta-title">作者页</div>
  <div class="meta-block"><strong>作者 / 整理</strong><br>{html.escape(AUTHOR_NAME)}</div>
  <div class="meta-block"><strong>简介</strong><br>{html.escape(AUTHOR_DESC)}</div>
  <div class="meta-block"><strong>内容范围</strong><br>校招技术岗、岗位技术栈拆解、公司差异判断、面经整理与备考路径设计。</div>
  <div class="meta-block"><strong>这本书适合谁</strong><br>还没定方向的同学、已经开始刷题但越刷越散的同学、以及需要按目标公司快速收束准备的人。</div>
</div>"""


def build_preface_page(spec: BookSpec, bundles: list[CompanyBundle]) -> str:
    return f"""# 前言

很多人准备校招技术岗时，最先做的动作就是刷题。

题当然要刷。

但更大的问题往往不是“刷得不够多”，而是：

**还没分清楚自己到底在准备什么岗位、什么公司、什么技术栈，就已经开始机械堆时间。**

这本《{spec.title}》想解决的，不是题单数量问题，而是准备路径问题。

你会看到：

- 同样叫后端，不同公司真正筛的人差得很远
- 同样叫客户端，终端厂、平台工程、消费电子和内容产品的要求完全不同
- 同样叫 C++ / 系统，互联网、终端、自动驾驶和机器人对底层能力的解释也不一样

所以这本分册不追求“把所有信息都塞满”，而是追求三件更重要的事：

1. 先帮你判断该准备哪条主线。
2. 再帮你看清同一主线在不同公司的差异。
3. 最后给你一个可以直接落到刷题、八股、项目表达里的收束路径。

本册共收录 **{len(bundles)} 家公司**，希望它能帮你把“乱刷题”变成“有路径地准备”。
"""


def build_section_page(label: str, title: str, desc: str) -> str:
    return f"""<div class="section-page">
  <div class="section-label">{html.escape(label)}</div>
  <div class="section-title">{html.escape(title)}</div>
  <div class="section-desc">{html.escape(desc)}</div>
</div>"""


def build_front_matter(spec: BookSpec, bundles: list[CompanyBundle]) -> str:
    company_lines = "\n".join(f"- 第 {bundle.order:02d} 家：**{bundle.label}**" for bundle in bundles)
    horizontal_lines = "\n".join(
        f"- {HORIZONTAL_MAP[key].stem.replace('-final', '').split('-', 1)[1]}" for key in spec.horizontal_keys
    )

    return f"""<div class="cover-page">
  <img class="cover-image" src="{html.escape(cover_src_for_book(spec))}" alt="{html.escape(spec.title)}">
  <div class="book-title">{html.escape(spec.title)}</div>
  <div class="book-subtitle">{html.escape(spec.subtitle)}</div>
  <div class="book-meta">整理时间：{BOOK_DATE} ｜ 版本：{BOOK_VERSION} ｜ 形态：PDF 书稿</div>
</div>

{build_copyright_page(spec, bundles)}

{build_author_page()}

{build_preface_page(spec, bundles)}

# 目录

## 这本书怎么用

{spec.description}

推荐阅读顺序：

1. 先看总论，先建立“为什么不能乱刷题”的判断。
2. 再看横向对比，先分清同一岗位在不同公司里的差异。
3. 最后看公司拆解，按公司总览 + 5 条高频技术线进入具体准备。

## 收录范围

- 公司闭环：**{len(bundles)} 家**
- 横向对比：**{len(spec.horizontal_keys)} 篇**
- 公司文章结构：**每家公司 1 篇总览 + 5 篇技术线拆解**

## 本册目录

### 第一部分：总论篇

- 为什么同样叫技术岗，不同公司考法完全不一样

### 第二部分：横向对比篇

{horizontal_lines if horizontal_lines else "- 本册不单列横向稿"}

### 第三部分：公司拆解篇

{company_lines}
"""


def bundles_for_spec(spec: BookSpec, all_bundles: list[CompanyBundle]) -> list[CompanyBundle]:
    wanted = set(spec.company_labels)
    filtered = [bundle for bundle in all_bundles if bundle.label in wanted]
    label_order = {label: idx for idx, label in enumerate(spec.company_labels)}
    return sorted(filtered, key=lambda bundle: label_order[bundle.label])


def build_book_markdown(spec: BookSpec, bundles: list[CompanyBundle]) -> str:
    parts: list[str] = []
    parts.append(build_front_matter(spec, bundles))
    parts.append("\n<div class=\"page-break\"></div>\n")
    parts.append(build_section_page("PART I", "总论篇", "先建立判断框架，先搞清楚为什么不能把所有技术岗当成一套准备法。"))
    parts.append(read_markdown(INTRO_FILE))
    if spec.horizontal_keys:
        parts.append("\n<div class=\"section-break\"></div>\n")
        parts.append(build_section_page("PART II", "横向对比篇", "把同一岗位在不同公司里的真实差异拉平看。"))
        for key in spec.horizontal_keys:
            parts.append(read_markdown(HORIZONTAL_MAP[key]))
            parts.append("\n<div class=\"page-break\"></div>\n")
    parts.append(build_section_page("PART III", "公司拆解篇", "按公司总览 + 5 条高频技术线展开，直接落到具体准备。"))
    for bundle in bundles:
        for article in bundle.articles:
            parts.append(read_markdown(article))
            parts.append("\n")
        parts.append("\n<div class=\"page-break\"></div>\n")
    return "\n".join(parts).strip() + "\n"


def convert_markdown_to_html(title: str, md_text: str) -> str:
    engine = markdown.Markdown(
        extensions=[
            "markdown.extensions.tables",
            "markdown.extensions.fenced_code",
            "markdown.extensions.codehilite",
            "markdown.extensions.toc",
            "markdown.extensions.nl2br",
        ]
    )
    html_body = engine.convert(md_text)
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{html.escape(title)}</title>
  <style>
{CSS_STYLE}
  </style>
</head>
<body>
{html_body}
</body>
</html>
"""


def build_readme() -> str:
    return f"""# {BOOK_TITLE}

本目录是《{BOOK_TITLE}》的 PDF 书稿工作区。

当前会同时产出：

- 总合集 PDF
- 互联网篇 PDF
- 终端篇 PDF
- 自动驾驶机器人篇 PDF

同时保留每本书对应的：

- 封面与目录 Markdown
- 全文 Markdown
- 全文 HTML

生成命令：

```bash
python3 build_pdf_book.py
```
"""


def write_book(spec: BookSpec, bundles: list[CompanyBundle]) -> None:
    outputs = OUTPUTS[spec.key]
    front_matter = build_front_matter(spec, bundles)
    book_markdown = build_book_markdown(spec, bundles)
    book_html = convert_markdown_to_html(spec.title, book_markdown)

    outputs["front_matter"].write_text(front_matter, encoding="utf-8")
    outputs["md"].write_text(book_markdown, encoding="utf-8")
    outputs["html"].write_text(book_html, encoding="utf-8")
    HTML(string=book_html, base_url=str(BOOK_DIR)).write_pdf(str(outputs["pdf"]))

    print(f"[{spec.key}] 封面与目录: {outputs['front_matter']}")
    print(f"[{spec.key}] 全文 Markdown: {outputs['md']}")
    print(f"[{spec.key}] 全文 HTML: {outputs['html']}")
    print(f"[{spec.key}] PDF: {outputs['pdf']}")


def write_outputs() -> None:
    all_bundles = discover_company_bundles()
    README_PATH = BOOK_DIR / "README.md"
    README_PATH.write_text(build_readme(), encoding="utf-8")

    for spec in BOOK_SPECS:
        bundles = bundles_for_spec(spec, all_bundles)
        write_book(spec, bundles)


if __name__ == "__main__":
    write_outputs()
