#!/usr/bin/env python3
"""
使用weasyprint将markdown合集转换为PDF
需要：pip install weasyprint markdown
"""

import os
import markdown
from weasyprint import HTML, CSS

INPUT_MD = "/home/lpzone/auto-claude-writing-agent-pub/mp-wechat/_drafts/大厂校招备考攻略PDF/合集-全文.md"
OUTPUT_PDF = "/home/lpzone/auto-claude-writing-agent-pub/mp-wechat/_drafts/大厂校招备考攻略PDF/大厂校招求职备考攻略-2026届.pdf"

# CSS样式（支持中文显示）
CSS_STYLE = """
@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@400;700&display=swap');

@page {
    size: A4;
    margin: 2cm 2.5cm;
    @bottom-center {
        content: counter(page) " / " counter(pages);
        font-size: 10pt;
        color: #666;
    }
}

body {
    font-family: 'Noto Sans SC', 'PingFang SC', 'Microsoft YaHei', sans-serif;
    font-size: 11pt;
    line-height: 1.6;
    color: #333;
}

h1 {
    font-size: 22pt;
    color: #1a1a2e;
    border-bottom: 3px solid #1a73e8;
    padding-bottom: 10px;
    margin-top: 40px;
    page-break-before: always;
}

h1:first-of-type {
    page-break-before: avoid;
}

h2 {
    font-size: 15pt;
    color: #16213e;
    border-left: 4px solid #1a73e8;
    padding-left: 12px;
    margin-top: 25px;
}

h3 {
    font-size: 13pt;
    color: #0f3460;
    margin-top: 18px;
}

h4 {
    font-size: 11pt;
    color: #333;
    margin-top: 12px;
}

table {
    border-collapse: collapse;
    width: 100%;
    margin: 15px 0;
    font-size: 10pt;
}

th {
    background-color: #1a73e8;
    color: white;
    padding: 8px 12px;
    text-align: left;
    font-weight: bold;
}

td {
    border: 1px solid #ddd;
    padding: 7px 12px;
}

tr:nth-child(even) {
    background-color: #f8f9fa;
}

code {
    background-color: #f4f4f4;
    padding: 2px 6px;
    border-radius: 3px;
    font-family: 'Courier New', monospace;
    font-size: 10pt;
    color: #e83e8c;
}

pre {
    background-color: #f8f8f8;
    border: 1px solid #ddd;
    border-radius: 5px;
    padding: 15px;
    overflow-x: auto;
    font-family: 'Courier New', monospace;
    font-size: 9pt;
    line-height: 1.5;
}

pre code {
    background: none;
    padding: 0;
    color: #333;
}

blockquote {
    border-left: 4px solid #1a73e8;
    margin: 15px 0;
    padding: 10px 20px;
    background-color: #f0f7ff;
    color: #555;
    font-style: italic;
}

ul, ol {
    padding-left: 25px;
    margin: 8px 0;
}

li {
    margin: 4px 0;
}

hr {
    border: none;
    border-top: 2px solid #eee;
    margin: 25px 0;
}

.page-break {
    page-break-after: always;
}

/* 封面样式 */
.cover {
    text-align: center;
    padding-top: 100px;
}

strong {
    color: #1a73e8;
}

a {
    color: #1a73e8;
    text-decoration: none;
}

/* 确保代码块不被截断 */
pre {
    page-break-inside: avoid;
}

/* 表格不被截断 */
table {
    page-break-inside: auto;
}

tr {
    page-break-inside: avoid;
    page-break-after: auto;
}
"""

def convert_md_to_pdf():
    print("=" * 60)
    print("大厂校招备考攻略 PDF 生成")
    print("=" * 60)

    # 读取markdown文件
    print(f"📖 读取markdown文件...")
    with open(INPUT_MD, 'r', encoding='utf-8') as f:
        md_content = f.read()

    # 转换为HTML
    print(f"🔄 转换为HTML...")
    md = markdown.Markdown(
        extensions=[
            'markdown.extensions.tables',
            'markdown.extensions.fenced_code',
            'markdown.extensions.codehilite',
            'markdown.extensions.toc',
            'markdown.extensions.nl2br',
        ]
    )
    html_content = md.convert(md_content)

    # 完整HTML文档
    full_html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>大厂校招求职备考攻略 2026届</title>
</head>
<body>
{html_content}
</body>
</html>"""

    # 保存HTML（调试用）
    html_output = OUTPUT_PDF.replace('.pdf', '.html')
    with open(html_output, 'w', encoding='utf-8') as f:
        f.write(full_html)
    print(f"✅ HTML已保存: {html_output}")

    # 生成PDF
    print(f"📄 生成PDF（可能需要1-3分钟）...")
    try:
        css = CSS(string=CSS_STYLE)
        html = HTML(string=full_html)
        html.write_pdf(OUTPUT_PDF, stylesheets=[css])

        size_mb = os.path.getsize(OUTPUT_PDF) / (1024 * 1024)
        print(f"✅ PDF生成成功: {OUTPUT_PDF}")
        print(f"   文件大小: {size_mb:.1f} MB")
    except Exception as e:
        print(f"❌ PDF生成失败: {e}")
        print(f"   HTML文件已保存，可手动用浏览器打印为PDF: {html_output}")

if __name__ == '__main__':
    convert_md_to_pdf()
