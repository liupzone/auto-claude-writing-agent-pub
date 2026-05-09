#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
生成封面图: 数组算法10题全解析
"""

import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch
import numpy as np

# 设置中文字体
chinese_font = fm.FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')

# 创建画布 (16:9比例)
fig = plt.figure(figsize=(16, 9), dpi=100, facecolor='white')
ax = fig.add_subplot(111)
ax.set_xlim(0, 16)
ax.set_ylim(0, 9)
ax.axis('off')

# 背景渐变色 (蓝色系)
gradient = np.linspace(0, 1, 256).reshape(1, -1)
gradient = np.vstack((gradient, gradient))
ax.imshow(gradient, extent=[0, 16, 0, 9], aspect='auto', cmap='Blues', alpha=0.3)

# 主标题
title_text = "数组算法10题全解析"
ax.text(8, 6.5, title_text,
        fontproperties=chinese_font,
        fontsize=60,
        fontweight='bold',
        ha='center',
        va='center',
        color='#1a73e8')

# 副标题
subtitle_text = "从双指针到单调栈的核心套路"
ax.text(8, 5.3, subtitle_text,
        fontproperties=chinese_font,
        fontsize=32,
        ha='center',
        va='center',
        color='#5f6368')

# 数字对比 (200 vs 10)
# 左侧: 200道题
left_box = FancyBboxPatch((1, 2.5), 3, 2,
                          boxstyle="round,pad=0.1",
                          facecolor='#f8f9fa',
                          edgecolor='#dadce0',
                          linewidth=2)
ax.add_patch(left_box)
ax.text(2.5, 3.8, "200道题",
        fontproperties=chinese_font,
        fontsize=28,
        ha='center',
        color='#5f6368')
ax.text(2.5, 3.2, "❌",
        fontsize=40,
        ha='center')

# 箭头
ax.annotate('', xy=(8, 3.5), xytext=(4.5, 3.5),
            arrowprops=dict(arrowstyle='->', lw=3, color='#1a73e8'))

# 右侧: 10道题
right_box = FancyBboxPatch((9.5, 2.5), 3, 2,
                           boxstyle="round,pad=0.1",
                           facecolor='#e8f5e9',
                           edgecolor='#4caf50',
                           linewidth=3)
ax.add_patch(right_box)
ax.text(11, 3.8, "10道题",
        fontproperties=chinese_font,
        fontsize=28,
        ha='center',
        color='#2e7d32',
        fontweight='bold')
ax.text(11, 3.2, "✅",
        fontsize=40,
        ha='center')

# 底部标签
tags = ["双指针", "单调栈", "动态规划", "矩阵操作", "哈希表"]
tag_x = 3
for tag in tags:
    tag_box = FancyBboxPatch((tag_x, 1), 1.8, 0.6,
                             boxstyle="round,pad=0.05",
                             facecolor='#e3f2fd',
                             edgecolor='#1a73e8',
                             linewidth=1)
    ax.add_patch(tag_box)
    ax.text(tag_x + 0.9, 1.3, tag,
            fontproperties=chinese_font,
            fontsize=16,
            ha='center',
            va='center',
            color='#1a73e8')
    tag_x += 2.2

# 保存图片
plt.savefig('/home/lpzone/auto-claude-writing-agent-pub/mp-wechat/images/数组算法10题/封面图.png',
            dpi=100,
            bbox_inches='tight',
            facecolor='white',
            edgecolor='none')

print("封面图生成成功!")
print("保存路径: /home/lpzone/auto-claude-writing-agent-pub/mp-wechat/images/数组算法10题/封面图.png")
