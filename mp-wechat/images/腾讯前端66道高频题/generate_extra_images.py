#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
生成腾讯前端66道高频题 - 额外配图
"""

import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import matplotlib.patches as patches
import numpy as np

# 设置中文字体
chinese_font = fm.FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')

# 腾讯品牌色
TENCENT_BLUE = '#1a73e8'
GRAY = '#5f6368'

# ============ 图表1: 30天备考计划时间轴 ============
print("生成30天备考计划时间轴...")

fig, ax = plt.subplots(figsize=(14, 8))
ax.set_xlim(0, 14)
ax.set_ylim(0, 10)
ax.axis('off')

# 背景
ax.add_patch(patches.Rectangle((0, 0), 14, 10, facecolor='#f8f9fa', zorder=0))

# 标题
ax.text(7, 9, '30天备考计划', fontproperties=chinese_font, fontsize=28,
        ha='center', va='center', weight='bold', color=TENCENT_BLUE)

# 4周计划
weeks = [
    {'week': '第1周', 'days': 'Day 1-7', 'title': '基础算法',
     'content': '字符串+数组\n字符串相加、两数之和\n二分查找、合并数组',
     'color': '#4285f4', 'y': 6.5},
    {'week': '第2周', 'days': 'Day 8-14', 'title': '数据结构',
     'content': '链表+树\n反转链表、LRU缓存\n二叉树遍历、直径',
     'color': '#34a853', 'y': 4.5},
    {'week': '第3周', 'days': 'Day 15-21', 'title': '算法进阶',
     'content': 'DP+回溯\n打家劫舍、爬楼梯\n括号生成、全排列',
     'color': '#fbbc04', 'y': 2.5},
    {'week': '第4周', 'days': 'Day 22-30', 'title': '综合冲刺',
     'content': '复习+模拟\n高频题Top 20\n模拟笔试、查漏补缺',
     'color': '#ea4335', 'y': 0.5}
]

for i, week_data in enumerate(weeks):
    # 周数标签
    circle = patches.Circle((1.5, week_data['y']), 0.4,
                           facecolor=week_data['color'], edgecolor='white', linewidth=3, zorder=2)
    ax.add_patch(circle)
    ax.text(1.5, week_data['y'], str(i+1), fontproperties=chinese_font, fontsize=20,
            ha='center', va='center', color='white', weight='bold', zorder=3)

    # 连接线
    if i < 3:
        ax.plot([1.5, 1.5], [week_data['y']-0.5, weeks[i+1]['y']+0.5],
               color=GRAY, linewidth=2, linestyle='--', alpha=0.3, zorder=1)

    # 内容框
    rect = patches.FancyBboxPatch((2.5, week_data['y']-0.8), 10.5, 1.6,
                                  boxstyle="round,pad=0.1",
                                  facecolor='white', edgecolor=week_data['color'],
                                  linewidth=2, zorder=1)
    ax.add_patch(rect)

    # 周数和天数
    ax.text(3, week_data['y']+0.5, week_data['week'],
           fontproperties=chinese_font, fontsize=16, weight='bold',
           ha='left', va='center', color=week_data['color'])
    ax.text(5, week_data['y']+0.5, week_data['days'],
           fontproperties=chinese_font, fontsize=12,
           ha='left', va='center', color=GRAY)

    # 标题
    ax.text(3, week_data['y']+0.1, week_data['title'],
           fontproperties=chinese_font, fontsize=14, weight='bold',
           ha='left', va='center', color='#333')

    # 内容
    ax.text(3, week_data['y']-0.4, week_data['content'],
           fontproperties=chinese_font, fontsize=11,
           ha='left', va='center', color=GRAY, linespacing=1.5)

plt.tight_layout()
plt.savefig('/home/lpzone/auto-claude-writing-agent-pub/mp-wechat/images/腾讯前端66道高频题/30天备考计划.png',
            dpi=100, bbox_inches='tight', facecolor='white')
print("✓ 30天备考计划时间轴生成成功!")
plt.close()

# ============ 图表2: 刷题优先级金字塔 ============
print("生成刷题优先级金字塔...")

fig, ax = plt.subplots(figsize=(10, 8))
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
ax.axis('off')

# 背景
ax.add_patch(patches.Rectangle((0, 0), 10, 10, facecolor='#f8f9fa', zorder=0))

# 标题
ax.text(5, 9.5, '刷题优先级', fontproperties=chinese_font, fontsize=24,
        ha='center', va='center', weight='bold', color=TENCENT_BLUE)

# 金字塔三层
levels = [
    {'y': 6.5, 'height': 1.5, 'width': 3, 'color': '#ea4335',
     'title': '第一优先级', 'subtitle': '出现3次及以上', 'count': '9道题', 'example': '字符串相加(14次)'},
    {'y': 4, 'height': 2, 'width': 5, 'color': '#fbbc04',
     'title': '第二优先级', 'subtitle': '出现2次', 'count': '22道题', 'example': '反转链表、LRU缓存'},
    {'y': 1, 'height': 2.5, 'width': 7, 'color': '#34a853',
     'title': '第三优先级', 'subtitle': '出现1次', 'count': '35道题', 'example': '根据薄弱环节选择'}
]

for level in levels:
    # 梯形（金字塔层）
    x_center = 5
    x_left = x_center - level['width'] / 2
    x_right = x_center + level['width'] / 2

    # 上底
    top_width = level['width'] * 0.7
    x_top_left = x_center - top_width / 2
    x_top_right = x_center + top_width / 2

    # 绘制梯形
    trapezoid = patches.Polygon([
        [x_top_left, level['y'] + level['height']],
        [x_top_right, level['y'] + level['height']],
        [x_right, level['y']],
        [x_left, level['y']]
    ], facecolor=level['color'], edgecolor='white', linewidth=3, alpha=0.9, zorder=1)
    ax.add_patch(trapezoid)

    # 文字
    y_center = level['y'] + level['height'] / 2
    ax.text(x_center, y_center + 0.4, level['title'],
           fontproperties=chinese_font, fontsize=16, weight='bold',
           ha='center', va='center', color='white')
    ax.text(x_center, y_center, level['subtitle'],
           fontproperties=chinese_font, fontsize=12,
           ha='center', va='center', color='white')
    ax.text(x_center, y_center - 0.3, level['count'],
           fontproperties=chinese_font, fontsize=14, weight='bold',
           ha='center', va='center', color='white')
    ax.text(x_center, y_center - 0.6, level['example'],
           fontproperties=chinese_font, fontsize=10,
           ha='center', va='center', color='white', style='italic')

# 底部说明
ax.text(5, 0.3, '建议从上往下刷，优先刷高频题',
       fontproperties=chinese_font, fontsize=12,
       ha='center', va='center', color=GRAY)

plt.tight_layout()
plt.savefig('/home/lpzone/auto-claude-writing-agent-pub/mp-wechat/images/腾讯前端66道高频题/刷题优先级金字塔.png',
            dpi=100, bbox_inches='tight', facecolor='white')
print("✓ 刷题优先级金字塔生成成功!")
plt.close()

# ============ 图表3: 高频题Top 10卡片 ============
print("生成高频题Top 10卡片...")

fig, ax = plt.subplots(figsize=(12, 10))
ax.set_xlim(0, 12)
ax.set_ylim(0, 11)
ax.axis('off')

# 背景
ax.add_patch(patches.Rectangle((0, 0), 12, 11, facecolor='#f8f9fa', zorder=0))

# 标题
ax.text(6, 10.3, 'Top 10 高频题', fontproperties=chinese_font, fontsize=24,
        ha='center', va='center', weight='bold', color=TENCENT_BLUE)

# Top 10题目
top_10 = [
    {'rank': 1, 'title': '字符串相加', 'freq': 14, 'difficulty': '简单', 'color': '#ea4335'},
    {'rank': 2, 'title': '两数之和', 'freq': 4, 'difficulty': '简单', 'color': '#4285f4'},
    {'rank': 3, 'title': '二分查找', 'freq': 4, 'difficulty': '简单', 'color': '#4285f4'},
    {'rank': 4, 'title': '打家劫舍', 'freq': 4, 'difficulty': '中等', 'color': '#4285f4'},
    {'rank': 5, 'title': '比较版本号', 'freq': 3, 'difficulty': '中等', 'color': '#34a853'},
    {'rank': 6, 'title': '第K大元素', 'freq': 3, 'difficulty': '中等', 'color': '#34a853'},
    {'rank': 7, 'title': 'IP地址转换', 'freq': 3, 'difficulty': '中等', 'color': '#34a853'},
    {'rank': 8, 'title': '打乱数组', 'freq': 3, 'difficulty': '中等', 'color': '#34a853'},
    {'rank': 9, 'title': '括号生成', 'freq': 3, 'difficulty': '中等', 'color': '#34a853'},
    {'rank': 10, 'title': '爬楼梯', 'freq': 2, 'difficulty': '简单', 'color': '#fbbc04'}
]

# 绘制卡片（2列5行）
for i, item in enumerate(top_10):
    col = i % 2
    row = i // 2

    x = 0.5 + col * 6
    y = 9 - row * 1.8

    # 卡片背景
    rect = patches.FancyBboxPatch((x, y-0.7), 5.5, 1.4,
                                  boxstyle="round,pad=0.05",
                                  facecolor='white', edgecolor=item['color'],
                                  linewidth=2, zorder=1)
    ax.add_patch(rect)

    # 排名圆圈
    circle = patches.Circle((x+0.5, y), 0.3,
                           facecolor=item['color'], edgecolor='white', linewidth=2, zorder=2)
    ax.add_patch(circle)
    ax.text(x+0.5, y, str(item['rank']), fontproperties=chinese_font, fontsize=14,
            ha='center', va='center', color='white', weight='bold', zorder=3)

    # 题目名称
    ax.text(x+1.2, y+0.2, item['title'],
           fontproperties=chinese_font, fontsize=13, weight='bold',
           ha='left', va='center', color='#333')

    # 频度和难度
    ax.text(x+1.2, y-0.2, f"出现{item['freq']}次 | {item['difficulty']}",
           fontproperties=chinese_font, fontsize=10,
           ha='left', va='center', color=GRAY)

    # 星星标记（频度）
    stars = '⭐' * min(item['freq'], 5)
    ax.text(x+5, y, stars, fontsize=10,
            ha='right', va='center')

plt.tight_layout()
plt.savefig('/home/lpzone/auto-claude-writing-agent-pub/mp-wechat/images/腾讯前端66道高频题/高频题Top10卡片.png',
            dpi=100, bbox_inches='tight', facecolor='white')
print("✓ 高频题Top 10卡片生成成功!")
plt.close()

print("\n所有额外配图生成完成! ✓")
print("\n已生成的配图:")
print("1. 封面图")
print("2. 题目频度分布图")
print("3. 题目难度分布图")
print("4. 题目类型分布图")
print("5. 知识点覆盖雷达图")
print("6. 30天备考计划时间轴")
print("7. 刷题优先级金字塔")
print("8. 高频题Top 10卡片")
