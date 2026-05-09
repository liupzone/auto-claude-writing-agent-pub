#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
字节三轮面试全记录 - 封面图生成脚本
"""

import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import matplotlib.patches as patches

# 设置中文字体
chinese_font = fm.FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')

# 创建画布 (16:9比例)
fig = plt.figure(figsize=(16, 9), dpi=100)
ax = fig.add_subplot(111)
ax.set_xlim(0, 16)
ax.set_ylim(0, 9)
ax.axis('off')

# 背景渐变色（字节跳动蓝色系）
gradient = ax.imshow([[0, 0], [1, 1]], extent=[0, 16, 0, 9],
                      aspect='auto', cmap='Blues', alpha=0.3)

# 主标题
title_text = "27届字节暑期实习"
ax.text(8, 6.5, title_text, fontproperties=chinese_font,
        fontsize=56, weight='bold', ha='center', va='center',
        color='#1a73e8')

# 副标题
subtitle_text = "技术面三面复盘"
ax.text(8, 5.2, subtitle_text, fontproperties=chinese_font,
        fontsize=42, ha='center', va='center',
        color='#5f6368')

# 标签
tag_text = "已拿HR面"
tag_rect = patches.FancyBboxPatch((6.5, 3.8), 3, 0.8,
                                   boxstyle="round,pad=0.1",
                                   facecolor='#34a853', edgecolor='none')
ax.add_patch(tag_rect)
ax.text(8, 4.2, tag_text, fontproperties=chinese_font,
        fontsize=28, ha='center', va='center',
        color='white', weight='bold')

# 关键数据
data_items = [
    ("3天", "3轮面试"),
    ("37道题", "技术拷打"),
    ("1.5小时", "最长一轮")
]

x_positions = [3, 8, 13]
for i, (num, desc) in enumerate(data_items):
    # 数字
    ax.text(x_positions[i], 2.5, num, fontproperties=chinese_font,
            fontsize=32, ha='center', va='center',
            color='#1a73e8', weight='bold')
    # 描述
    ax.text(x_positions[i], 1.8, desc, fontproperties=chinese_font,
            fontsize=20, ha='center', va='center',
            color='#5f6368')

# 底部标签
footer_text = "真实面经 · 详细复盘 · 备考建议"
ax.text(8, 0.5, footer_text, fontproperties=chinese_font,
        fontsize=18, ha='center', va='center',
        color='#5f6368', style='italic')

# 保存图片
plt.savefig('封面图.png', dpi=100, bbox_inches='tight',
            facecolor='white', edgecolor='none')
print("封面图生成成功：封面图.png")
