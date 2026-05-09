#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
百度2026校招避坑指南 - 配图生成脚本
生成6张配图:封面图、岗位分布图、对比图、雷达图、时间轴、总结图
"""

import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import matplotlib.patches as patches
import numpy as np
from matplotlib.patches import FancyBboxPatch, Circle, Rectangle, FancyArrowPatch
from matplotlib.patches import Wedge
import os

# 设置中文字体
chinese_font = fm.FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')

# 颜色方案
COLOR_PRIMARY = '#1a73e8'  # 蓝色
COLOR_SECONDARY = '#34a853'  # 绿色
COLOR_WARNING = '#fbbc04'  # 黄色
COLOR_DANGER = '#ea4335'  # 红色
COLOR_GRAY = '#5f6368'  # 灰色
COLOR_BG = '#f8f9fa'  # 背景色

# 输出目录
OUTPUT_DIR = '/home/lpzone/auto-claude-writing-agent-pub/mp-wechat/images/百度2026校招避坑指南'

# 确保输出目录存在
os.makedirs(OUTPUT_DIR, exist_ok=True)

def generate_cover():
    """生成封面图"""
    fig = plt.figure(figsize=(16, 9), dpi=100, facecolor='white')
    ax = fig.add_subplot(111)
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 9)
    ax.axis('off')

    # 背景渐变色
    gradient = np.linspace(0, 1, 256).reshape(256, 1)
    gradient = np.hstack((gradient, gradient))
    ax.imshow(gradient, extent=[0, 16, 0, 9], aspect='auto', cmap='Blues', alpha=0.3)

    # 主标题
    title_text = '985硕士投百度20个岗位\n0回复!'
    ax.text(8, 6.5, title_text, fontproperties=chinese_font, fontsize=48,
            ha='center', va='center', weight='bold', color=COLOR_PRIMARY)

    # 副标题
    subtitle_text = '这5个坑90%的人都踩过'
    ax.text(8, 4.5, subtitle_text, fontproperties=chinese_font, fontsize=36,
            ha='center', va='center', color=COLOR_DANGER, weight='bold')

    # 装饰元素 - 感叹号
    circle1 = Circle((2, 7), 0.5, color=COLOR_DANGER, alpha=0.8)
    ax.add_patch(circle1)
    ax.text(2, 7, '!', fontsize=60, ha='center', va='center', color='white', weight='bold')

    circle2 = Circle((14, 7), 0.5, color=COLOR_DANGER, alpha=0.8)
    ax.add_patch(circle2)
    ax.text(14, 7, '!', fontsize=60, ha='center', va='center', color='white', weight='bold')

    # 底部信息
    ax.text(8, 2, '百度2026校招避坑指南', fontproperties=chinese_font, fontsize=24,
            ha='center', va='center', color=COLOR_GRAY)

    plt.tight_layout()
    plt.savefig(f'{OUTPUT_DIR}/封面图.png', dpi=100, bbox_inches='tight', facecolor='white')
    plt.close()
    print('✅ 封面图生成完成')

def generate_position_distribution():
    """生成岗位分布饼图"""
    fig, ax = plt.subplots(figsize=(10, 8), dpi=100, facecolor='white')

    # 数据
    labels = ['AI方向', '传统开发岗位']
    sizes = [40, 60]
    colors = [COLOR_PRIMARY, COLOR_SECONDARY]
    explode = (0.05, 0)

    # 绘制饼图
    wedges, texts, autotexts = ax.pie(sizes, explode=explode, labels=None, colors=colors,
                                        autopct='%1.0f%%', startangle=90, textprops={'fontsize': 24})

    # 设置百分比文字
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_weight('bold')
        autotext.set_fontsize(28)

    # 标题
    ax.text(0, 1.4, '百度2026校招岗位分布', fontproperties=chinese_font, fontsize=28,
            ha='center', va='center', weight='bold', color=COLOR_PRIMARY)

    # 图例
    legend_labels = [f'{label}: {size}%' for label, size in zip(labels, sizes)]
    ax.legend(wedges, legend_labels, prop=chinese_font, loc='upper left',
              bbox_to_anchor=(0.8, 0.9), fontsize=18)

    # 添加说明文字
    ax.text(0, -1.4, '传统岗位仍占60%,竞争可能更小', fontproperties=chinese_font,
            fontsize=20, ha='center', va='center', color=COLOR_GRAY, style='italic')

    ax.axis('equal')
    plt.tight_layout()
    plt.savefig(f'{OUTPUT_DIR}/岗位分布图.png', dpi=100, bbox_inches='tight', facecolor='white')
    plt.close()
    print('✅ 岗位分布图生成完成')

def generate_comparison():
    """生成海投 vs 精准投递对比图"""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 8), dpi=100, facecolor='white')

    # 左侧:海投策略
    ax1.set_xlim(0, 10)
    ax1.set_ylim(0, 10)
    ax1.axis('off')

    # 标题
    ax1.text(5, 9, '海投策略', fontproperties=chinese_font, fontsize=28,
            ha='center', va='center', weight='bold', color=COLOR_DANGER)

    # 投递数量
    ax1.text(5, 7.5, '投递20个岗位', fontproperties=chinese_font, fontsize=22,
            ha='center', va='center', color=COLOR_GRAY)

    # 简历图标
    for i in range(4):
        for j in range(5):
            rect = Rectangle((1.5 + j*1.5, 4 + i*0.8), 1, 0.6,
                           facecolor=COLOR_DANGER, alpha=0.6, edgecolor=COLOR_DANGER)
            ax1.add_patch(rect)

    # 结果
    ax1.text(5, 2.5, '通过率', fontproperties=chinese_font, fontsize=22,
            ha='center', va='center', color=COLOR_GRAY)
    ax1.text(5, 1.5, '0%', fontsize=48, ha='center', va='center',
            color=COLOR_DANGER, weight='bold')

    # 右侧:精准投递
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 10)
    ax2.axis('off')

    # 标题
    ax2.text(5, 9, '精准投递', fontproperties=chinese_font, fontsize=28,
            ha='center', va='center', weight='bold', color=COLOR_SECONDARY)

    # 投递数量
    ax2.text(5, 7.5, '投递3个岗位', fontproperties=chinese_font, fontsize=22,
            ha='center', va='center', color=COLOR_GRAY)

    # 简历图标
    for i in range(3):
        rect = Rectangle((3 + i*1.5, 5.5), 1, 0.6,
                       facecolor=COLOR_SECONDARY, alpha=0.8, edgecolor=COLOR_SECONDARY)
        ax2.add_patch(rect)

    # 结果
    ax2.text(5, 2.5, '通过率', fontproperties=chinese_font, fontsize=22,
            ha='center', va='center', color=COLOR_GRAY)
    ax2.text(5, 1.5, '100%', fontsize=48, ha='center', va='center',
            color=COLOR_SECONDARY, weight='bold')

    plt.tight_layout()
    plt.savefig(f'{OUTPUT_DIR}/海投vs精准投递.png', dpi=100, bbox_inches='tight', facecolor='white')
    plt.close()
    print('✅ 海投vs精准投递对比图生成完成')

def generate_radar():
    """生成百度面试评估维度雷达图"""
    fig = plt.figure(figsize=(10, 10), dpi=100, facecolor='white')
    ax = fig.add_subplot(111, projection='polar')

    # 数据
    categories = ['算法能力\n30%', '项目经验\n40%', '基础知识\n20%', '软技能\n10%']
    values = [30, 40, 20, 10]

    # 角度
    angles = np.linspace(0, 2 * np.pi, len(categories), endpoint=False).tolist()
    values += values[:1]
    angles += angles[:1]

    # 绘制雷达图
    ax.plot(angles, values, 'o-', linewidth=3, color=COLOR_PRIMARY, label='权重分布')
    ax.fill(angles, values, alpha=0.25, color=COLOR_PRIMARY)

    # 设置标签
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(categories, fontproperties=chinese_font, fontsize=16)

    # 设置刻度
    ax.set_ylim(0, 50)
    ax.set_yticks([10, 20, 30, 40, 50])
    ax.set_yticklabels(['10%', '20%', '30%', '40%', '50%'], fontsize=12)
    ax.grid(True, linestyle='--', alpha=0.7)

    # 标题
    plt.title('百度面试评估维度', fontproperties=chinese_font, fontsize=24,
             weight='bold', color=COLOR_PRIMARY, pad=20)

    # 添加说明
    fig.text(0.5, 0.05, '项目经验占比最高!', fontproperties=chinese_font,
            fontsize=18, ha='center', color=COLOR_DANGER, weight='bold')

    plt.tight_layout()
    plt.savefig(f'{OUTPUT_DIR}/面试评估维度.png', dpi=100, bbox_inches='tight', facecolor='white')
    plt.close()
    print('✅ 面试评估维度雷达图生成完成')

def generate_timeline():
    """生成完整备考路线图"""
    fig, ax = plt.subplots(figsize=(14, 8), dpi=100, facecolor='white')
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 8)
    ax.axis('off')

    # 标题
    ax.text(7, 7.5, '百度校招完整备考路线', fontproperties=chinese_font, fontsize=28,
            ha='center', va='center', weight='bold', color=COLOR_PRIMARY)

    # 时间轴
    timeline_y = 5
    ax.plot([2, 12], [timeline_y, timeline_y], color=COLOR_GRAY, linewidth=3)

    # 三个阶段
    stages = [
        {'x': 3, 'title': '3-4月\n基础准备期', 'color': COLOR_PRIMARY,
         'tasks': ['LeetCode 200+', '完善2-3个项目', '复习计算机基础']},
        {'x': 7, 'title': '5-6月\n冲刺期', 'color': COLOR_WARNING,
         'tasks': ['模拟面试', '查漏补缺', '准备简历']},
        {'x': 11, 'title': '7-9月\n投递期', 'color': COLOR_SECONDARY,
         'tasks': ['精准投递', '参加笔试面试', '持续优化']}
    ]

    for stage in stages:
        # 圆点
        circle = Circle((stage['x'], timeline_y), 0.3, color=stage['color'], zorder=3)
        ax.add_patch(circle)

        # 标题
        ax.text(stage['x'], timeline_y + 1, stage['title'], fontproperties=chinese_font,
               fontsize=18, ha='center', va='center', weight='bold', color=stage['color'])

        # 任务列表
        y_offset = timeline_y - 0.8
        for task in stage['tasks']:
            ax.text(stage['x'], y_offset, f'• {task}', fontproperties=chinese_font,
                   fontsize=14, ha='center', va='center', color=COLOR_GRAY)
            y_offset -= 0.5

    # 底部提示
    ax.text(7, 0.5, '从现在开始,制定你的备考计划!', fontproperties=chinese_font,
           fontsize=20, ha='center', va='center', color=COLOR_DANGER, weight='bold')

    plt.tight_layout()
    plt.savefig(f'{OUTPUT_DIR}/备考路线图.png', dpi=100, bbox_inches='tight', facecolor='white')
    plt.close()
    print('✅ 备考路线图生成完成')

def generate_summary():
    """生成5个误区总结图"""
    fig, ax = plt.subplots(figsize=(12, 10), dpi=100, facecolor='white')
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 10)
    ax.axis('off')

    # 标题
    ax.text(6, 9.5, '5个常见误区总结', fontproperties=chinese_font, fontsize=28,
            ha='center', va='center', weight='bold', color=COLOR_PRIMARY)

    # 5个误区
    mistakes = [
        '误区1: 以为百度只要AI方向',
        '误区2: 简历海投就行',
        '误区3: 只刷LeetCode就够了',
        '误区4: 技术过硬就行',
        '误区5: 投递后就万事大吉'
    ]

    y_start = 8
    for i, mistake in enumerate(mistakes):
        y = y_start - i * 1.5

        # 背景框
        rect = FancyBboxPatch((1, y - 0.4), 10, 0.8, boxstyle="round,pad=0.1",
                             facecolor=COLOR_DANGER, alpha=0.1, edgecolor=COLOR_DANGER, linewidth=2)
        ax.add_patch(rect)

        # 文字
        ax.text(1.5, y, f'❌', fontsize=24, ha='center', va='center')
        ax.text(2.5, y, mistake, fontproperties=chinese_font, fontsize=18,
               ha='left', va='center', color=COLOR_GRAY, weight='bold')

    # 底部提示
    ax.text(6, 0.8, '避开这些坑,你就比90%的人更有竞争力!', fontproperties=chinese_font,
           fontsize=20, ha='center', va='center', color=COLOR_SECONDARY, weight='bold')

    plt.tight_layout()
    plt.savefig(f'{OUTPUT_DIR}/误区总结.png', dpi=100, bbox_inches='tight', facecolor='white')
    plt.close()
    print('✅ 误区总结图生成完成')

if __name__ == '__main__':
    print('开始生成配图...')
    print()

    generate_cover()
    generate_position_distribution()
    generate_comparison()
    generate_radar()
    generate_timeline()
    generate_summary()

    print()
    print('🎉 所有配图生成完成!')
    print(f'📁 输出目录: {OUTPUT_DIR}')
