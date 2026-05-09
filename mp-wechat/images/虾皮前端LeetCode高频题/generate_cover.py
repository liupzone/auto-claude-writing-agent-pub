#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
虾皮前端LeetCode高频题 - 封面图生成脚本
"""

import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import matplotlib.patches as patches

# 设置中文字体
chinese_font = fm.FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')

# 创建画布 (16:9 比例)
fig = plt.figure(figsize=(16, 9), dpi=100)
ax = fig.add_subplot(111)
ax.set_xlim(0, 16)
ax.set_ylim(0, 9)
ax.axis('off')

# 背景渐变色（蓝色系）
gradient = ax.imshow([[0, 0], [1, 1]], extent=[0, 16, 0, 9],
                      aspect='auto', cmap='Blues', alpha=0.3)

# 主标题
ax.text(8, 6.5, '虾皮前端',
        fontproperties=chinese_font, fontsize=72,
        ha='center', va='center', weight='bold', color='#1a73e8')

# 副标题
ax.text(8, 5.2, 'LeetCode高频题全攻略',
        fontproperties=chinese_font, fontsize=48,
        ha='center', va='center', color='#5f6368')

# 核心数据展示
data_y = 3.5
ax.text(4, data_y, '11道题',
        fontproperties=chinese_font, fontsize=36,
        ha='center', va='center', weight='bold', color='#ea4335')
ax.text(8, data_y, '2周搞定',
        fontproperties=chinese_font, fontsize=36,
        ha='center', va='center', weight='bold', color='#34a853')
ax.text(12, data_y, '73%简单题',
        fontproperties=chinese_font, fontsize=36,
        ha='center', va='center', weight='bold', color='#fbbc04')

# 底部标签
ax.text(8, 1.5, '附完整代码模板 + 2周刷题计划',
        fontproperties=chinese_font, fontsize=28,
        ha='center', va='center', color='#5f6368', style='italic')

# 装饰元素 - 代码符号
ax.text(1, 7.5, '{ }', fontsize=60, ha='center', va='center',
        color='#1a73e8', alpha=0.3, family='monospace')
ax.text(15, 7.5, '< />', fontsize=60, ha='center', va='center',
        color='#1a73e8', alpha=0.3, family='monospace')

# 保存图片
plt.savefig('封面图.png', dpi=100, bbox_inches='tight',
            facecolor='white', edgecolor='none')
print("封面图生成成功：封面图.png")
plt.close()
