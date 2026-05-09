#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
内推码使用流程图生成脚本
"""

import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import matplotlib.patches as patches

# 设置中文字体
chinese_font = fm.FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')

# 创建画布
fig, ax = plt.subplots(figsize=(12, 10), dpi=100, facecolor='white')
ax.set_xlim(0, 12)
ax.set_ylim(0, 10)
ax.axis('off')

# 标题
title_text = "内推码使用3步走"
ax.text(6, 9.2, title_text,
        fontproperties=chinese_font, fontsize=28,
        ha='center', va='center',
        weight='bold', color='#1a73e8')

# 三个步骤
steps = [
    {
        'title': '第1步：获取内推码',
        'details': [
            '• 学长学姐（成功率最高）',
            '• 求职社群（注意时效性）',
            '• 公众号/小红书',
            '• 本文文末图片'
        ],
        'y': 7.5,
        'color': '#34a853'
    },
    {
        'title': '第2步：填写申请',
        'details': [
            '• 使用内推链接进入',
            '• 正确填写内推码',
            '• 简历针对性优化',
            '• 一个岗位只投一次'
        ],
        'y': 4.8,
        'color': '#fbbc04'
    },
    {
        'title': '第3步：跟进进度',
        'details': [
            '• 24-48小时查看状态',
            '• 简历被刷问原因',
            '• 拿到面试及时准备',
            '• 了解团队情况'
        ],
        'y': 2.1,
        'color': '#ea4335'
    }
]

for i, step in enumerate(steps):
    # 步骤圆圈
    circle = patches.Circle((1.5, step['y']), 0.5, color=step['color'], zorder=3)
    ax.add_patch(circle)

    # 步骤编号
    ax.text(1.5, step['y'], str(i+1),
            fontproperties=chinese_font, fontsize=32,
            ha='center', va='center',
            weight='bold', color='white')

    # 步骤标题
    ax.text(3, step['y'], step['title'],
            fontproperties=chinese_font, fontsize=20,
            ha='left', va='center',
            weight='bold', color=step['color'])

    # 步骤详情
    y_detail = step['y'] - 0.5
    for detail in step['details']:
        ax.text(3, y_detail, detail,
                fontproperties=chinese_font, fontsize=14,
                ha='left', va='top', color='#202124')
        y_detail -= 0.35

    # 连接线（除了最后一个）
    if i < len(steps) - 1:
        ax.plot([1.5, 1.5], [step['y'] - 0.5, steps[i+1]['y'] + 0.5],
                'k--', linewidth=2, color='#5f6368', alpha=0.5)

# 底部提示
footer_text = "重要提示：内推不是万能的，简历质量才是关键！"
ax.text(6, 0.3, footer_text,
        fontproperties=chinese_font, fontsize=14,
        ha='center', va='center',
        color='#ea4335', weight='bold')

plt.tight_layout()
plt.savefig('内推流程图.png', dpi=100, bbox_inches='tight',
            facecolor='white', edgecolor='none')
print("内推流程图生成成功：内推流程图.png")
plt.close()
