#!/usr/bin/env python3
"""
大厂校招备考攻略PDF编译脚本
将31家公司的markdown文件合并为一个完整的markdown文件，然后用pandoc转换为PDF
"""

import os
import subprocess
import sys

# 输入目录
INPUT_DIR = "/home/lpzone/auto-claude-writing-agent-pub/mp-wechat/_drafts/大厂校招备考攻略PDF"
# 输出文件
OUTPUT_MD = "/home/lpzone/auto-claude-writing-agent-pub/mp-wechat/_drafts/大厂校招备考攻略PDF/合集-全文.md"
OUTPUT_PDF = "/home/lpzone/auto-claude-writing-agent-pub/mp-wechat/_drafts/大厂校招备考攻略PDF/大厂校招求职备考攻略-2026届.pdf"

# 文件顺序（按编号）
FILE_ORDER = [
    "00-封面与目录.md",
    "01-腾讯-draft-v1.md",
    "02-阿里巴巴-draft-v1.md",
    "03-字节跳动-draft-v1.md",
    "04-百度-draft-v1.md",
    "05-美团-draft-v1.md",
    "06-京东-draft-v1.md",
    "07-华为-draft-v1.md",
    "08-小米-draft-v1.md",
    "09-vivo-draft-v1.md",
    "10-OPPO-draft-v1.md",
    "11-微软-draft-v1.md",
    "12-谷歌-draft-v1.md",
    "13-蚂蚁集团-draft-v1.md",
    "14-快手-draft-v1.md",
    "15-哔哩哔哩-draft-v1.md",
    "16-小红书-draft-v1.md",
    "17-滴滴-draft-v1.md",
    "18-携程-draft-v1.md",
    "19-拼多多-draft-v1.md",
    "20-科大讯飞-draft-v1.md",
    "21-米哈游-draft-v1.md",
    "22-地平线-draft-v1.md",
    "23-Momenta-draft-v1.md",
    "24-小鹏智驾-draft-v1.md",
    "25-理想汽车-draft-v1.md",
    "26-华为智能驾驶-draft-v1.md",
    "27-文远知行-draft-v1.md",
    "28-宇树科技-draft-v1.md",
    "29-优必选-draft-v1.md",
    "30-追觅科技-draft-v1.md",
    "31-大疆创新-draft-v1.md",
]

def check_files():
    """检查所有文件是否存在"""
    missing = []
    for filename in FILE_ORDER:
        filepath = os.path.join(INPUT_DIR, filename)
        if not os.path.exists(filepath):
            missing.append(filename)
    if missing:
        print(f"⚠️  以下文件缺失：")
        for f in missing:
            print(f"   - {f}")
        return False
    print(f"✅ 所有 {len(FILE_ORDER)} 个文件已准备好")
    return True

def merge_markdown():
    """合并所有markdown文件"""
    print(f"📝 合并markdown文件...")

    with open(OUTPUT_MD, 'w', encoding='utf-8') as outfile:
        for i, filename in enumerate(FILE_ORDER):
            filepath = os.path.join(INPUT_DIR, filename)

            with open(filepath, 'r', encoding='utf-8') as infile:
                content = infile.read()

            # 在每章之间添加分页符
            if i > 0:
                outfile.write('\n\n---\n\n<div style="page-break-after: always;"></div>\n\n')

            outfile.write(content)
            outfile.write('\n')

            print(f"   ✅ 已添加: {filename}")

    print(f"✅ 合并完成: {OUTPUT_MD}")
    return OUTPUT_MD

def convert_to_pdf(md_file):
    """使用pandoc将markdown转换为PDF"""
    print(f"📄 转换为PDF...")

    # 检查pandoc是否安装
    try:
        subprocess.run(['pandoc', '--version'], capture_output=True, check=True)
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("❌ pandoc未安装，请先安装：sudo apt-get install pandoc texlive-xetex")
        return False

    # pandoc命令（支持中文需要xelatex）
    cmd = [
        'pandoc',
        md_file,
        '-o', OUTPUT_PDF,
        '--pdf-engine=xelatex',
        '-V', 'CJKmainfont=Noto Sans CJK SC',
        '-V', 'geometry:margin=2cm',
        '-V', 'fontsize=11pt',
        '-V', 'linestretch=1.5',
        '--toc',  # 自动生成目录
        '--toc-depth=2',
        '--highlight-style=tango',
        '-V', 'colorlinks=true',
        '-V', 'linkcolor=blue',
        '--number-sections',
    ]

    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
        if result.returncode == 0:
            print(f"✅ PDF生成成功: {OUTPUT_PDF}")
            # 获取文件大小
            size_mb = os.path.getsize(OUTPUT_PDF) / (1024 * 1024)
            print(f"   文件大小: {size_mb:.1f} MB")
            return True
        else:
            print(f"❌ PDF生成失败:")
            print(result.stderr)
            return False
    except subprocess.TimeoutExpired:
        print("❌ 转换超时（超过5分钟）")
        return False

def main():
    print("=" * 60)
    print("大厂校招备考攻略 PDF 编译脚本")
    print("=" * 60)

    # 检查文件
    if not check_files():
        print("\n请等待所有章节文件生成完毕后再运行此脚本")
        sys.exit(1)

    # 合并markdown
    md_file = merge_markdown()

    # 询问是否转换PDF
    print("\n是否转换为PDF？（需要pandoc+xelatex，耗时约1-3分钟）")
    choice = input("输入 y 转换，其他键跳过: ").strip().lower()

    if choice == 'y':
        convert_to_pdf(md_file)
    else:
        print(f"✅ 跳过PDF转换，合并的markdown文件: {OUTPUT_MD}")

    print("\n" + "=" * 60)
    print("完成！")
    print("=" * 60)

if __name__ == '__main__':
    main()
