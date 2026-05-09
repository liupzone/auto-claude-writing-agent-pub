#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
虾皮前端LeetCode高频题 - 2周刷题计划
"""

import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import matplotlib.patches as patches

# 设置中文字体
chinese_font = fm.FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')

# 创建画布
fig, ax = plt.subplots(figsize=(14, 10), dpi=100)
ax.set_xlim(0, 14)
ax.set_ylim(0, 10)
ax.axis('off')

# 标题
ax.text(7, 9.2, '2周刷题计划', fontproperties=chinese_font,
        fontsize=36, ha='center', weight='bold', color='#1a73e8')

# 第一周
week1_y = 7.5
ax.text(1, week1_y + 0.5, '第一周：刷完所有11道题', fontproperties=chinese_font,
        fontsize=24, weight='bold', color='#34a853')

days_week1 = [
    ('Day 1-2', '树的遍历（3题）', '#e8f5e9'),
    ('Day 3-4', '字符串处理（2题）', '#fff3e0'),
    ('Day 5-6', '基础算法（2题）', '#fce4ec'),
    ('Day 7', '数组/哈希表/链表（4题）', '#e3f2fd'),
]

y_pos = week1_y - 0.5
for day, content, color in days_week1:
    # 绘制矩形
    rect = patches.Rectangle((1, y_pos - 0.6), 12, 0.5,
                             facecolor=color, edgecolor='#5f6368',
                             linewidth=2)
    ax.add_patch(rect)

    # 添加文字
    ax.text(2, y_pos - 0.35, day, fontproperties=chinese_font,
            fontsize=18, weight='bold', va='center')
    ax.text(5, y_pos - 0.35, content, fontproperties=chinese_font,
            fontsize=18, va='center')

    y_pos -= 0.8

# 第二周
week2_y = 3.5
ax.text(1, week2_y + 0.5, '第二周：复习+模拟面试', fontproperties=chinese_font,
        fontsize=24, weight='bold', color='#ea4335')

days_week2 = [
    ('Day 8-10', '复习高频题（4题）', '#ffebee'),
    ('Day 11-12', '复习其他7题', '#f3e5f5'),
    ('Day 13-14', '模拟面试', '#e0f2f1'),
]

y_pos = week2_y - 0.5
for day, content, color in days_week2:
    # 绘制矩形
    rect = patches.Rectangle((1, y_pos - 0.6), 12, 0.5,
                             facecolor=color, edgecolor='#5f6368',
                             linewidth=2)
    ax.add_patch(rect)

    # 添加文字
    ax.text(2, y_pos - 0.35, day, fontproperties=chinese_font,
            fontsize=18, weight='bold', va='center')
    ax.text(5, y_pos - 0.35, content, fontproperties=chinese_font,
            fontsize=18, va='center')

    y_pos -= 0.8

# 底部提示
ax.text(7, 0.5, '每天1-2小时，2周搞定虾皮前端面试', fontproperties=chinese_font,
        fontsize=20, ha='center', style='italic', color='#5f6368')

plt.tight_layout()
plt.savefig('2周刷题计划.png', dpi=100, bbox_inches='tight',
            facecolor='white', edgecolor='none')
print("2周刷题计划生成成功：2周刷题计划.png")
plt.close()
