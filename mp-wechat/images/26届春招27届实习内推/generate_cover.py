#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
封面图生成脚本：26届春招+27届实习内推
"""

import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import matplotlib.patches as patches

# 设置中文字体
chinese_font = fm.FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')

# 创建画布 (16:9比例)
fig = plt.figure(figsize=(16, 9), dpi=100, facecolor='white')
ax = fig.add_subplot(111)
ax.set_xlim(0, 16)
ax.set_ylim(0, 9)
ax.axis('off')

# 背景渐变色（蓝色系）
gradient = ax.imshow([[0, 0], [1, 1]], extent=[0, 16, 0, 9],
                      aspect='auto', cmap='Blues', alpha=0.3)

# 主标题
title_text = "26届春招+27届实习\n内推码来了！"
ax.text(8, 6.5, title_text,
        fontproperties=chinese_font, fontsize=60,
        ha='center', va='center',
        weight='bold', color='#1a73e8')

# 副标题
subtitle_text = "3月黄金期 · 先到先得"
ax.text(8, 4.5, subtitle_text,
        fontproperties=chinese_font, fontsize=36,
        ha='center', va='center',
        color='#5f6368')

# 关键信息
info_texts = [
    "✓ 内推通过率 40-60%",
    "✓ 网申通过率 10-15%",
    "✓ 内推码使用次数有限"
]

y_pos = 3.0
for text in info_texts:
    ax.text(8, y_pos, text,
            fontproperties=chinese_font, fontsize=24,
            ha='center', va='center',
            color='#202124')
    y_pos -= 0.6

# 底部标注
footer_text = "腾讯 · 字节 · 美团 · 阿里 · 百度 · 网易 · 快手 · 京东"
ax.text(8, 0.8, footer_text,
        fontproperties=chinese_font, fontsize=20,
        ha='center', va='center',
        color='#5f6368', style='italic')

# 保存图片
plt.savefig('封面图.png', dpi=100, bbox_inches='tight',
            facecolor='white', edgecolor='none')
print("封面图生成成功：封面图.png")
plt.close()
