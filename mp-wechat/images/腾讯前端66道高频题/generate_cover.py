#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
生成腾讯前端66道高频题全解析 - 封面图
"""

import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import matplotlib.patches as patches

# 设置中文字体
chinese_font = fm.FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')

# 创建画布
fig = plt.figure(figsize=(16, 9), dpi=75)
ax = fig.add_subplot(111)
ax.set_xlim(0, 16)
ax.set_ylim(0, 9)
ax.axis('off')

# 背景渐变色(腾讯蓝)
gradient = ax.imshow([[0, 0], [1, 1]], extent=[0, 16, 0, 9],
                      aspect='auto', cmap='Blues', alpha=0.3)

# 主标题
ax.text(8, 6.5, '腾讯前端66道高频题',
        fontproperties=chinese_font, fontsize=60,
        ha='center', va='center', weight='bold',
        color='#1a73e8')

# 副标题
ax.text(8, 5.2, '全解析',
        fontproperties=chinese_font, fontsize=48,
        ha='center', va='center', weight='bold',
        color='#1a73e8')

# 年份标签
ax.text(8, 4.2, '2026校招笔试攻略',
        fontproperties=chinese_font, fontsize=28,
        ha='center', va='center',
        color='#5f6368')

# 数据亮点
highlights = [
    '66道真题',
    '按频度排序',
    '分类详解'
]

for i, text in enumerate(highlights):
    x_pos = 3.5 + i * 3
    # 圆形背景
    circle = patches.Circle((x_pos, 2.5), 0.4,
                            facecolor='#1a73e8', alpha=0.2)
    ax.add_patch(circle)
    # 文字
    ax.text(x_pos, 2.5, text,
            fontproperties=chinese_font, fontsize=18,
            ha='center', va='center',
            color='#1a73e8', weight='bold')

# 底部标签
ax.text(8, 1, '数据来源: LeetCodeTop | CodeTop',
        fontproperties=chinese_font, fontsize=14,
        ha='center', va='center',
        color='#5f6368', style='italic')

# 保存图片
plt.savefig('/home/lpzone/auto-claude-writing-agent-pub/mp-wechat/images/腾讯前端66道高频题/封面图.png',
            dpi=100, bbox_inches='tight', facecolor='white')
print("封面图生成成功!")
plt.close()
