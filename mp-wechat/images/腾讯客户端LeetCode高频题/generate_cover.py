#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
生成腾讯客户端开发LeetCode高频题封面图
"""

import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import matplotlib.patches as patches

# 设置中文字体
chinese_font = fm.FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')

# 创建画布 (16:9比例)
fig = plt.figure(figsize=(16, 9), dpi=75)
ax = fig.add_subplot(111)
ax.set_xlim(0, 16)
ax.set_ylim(0, 9)
ax.axis('off')

# 背景渐变色（腾讯蓝）
gradient = patches.Rectangle((0, 0), 16, 9,
                            facecolor='#1a73e8',
                            edgecolor='none',
                            alpha=0.9)
ax.add_patch(gradient)

# 主标题
ax.text(8, 6.5, '腾讯客户端开发',
        fontproperties=chinese_font,
        fontsize=60,
        color='white',
        ha='center',
        va='center',
        weight='bold')

# 副标题
ax.text(8, 5.2, 'LeetCode 高频题汇总',
        fontproperties=chinese_font,
        fontsize=48,
        color='white',
        ha='center',
        va='center',
        weight='bold')

# 数据亮点
ax.text(8, 3.8, '68道题 | 按频度排序 | 2026版',
        fontproperties=chinese_font,
        fontsize=28,
        color='#e8f4ff',
        ha='center',
        va='center')

# 底部标签
ax.text(8, 1.5, '基于牛客网真实面经整理',
        fontproperties=chinese_font,
        fontsize=20,
        color='#b3d9ff',
        ha='center',
        va='center')

# 装饰元素 - 代码符号
ax.text(2, 7, '{ }',
        fontsize=80,
        color='white',
        ha='center',
        va='center',
        alpha=0.3)

ax.text(14, 7, '< >',
        fontsize=80,
        color='white',
        ha='center',
        va='center',
        alpha=0.3)

# 保存图片
plt.savefig('封面图.png', dpi=100, bbox_inches='tight', facecolor='#1a73e8')
print("封面图生成成功：封面图.png")
plt.close()
