#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
虾皮前端LeetCode高频题 - 大厂对比图
"""

import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import numpy as np

# 设置中文字体
chinese_font = fm.FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')

# 数据
companies = ['虾皮', '字节', '腾讯']
question_counts = [11, 66, 68]
max_frequencies = [2, 8, 4]

# 创建子图
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6), dpi=100)

# 图1：题目数量对比
x = np.arange(len(companies))
bars1 = ax1.bar(x, question_counts, color=['#1a73e8', '#34a853', '#fbbc04'], alpha=0.8)

# 添加数值标签
for bar in bars1:
    height = bar.get_height()
    ax1.text(bar.get_x() + bar.get_width()/2., height + 2,
             f'{int(height)}题', fontproperties=chinese_font,
             ha='center', va='bottom', fontsize=16, weight='bold')

ax1.set_ylabel('题目数量', fontproperties=chinese_font, fontsize=18, weight='bold')
ax1.set_title('前端岗位题目数量对比', fontproperties=chinese_font,
              fontsize=22, weight='bold', pad=15)
ax1.set_xticks(x)
ax1.set_xticklabels(companies, fontproperties=chinese_font, fontsize=18)
ax1.set_ylim(0, max(question_counts) + 10)
ax1.grid(axis='y', alpha=0.3, linestyle='--')
ax1.set_axisbelow(True)

# 图2：最高频度对比
bars2 = ax2.bar(x, max_frequencies, color=['#1a73e8', '#34a853', '#fbbc04'], alpha=0.8)

# 添加数值标签
for bar in bars2:
    height = bar.get_height()
    ax2.text(bar.get_x() + bar.get_width()/2., height + 0.2,
             f'{int(height)}次', fontproperties=chinese_font,
             ha='center', va='bottom', fontsize=16, weight='bold')

ax2.set_ylabel('最高频度', fontproperties=chinese_font, fontsize=18, weight='bold')
ax2.set_title('题目最高出现频度对比', fontproperties=chinese_font,
              fontsize=22, weight='bold', pad=15)
ax2.set_xticks(x)
ax2.set_xticklabels(companies, fontproperties=chinese_font, fontsize=18)
ax2.set_ylim(0, max(max_frequencies) + 1)
ax2.grid(axis='y', alpha=0.3, linestyle='--')
ax2.set_axisbelow(True)

plt.tight_layout()
plt.savefig('大厂对比图.png', dpi=100, bbox_inches='tight',
            facecolor='white', edgecolor='none')
print("大厂对比图生成成功：大厂对比图.png")
plt.close()
