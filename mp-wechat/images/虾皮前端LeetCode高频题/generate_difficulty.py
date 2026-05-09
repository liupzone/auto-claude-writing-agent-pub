#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
虾皮前端LeetCode高频题 - 难度分布图
"""

import matplotlib.pyplot as plt
import matplotlib.font_manager as fm

# 设置中文字体
chinese_font = fm.FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')

# 数据
labels = ['简单题', '中等题', '困难题']
sizes = [8, 3, 0]
colors = ['#34a853', '#fbbc04', '#ea4335']
explode = (0.1, 0, 0)  # 突出显示简单题

# 创建饼图
fig, ax = plt.subplots(figsize=(10, 8), dpi=100)
wedges, texts, autotexts = ax.pie(sizes, explode=explode, labels=labels,
                                    colors=colors, autopct='%1.0f%%',
                                    startangle=90, textprops={'fontsize': 20})

# 设置中文字体
for text in texts:
    text.set_fontproperties(chinese_font)
    text.set_fontsize(24)

for autotext in autotexts:
    autotext.set_color('white')
    autotext.set_fontsize(28)
    autotext.set_weight('bold')

# 标题
ax.set_title('虾皮前端LeetCode题目难度分布', fontproperties=chinese_font,
             fontsize=32, weight='bold', pad=20)

# 添加总数标注
ax.text(0, -1.5, '总计：11道题', fontproperties=chinese_font,
        fontsize=20, ha='center', color='#5f6368')

plt.tight_layout()
plt.savefig('难度分布图.png', dpi=100, bbox_inches='tight',
            facecolor='white', edgecolor='none')
print("难度分布图生成成功：难度分布图.png")
plt.close()
