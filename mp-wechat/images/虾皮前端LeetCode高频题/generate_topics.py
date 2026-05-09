#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
虾皮前端LeetCode高频题 - 考点分布图
"""

import matplotlib.pyplot as plt
import matplotlib.font_manager as fm

# 设置中文字体
chinese_font = fm.FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')

# 数据
categories = ['树的遍历', '字符串处理', '基础算法', '数组/哈希表', '链表操作', '动态规划']
counts = [3, 2, 2, 2, 1, 1]
colors = ['#1a73e8', '#34a853', '#fbbc04', '#ea4335', '#9c27b0', '#ff6d00']

# 创建横向柱状图
fig, ax = plt.subplots(figsize=(12, 8), dpi=100)
bars = ax.barh(categories, counts, color=colors, alpha=0.8)

# 在柱子上添加数值
for i, (bar, count) in enumerate(zip(bars, counts)):
    width = bar.get_width()
    ax.text(width + 0.1, bar.get_y() + bar.get_height()/2,
            f'{count}题', fontproperties=chinese_font,
            fontsize=18, va='center', weight='bold')

# 设置标题和标签
ax.set_xlabel('题目数量', fontproperties=chinese_font, fontsize=20, weight='bold')
ax.set_title('虾皮前端LeetCode考点分布', fontproperties=chinese_font,
             fontsize=28, weight='bold', pad=20)

# 设置y轴标签字体
ax.set_yticklabels(categories, fontproperties=chinese_font, fontsize=18)
ax.set_xlim(0, max(counts) + 1)

# 网格线
ax.grid(axis='x', alpha=0.3, linestyle='--')
ax.set_axisbelow(True)

plt.tight_layout()
plt.savefig('考点分布图.png', dpi=100, bbox_inches='tight',
            facecolor='white', edgecolor='none')
print("考点分布图生成成功：考点分布图.png")
plt.close()
