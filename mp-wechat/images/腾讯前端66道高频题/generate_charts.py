#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
生成腾讯前端66道高频题 - 数据可视化图表
"""

import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import numpy as np

# 设置中文字体
chinese_font = fm.FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')

# 腾讯品牌色
TENCENT_BLUE = '#1a73e8'
GRAY = '#5f6368'

# ============ 图表1: 题目频度分布图 (Top 20) ============
print("生成题目频度分布图...")

# Top 20 高频题数据
topics = [
    '字符串相加', '两数之和', '二分查找', '打家劫舍',
    '比较版本号', '第K大元素', 'IP地址转换', '打乱数组',
    '括号生成', '爬楼梯', '买卖股票', 'LRU缓存',
    '反转链表', '合并链表', 'atoi', '二叉树直径',
    '打印矩阵', '有效括号', '合并数组', '旋转数组最小值'
]
frequencies = [14, 4, 4, 4, 3, 3, 3, 3, 3, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2]

fig, ax = plt.subplots(figsize=(14, 8))
bars = ax.barh(range(len(topics)), frequencies, color=TENCENT_BLUE, alpha=0.8)

# 高亮第一名
bars[0].set_color('#ff6b6b')
bars[0].set_alpha(1.0)

ax.set_yticks(range(len(topics)))
ax.set_yticklabels(topics, fontproperties=chinese_font, fontsize=11)
ax.set_xlabel('出现次数', fontproperties=chinese_font, fontsize=14, weight='bold')
ax.set_title('腾讯前端笔试 Top 20 高频题', fontproperties=chinese_font, fontsize=18, weight='bold', pad=20)
ax.invert_yaxis()

# 添加数值标签
for i, (bar, freq) in enumerate(zip(bars, frequencies)):
    ax.text(freq + 0.2, i, str(freq), va='center', fontsize=10, weight='bold')

ax.grid(axis='x', alpha=0.3, linestyle='--')
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

plt.tight_layout()
plt.savefig('/home/lpzone/auto-claude-writing-agent-pub/mp-wechat/images/腾讯前端66道高频题/题目频度分布图.png',
            dpi=100, bbox_inches='tight', facecolor='white')
print("✓ 题目频度分布图生成成功!")
plt.close()

# ============ 图表2: 题目难度分布图 ============
print("生成题目难度分布图...")

difficulties = ['简单', '中等', '困难']
counts = [20, 40, 6]  # 约30%, 60%, 10%
colors = ['#4caf50', '#ff9800', '#f44336']

fig, ax = plt.subplots(figsize=(8, 8))
wedges, texts, autotexts = ax.pie(counts, labels=difficulties, autopct='%1.1f%%',
                                    colors=colors, startangle=90,
                                    textprops={'fontproperties': chinese_font, 'fontsize': 14})

# 设置百分比文字样式
for autotext in autotexts:
    autotext.set_color('white')
    autotext.set_weight('bold')
    autotext.set_fontsize(16)

ax.set_title('腾讯前端笔试题目难度分布', fontproperties=chinese_font, fontsize=18, weight='bold', pad=20)

plt.tight_layout()
plt.savefig('/home/lpzone/auto-claude-writing-agent-pub/mp-wechat/images/腾讯前端66道高频题/题目难度分布图.png',
            dpi=100, bbox_inches='tight', facecolor='white')
print("✓ 题目难度分布图生成成功!")
plt.close()

# ============ 图表3: 题目类型分布图 ============
print("生成题目类型分布图...")

categories = ['字符串', '数组', '链表', '树', '动态规划', '其他']
category_counts = [12, 15, 10, 8, 6, 15]

fig, ax = plt.subplots(figsize=(10, 6))
bars = ax.barh(categories, category_counts, color=TENCENT_BLUE, alpha=0.8)

ax.set_xlabel('题目数量', fontproperties=chinese_font, fontsize=14, weight='bold')
ax.set_title('腾讯前端笔试题目类型分布', fontproperties=chinese_font, fontsize=18, weight='bold', pad=20)
ax.invert_yaxis()

# 设置y轴标签
ax.set_yticklabels(categories, fontproperties=chinese_font, fontsize=13)

# 添加数值标签
for i, (bar, count) in enumerate(zip(bars, category_counts)):
    ax.text(count + 0.3, i, f'{count}道', va='center',
            fontproperties=chinese_font, fontsize=11, weight='bold')

ax.grid(axis='x', alpha=0.3, linestyle='--')
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

plt.tight_layout()
plt.savefig('/home/lpzone/auto-claude-writing-agent-pub/mp-wechat/images/腾讯前端66道高频题/题目类型分布图.png',
            dpi=100, bbox_inches='tight', facecolor='white')
print("✓ 题目类型分布图生成成功!")
plt.close()

# ============ 图表4: 知识点覆盖雷达图 ============
print("生成知识点覆盖雷达图...")

categories_radar = ['数据结构', '算法思想', '字符串处理', '数学计算', '前端特色']
values = [85, 75, 80, 60, 70]

# 闭合雷达图
categories_radar_closed = categories_radar + [categories_radar[0]]
values_closed = values + [values[0]]

angles = np.linspace(0, 2 * np.pi, len(categories_radar), endpoint=False).tolist()
angles += angles[:1]

fig, ax = plt.subplots(figsize=(8, 8), subplot_kw=dict(projection='polar'))
ax.plot(angles, values_closed, 'o-', linewidth=2, color=TENCENT_BLUE, label='覆盖度')
ax.fill(angles, values_closed, alpha=0.25, color=TENCENT_BLUE)

ax.set_xticks(angles[:-1])
ax.set_xticklabels(categories_radar, fontproperties=chinese_font, fontsize=13)
ax.set_ylim(0, 100)
ax.set_yticks([20, 40, 60, 80, 100])
ax.set_yticklabels(['20%', '40%', '60%', '80%', '100%'], fontsize=10)
ax.set_title('腾讯前端笔试知识点覆盖度', fontproperties=chinese_font,
             fontsize=18, weight='bold', pad=30)
ax.grid(True, linestyle='--', alpha=0.5)

plt.tight_layout()
plt.savefig('/home/lpzone/auto-claude-writing-agent-pub/mp-wechat/images/腾讯前端66道高频题/知识点覆盖雷达图.png',
            dpi=100, bbox_inches='tight', facecolor='white')
print("✓ 知识点覆盖雷达图生成成功!")
plt.close()

print("\n所有图表生成完成! ✓")
