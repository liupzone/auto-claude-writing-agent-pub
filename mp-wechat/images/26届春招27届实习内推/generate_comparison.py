#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
内推vs网申对比图生成脚本
"""

import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import numpy as np

# 设置中文字体
chinese_font = fm.FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')

# 创建画布
fig, ax = plt.subplots(figsize=(12, 8), dpi=100, facecolor='white')

# 数据
categories = ['简历通过率', 'HR查看时长', '反馈速度']
referral = [50, 3, 36]  # 内推：50%通过率，3分钟查看，36小时反馈
normal = [12.5, 0.75, 120]  # 网申：12.5%通过率，45秒查看，120小时反馈

x = np.arange(len(categories))
width = 0.35

# 绘制柱状图
bars1 = ax.bar(x - width/2, referral, width, label='内推',
               color='#4285f4', alpha=0.8)
bars2 = ax.bar(x + width/2, normal, width, label='网申',
               color='#ea4335', alpha=0.8)

# 设置标题和标签
ax.set_title('内推 vs 网申：数据对比', fontproperties=chinese_font,
             fontsize=24, weight='bold', pad=20)
ax.set_ylabel('数值', fontproperties=chinese_font, fontsize=16)
ax.set_xticks(x)
ax.set_xticklabels(categories, fontproperties=chinese_font, fontsize=14)
ax.legend(prop=chinese_font, fontsize=14)

# 添加数值标签
def add_value_labels(bars, values, unit):
    for bar, value in zip(bars, values):
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'{value}{unit}',
                ha='center', va='bottom',
                fontproperties=chinese_font, fontsize=12)

add_value_labels(bars1, [50, 3, 36], ['%', '分钟', '小时'])
add_value_labels(bars2, [12.5, 0.75, 120], ['%', '分钟', '小时'])

# 添加说明文字
note_text = "数据来源：各大公司HR朋友和求职论坛统计"
ax.text(0.5, -0.15, note_text,
        transform=ax.transAxes,
        fontproperties=chinese_font, fontsize=10,
        ha='center', color='#5f6368', style='italic')

plt.tight_layout()
plt.savefig('内推vs网申对比图.png', dpi=100, bbox_inches='tight',
            facecolor='white', edgecolor='none')
print("内推vs网申对比图生成成功：内推vs网申对比图.png")
plt.close()
