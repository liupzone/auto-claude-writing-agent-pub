#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
生成美团、腾讯、字节校招对比配图
"""

import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import matplotlib.patches as patches
import numpy as np

# 设置中文字体
chinese_font = fm.FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')

# 颜色方案
colors = {
    'bytedance': '#0066FF',  # 字节蓝
    'tencent': '#00A870',    # 腾讯绿
    'meituan': '#FFD100',    # 美团黄
    'bg': '#F8F9FA',
    'text': '#202124',
    'text_light': '#5F6368'
}

# ============================================
# 图1: 封面图
# ============================================
def generate_cover():
    fig = plt.figure(figsize=(16, 9), dpi=100, facecolor='white')
    ax = fig.add_subplot(111)
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 9)
    ax.axis('off')

    # 背景渐变（使用矩形模拟）
    for i in range(100):
        alpha = 0.05 + (i / 100) * 0.15
        rect = patches.Rectangle((0, i*0.09), 16, 0.09,
                                 facecolor='#E8F0FE', alpha=alpha,
                                 edgecolor='none')
        ax.add_patch(rect)

    # 主标题
    ax.text(8, 6.5, '美团、腾讯、字节怎么选？',
            fontproperties=chinese_font, fontsize=48,
            ha='center', va='center', weight='bold',
            color=colors['text'])

    # 副标题
    ax.text(8, 5.5, '3个真实案例告诉你答案',
            fontproperties=chinese_font, fontsize=32,
            ha='center', va='center',
            color=colors['text_light'])

    # 三家公司标识（使用色块+文字）
    companies = [
        ('字节跳动', colors['bytedance'], 3),
        ('腾讯', colors['tencent'], 8),
        ('美团', colors['meituan'], 13)
    ]

    for name, color, x in companies:
        # 色块
        circle = patches.Circle((x, 3), 0.6, facecolor=color, edgecolor='white', linewidth=3)
        ax.add_patch(circle)
        # 公司名
        ax.text(x, 1.8, name, fontproperties=chinese_font, fontsize=24,
                ha='center', va='center', color=colors['text'])

    # 底部标签
    ax.text(8, 0.8, '2026校招季 | 薪资对比 | 工作节奏 | 成长路径',
            fontproperties=chinese_font, fontsize=18,
            ha='center', va='center',
            color=colors['text_light'])

    plt.tight_layout()
    plt.savefig('封面图.png', dpi=100, bbox_inches='tight', facecolor='white')
    plt.close()
    print("✅ 封面图生成完成")

# ============================================
# 图2: 薪资对比柱状图
# ============================================
def generate_salary_comparison():
    fig, ax = plt.subplots(figsize=(12, 8), dpi=100, facecolor='white')

    # 数据
    categories = ['普通岗位', 'SP岗位', 'SSP岗位']
    bytedance = [42, 53, 65]
    tencent = [37.5, 47.5, 60]
    meituan = [35.6, 43.4, 54]

    x = np.arange(len(categories))
    width = 0.25

    # 绘制柱状图
    bars1 = ax.bar(x - width, bytedance, width, label='字节跳动',
                   color=colors['bytedance'], alpha=0.9)
    bars2 = ax.bar(x, tencent, width, label='腾讯',
                   color=colors['tencent'], alpha=0.9)
    bars3 = ax.bar(x + width, meituan, width, label='美团',
                   color=colors['meituan'], alpha=0.9)

    # 在柱子上添加数值
    for bars in [bars1, bars2, bars3]:
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{height}w',
                   ha='center', va='bottom', fontsize=11,
                   fontproperties=chinese_font)

    # 设置标签和标题
    ax.set_xlabel('岗位等级', fontproperties=chinese_font, fontsize=14, weight='bold')
    ax.set_ylabel('年包（万元）', fontproperties=chinese_font, fontsize=14, weight='bold')
    ax.set_title('2026届校招薪资对比（985硕士，后端开发）',
                fontproperties=chinese_font, fontsize=18, weight='bold', pad=20)
    ax.set_xticks(x)
    ax.set_xticklabels(categories, fontproperties=chinese_font, fontsize=12)

    # 设置y轴刻度
    ax.set_ylim(0, 75)
    ax.set_yticks(range(0, 80, 10))
    ax.yaxis.set_tick_params(labelsize=11)

    # 图例
    ax.legend(prop=chinese_font, fontsize=12, loc='upper left')

    # 网格
    ax.grid(axis='y', alpha=0.3, linestyle='--')
    ax.set_axisbelow(True)

    # 背景色
    ax.set_facecolor('#FAFAFA')

    plt.tight_layout()
    plt.savefig('薪资对比图.png', dpi=100, bbox_inches='tight', facecolor='white')
    plt.close()
    print("✅ 薪资对比图生成完成")

# ============================================
# 图3: 工作节奏对比图
# ============================================
def generate_work_schedule():
    fig, ax = plt.subplots(figsize=(12, 6), dpi=100, facecolor='white')

    # 数据
    companies = ['字节跳动', '腾讯', '美团']
    start_times = [10, 10, 10]
    end_times = [22, 21, 20]
    company_colors = [colors['bytedance'], colors['tencent'], colors['meituan']]

    y_positions = [2, 1, 0]

    # 绘制时间轴
    for i, (company, start, end, color) in enumerate(zip(companies, start_times, end_times, company_colors)):
        y = y_positions[i]

        # 工作时间段
        ax.barh(y, end - start, left=start, height=0.6,
               color=color, alpha=0.8, edgecolor='white', linewidth=2)

        # 公司名称
        ax.text(8, y, company, fontproperties=chinese_font, fontsize=14,
               ha='left', va='center', weight='bold', color='white')

        # 时间标注
        ax.text(start - 0.5, y, f'{start}:00', fontproperties=chinese_font,
               fontsize=11, ha='right', va='center', color=colors['text_light'])
        ax.text(end + 0.5, y, f'{end}:00', fontproperties=chinese_font,
               fontsize=11, ha='left', va='center', color=colors['text_light'])

        # 工作时长
        hours = end - start
        ax.text(start + (end - start) / 2, y - 0.5, f'{hours}小时/天',
               fontproperties=chinese_font, fontsize=10,
               ha='center', va='center', color=colors['text_light'])

    # 设置标题
    ax.set_title('工作节奏对比（早X晚Y，一周5天）',
                fontproperties=chinese_font, fontsize=18, weight='bold', pad=20)

    # 设置x轴
    ax.set_xlim(8, 24)
    ax.set_xticks(range(8, 25, 2))
    ax.set_xticklabels([f'{h}:00' for h in range(8, 25, 2)], fontsize=10)
    ax.set_xlabel('时间', fontproperties=chinese_font, fontsize=12)

    # 隐藏y轴
    ax.set_yticks([])
    ax.set_ylim(-1, 3)

    # 网格
    ax.grid(axis='x', alpha=0.3, linestyle='--')
    ax.set_axisbelow(True)

    # 背景色
    ax.set_facecolor('#FAFAFA')

    plt.tight_layout()
    plt.savefig('工作节奏对比图.png', dpi=100, bbox_inches='tight', facecolor='white')
    plt.close()
    print("✅ 工作节奏对比图生成完成")

# ============================================
# 图4: 核心差异雷达图
# ============================================
def generate_radar_chart():
    fig = plt.figure(figsize=(10, 10), dpi=100, facecolor='white')
    ax = fig.add_subplot(111, projection='polar')

    # 数据
    categories = ['薪资水平', '工作强度', '成长速度', '晋升速度', '稳定性', '福利待遇']
    N = len(categories)

    # 各公司评分（1-5星）
    bytedance = [5, 5, 5, 4, 3, 5]
    tencent = [4, 3, 3, 3, 5, 4]
    meituan = [3, 4, 4, 5, 4, 4]

    # 角度
    angles = [n / float(N) * 2 * np.pi for n in range(N)]
    bytedance += bytedance[:1]
    tencent += tencent[:1]
    meituan += meituan[:1]
    angles += angles[:1]

    # 绘制
    ax.plot(angles, bytedance, 'o-', linewidth=2, label='字节跳动',
           color=colors['bytedance'], markersize=8)
    ax.fill(angles, bytedance, alpha=0.15, color=colors['bytedance'])

    ax.plot(angles, tencent, 'o-', linewidth=2, label='腾讯',
           color=colors['tencent'], markersize=8)
    ax.fill(angles, tencent, alpha=0.15, color=colors['tencent'])

    ax.plot(angles, meituan, 'o-', linewidth=2, label='美团',
           color=colors['meituan'], markersize=8)
    ax.fill(angles, meituan, alpha=0.15, color=colors['meituan'])

    # 设置标签
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(categories, fontproperties=chinese_font, fontsize=12)

    # 设置y轴
    ax.set_ylim(0, 5)
    ax.set_yticks([1, 2, 3, 4, 5])
    ax.set_yticklabels(['⭐', '⭐⭐', '⭐⭐⭐', '⭐⭐⭐⭐', '⭐⭐⭐⭐⭐'], fontsize=10)

    # 标题
    ax.set_title('三家公司核心差异对比', fontproperties=chinese_font,
                fontsize=18, weight='bold', pad=30)

    # 图例
    ax.legend(prop=chinese_font, fontsize=12, loc='upper right', bbox_to_anchor=(1.3, 1.1))

    # 网格
    ax.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig('核心差异雷达图.png', dpi=100, bbox_inches='tight', facecolor='white')
    plt.close()
    print("✅ 核心差异雷达图生成完成")

# ============================================
# 主函数
# ============================================
if __name__ == '__main__':
    print("开始生成配图...")
    generate_cover()
    generate_salary_comparison()
    generate_work_schedule()
    generate_radar_chart()
    print("\n✅ 所有配图生成完成！")
    print("生成的文件：")
    print("  - 封面图.png")
    print("  - 薪资对比图.png")
    print("  - 工作节奏对比图.png")
    print("  - 核心差异雷达图.png")
