#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch

FONT_PATH = '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
OUT_DIR = '/home/lpzone/auto-claude-writing-agent-pub/mp-wechat/images/微软校招备考攻略'

font = fm.FontProperties(fname=FONT_PATH)
font_bold = fm.FontProperties(fname=FONT_PATH, weight='bold')

NAVY = '#0f172a'
NAVY_2 = '#111827'
BLUE = '#2563eb'
CYAN = '#22d3ee'
SKY = '#38bdf8'
GRAPHITE = '#1f2937'
SLATE = '#475569'
MUTED = '#64748b'
LINE = '#cbd5e1'
WHITE = '#ffffff'
OFFWHITE = '#f8fafc'
MIST = '#e2e8f0'
RED = '#ef4444'
ORANGE = '#f59e0b'
GREEN = '#10b981'
PURPLE = '#8b5cf6'
LIGHT_BLUE = '#dbeafe'
LIGHT_CYAN = '#cffafe'
LIGHT_GRAY = '#e2e8f0'
LIGHT_ORANGE = '#fef3c7'
LIGHT_GREEN = '#d1fae5'
LIGHT_PURPLE = '#ede9fe'


def make_canvas(facecolor=OFFWHITE):
    fig = plt.figure(figsize=(12, 6.75), dpi=100, facecolor=facecolor)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 6.75)
    ax.axis('off')
    return fig, ax


def hex_to_rgb(value):
    value = value.lstrip('#')
    return np.array([int(value[i:i + 2], 16) / 255.0 for i in (0, 2, 4)])


def add_gradient(ax, x0, x1, y0, y1, start_color, end_color, horizontal=False, alpha=1.0, z=0):
    rows, cols = 256, 2
    start_rgb = hex_to_rgb(start_color)
    end_rgb = hex_to_rgb(end_color)
    gradient = np.zeros((rows, cols, 3))
    for i in range(3):
        gradient[:, :, i] = np.linspace(start_rgb[i], end_rgb[i], rows)[:, None]
    if horizontal:
        gradient = np.transpose(gradient, (1, 0, 2))
    ax.imshow(gradient, extent=[x0, x1, y0, y1], origin='lower', aspect='auto', alpha=alpha, zorder=z)


def add_round_box(ax, x, y, w, h, facecolor, edgecolor, radius=0.16, lw=1.4, alpha=1.0, z=2):
    box = FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle=f'round,pad=0.02,rounding_size={radius}',
        linewidth=lw,
        facecolor=facecolor,
        edgecolor=edgecolor,
        alpha=alpha,
        zorder=z,
    )
    ax.add_patch(box)
    return box


def add_chip(ax, x, y, text, facecolor, edgecolor, text_color, fontsize=9.0, width=None, height=0.34, z=4):
    if width is None:
        width = max(0.82, 0.16 * len(text) + 0.38)
    add_round_box(ax, x, y, width, height, facecolor, edgecolor, radius=0.12, lw=1.0, z=z)
    ax.text(
        x + width / 2,
        y + height / 2,
        text,
        fontproperties=font,
        fontsize=fontsize,
        color=text_color,
        ha='center',
        va='center',
        zorder=z + 1,
    )
    return width


def save(fig, filename, facecolor):
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, filename)
    fig.savefig(path, dpi=100, facecolor=facecolor)
    plt.close(fig)
    print(f'生成完成: {path}')


def gen_cover():
    fig, ax = make_canvas(facecolor=NAVY)
    add_gradient(ax, 0, 12, 0, 6.75, NAVY, '#11355f', z=0)
    add_gradient(ax, 0, 12, 0, 6.75, NAVY_2, NAVY, alpha=0.65, z=1)

    for x in np.arange(0.8, 12, 1.1):
        ax.plot([x, x], [0.3, 6.45], color='#2b4b73', lw=0.6, alpha=0.24, zorder=2)
    for y in np.arange(0.8, 6.6, 0.9):
        ax.plot([0.5, 11.5], [y, y], color='#2b4b73', lw=0.6, alpha=0.18, zorder=2)

    ax.add_patch(patches.Circle((10.6, 5.4), 1.4, facecolor=CYAN, edgecolor='none', alpha=0.08, zorder=1))
    ax.add_patch(patches.Circle((9.8, 1.0), 2.0, facecolor=BLUE, edgecolor='none', alpha=0.10, zorder=1))

    add_chip(ax, 0.85, 5.8, '2026/27 届', '#10243f', CYAN, CYAN, fontsize=9.2, width=1.55)
    add_chip(ax, 2.55, 5.8, 'SDE 面试', '#10243f', SKY, SKY, fontsize=9.2, width=1.35)
    add_chip(ax, 4.05, 5.8, '30 天路线', '#10243f', BLUE, '#93c5fd', fontsize=9.2, width=1.55)

    ax.text(0.85, 5.15, '微软校招', fontproperties=font_bold, fontsize=30, color=WHITE, ha='left', va='top', zorder=5)
    ax.text(0.85, 4.35, '不是只刷题', fontproperties=font_bold, fontsize=28, color=WHITE, ha='left', va='top', zorder=5)
    ax.text(0.85, 3.65, '算法是门票', fontproperties=font_bold, fontsize=24, color='#c7d2fe', ha='left', va='top', zorder=5)
    ax.text(0.85, 3.05, '工程师味是加分项', fontproperties=font_bold, fontsize=24, color='#c7d2fe', ha='left', va='top', zorder=5)
    ax.text(0.85, 2.25, '高频题 / OOP / Ring Buffer / BEI / 30天冲刺', fontproperties=font, fontsize=12.4, color='#cbd5e1', ha='left', va='top', zorder=5)

    add_round_box(ax, 6.55, 1.15, 3.55, 4.55, '#0b1220', '#334155', radius=0.30, lw=2.0, z=4)
    add_round_box(ax, 7.20, 5.15, 2.25, 0.16, '#233349', '#233349', radius=0.08, lw=0.0, z=5)

    inner_panels = [
        (6.95, 4.42, 2.80, 0.46, '#10243f', '#1d4ed8'),
        (6.95, 3.70, 1.35, 0.40, '#0f2746', '#2563eb'),
        (8.45, 3.70, 1.30, 0.40, '#103149', '#06b6d4'),
        (6.95, 2.85, 2.80, 0.46, '#0f2746', '#38bdf8'),
        (6.95, 2.05, 1.75, 0.40, '#10243f', '#334155'),
        (8.92, 2.05, 0.83, 0.40, '#103149', '#22d3ee'),
    ]
    for x, y, w, h, fc, ec in inner_panels:
        add_round_box(ax, x, y, w, h, fc, ec, radius=0.10, lw=1.0, z=5)

    cx, cy = 8.35, 2.55
    add_round_box(ax, cx - 0.55, cy - 0.55, 1.10, 1.10, '#11283f', CYAN, radius=0.12, lw=1.4, z=6)
    ax.text(cx, cy, 'SDE', fontproperties=font_bold, fontsize=15, color=WHITE, ha='center', va='center', zorder=7)
    for offset in np.linspace(-0.40, 0.40, 5):
        ax.plot([cx - 0.69, cx - 0.55], [cy + offset, cy + offset], color='#67e8f9', lw=1.0, zorder=6)
        ax.plot([cx + 0.55, cx + 0.69], [cy + offset, cy + offset], color='#67e8f9', lw=1.0, zorder=6)
    for offset in np.linspace(-0.30, 0.30, 4):
        ax.plot([cx + offset, cx + offset], [cy - 0.69, cy - 0.55], color='#67e8f9', lw=1.0, zorder=6)
        ax.plot([cx + offset, cx + offset], [cy + 0.55, cy + 0.69], color='#67e8f9', lw=1.0, zorder=6)

    route_specs = [
        ('算法', 5.15, 4.80, '#10243f', BLUE, [(8.35, 3.60), (7.40, 4.55), (6.30, 5.08)]),
        ('OOP', 5.25, 2.05, '#10243f', '#64748b', [(8.35, 2.72), (7.30, 2.42), (6.25, 2.35)]),
        ('BEI', 9.75, 4.80, '#103149', CYAN, [(8.35, 3.60), (9.10, 4.55), (9.75, 5.08)]),
        ('Ring Buffer', 9.30, 2.05, '#103149', SKY, [(8.35, 2.72), (9.10, 2.42), (9.30, 2.35)]),
    ]
    for label, x, y, fc, ec, points in route_specs:
        add_round_box(ax, x, y, 1.75, 0.62, fc, ec, radius=0.14, lw=1.2, z=6)
        xs, ys = zip(*points)
        ax.plot(xs, ys, color=ec, lw=1.8, alpha=0.9, zorder=5)
        ax.scatter(xs[-1], ys[-1], s=18, color=ec, zorder=6)
        ax.text(x + 0.875, y + 0.31, label, fontproperties=font_bold, fontsize=10.0, color=WHITE, ha='center', va='center', zorder=7)

    ax.text(7.00, 1.28, '30 天备考路线', fontproperties=font_bold, fontsize=10.8, color=WHITE, ha='left', va='center', zorder=6)
    timeline_x = [7.10, 8.10, 9.10, 10.10]
    timeline_labels = [('W1', '算法'), ('W2', '设计'), ('W3', 'BEI'), ('W4', '查漏')]
    ax.plot([timeline_x[0], timeline_x[-1]], [0.92, 0.92], color='#60a5fa', lw=2.2, alpha=0.9, zorder=5)
    for x, (w_label, sub) in zip(timeline_x, timeline_labels):
        ax.add_patch(patches.Circle((x, 0.92), 0.09, facecolor=CYAN, edgecolor=WHITE, lw=0.9, zorder=6))
        ax.text(x, 0.66, w_label, fontproperties=font_bold, fontsize=9.2, color=WHITE, ha='center', zorder=6)
        ax.text(x, 0.42, sub, fontproperties=font, fontsize=8.6, color='#cbd5e1', ha='center', zorder=6)

    ax.text(0.85, 0.42, '公众号头图 | 深蓝 + 天青 + 白色信息图风格', fontproperties=font, fontsize=10.2, color='#94a3b8', ha='left', va='center', zorder=6)
    save(fig, '01-封面图.png', NAVY)


def gen_algorithm_tiers():
    fig, ax = make_canvas(facecolor=OFFWHITE)
    add_gradient(ax, 0, 12, 0, 6.75, '#ffffff', '#f1f5f9', z=0)
    ax.text(0.70, 6.05, '微软 SDE 高频题，不是平均发力', fontproperties=font_bold, fontsize=22, color=GRAPHITE, ha='left', va='top')
    ax.text(0.70, 5.65, '先把第一梯队刷熟，再补第二梯队，第三梯队做重要补充。', fontproperties=font, fontsize=11.5, color=SLATE, ha='left', va='top')

    tiers = [
        ('第一梯队｜必须非常熟', BLUE, LIGHT_BLUE, ['215 第 K 大元素', '236 最近公共祖先', '206 反转链表', '48 旋转图像'], '重点：写得快、讲得清、边界稳'),
        ('第二梯队｜强烈推荐补齐', CYAN, LIGHT_CYAN, ['124 最大路径和', '53 最大子序和', '91 解码方法', '297 序列化反序列化'], '重点：树题 + DP + 设计味'),
        ('第三梯队｜重要补充', ORANGE, LIGHT_ORANGE, ['LRU Cache', '基本计算器', '验证 IP 地址', '三数之和'], '重点：细节会咬人，别只会模板'),
    ]

    y_positions = [4.35, 2.65, 0.95]
    for (title, accent, light_bg, items, footer), y in zip(tiers, y_positions):
        add_round_box(ax, 0.75, y, 10.50, 1.20, light_bg, accent, radius=0.16, lw=1.5, z=2)
        ax.add_patch(patches.Rectangle((0.75, y + 0.86), 10.50, 0.34, facecolor=accent, edgecolor='none', zorder=3))
        ax.text(1.00, y + 1.03, title, fontproperties=font_bold, fontsize=13.2, color=WHITE, ha='left', va='center', zorder=4)
        for i, item in enumerate(items):
            xx = 1.00 + i * 2.45
            add_round_box(ax, xx, y + 0.24, 2.05, 0.40, '#ffffff', accent, radius=0.10, lw=1.0, z=3)
            ax.text(xx + 1.025, y + 0.44, item, fontproperties=font, fontsize=9.3, color=GRAPHITE, ha='center', va='center', zorder=4)
        ax.text(9.70, y + 0.44, footer, fontproperties=font_bold, fontsize=9.4, color=accent, ha='right', va='center', zorder=4)

    ax.text(6.00, 0.32, '刷题目标不是“刷完 200 题求安心”，而是高频题要刷到能讲清楚、写干净、补边界。', fontproperties=font, fontsize=10.4, color=SLATE, ha='center', va='center')
    save(fig, '02-算法梯队图.png', OFFWHITE)


def gen_engineering_checklist():
    fig, ax = make_canvas(facecolor=OFFWHITE)
    add_gradient(ax, 0, 12, 0, 6.75, '#ffffff', '#f8fafc', z=0)
    ax.text(6.00, 6.05, '工程师味：代码是不是可维护', fontproperties=font_bold, fontsize=22, color=GRAPHITE, ha='center', va='top')
    ax.text(6.00, 5.62, '微软不只看你能不能 AC，也看你写出来的代码是不是让人放心。', fontproperties=font, fontsize=11.5, color=SLATE, ha='center', va='top')

    cards = [
        ('① 先讲思路', BLUE, LIGHT_BLUE, '写代码前先讲\n解法和边界'),
        ('② 变量命名', CYAN, LIGHT_CYAN, '别写 a / b / c\n让代码自己会说话'),
        ('③ 边界条件', ORANGE, LIGHT_ORANGE, '空输入 / 重复值 / 越界\n主动补齐'),
        ('④ 复杂度和优化', GREEN, LIGHT_GREEN, '写完后能说明\n复杂度和优化方向'),
    ]
    positions = [(0.85, 3.15), (6.20, 3.15), (0.85, 1.15), (6.20, 1.15)]
    for (title, accent, bg, body), (x, y) in zip(cards, positions):
        add_round_box(ax, x, y, 4.95, 1.55, bg, accent, radius=0.18, lw=1.5, z=2)
        ax.add_patch(patches.Rectangle((x, y + 1.15), 4.95, 0.40, facecolor=accent, edgecolor='none', zorder=3))
        ax.text(x + 0.22, y + 1.34, title, fontproperties=font_bold, fontsize=13, color=WHITE, ha='left', va='center', zorder=4)
        ax.text(x + 0.22, y + 0.58, body, fontproperties=font, fontsize=11.0, color=GRAPHITE, ha='left', va='center', linespacing=1.45, zorder=4)

    add_round_box(ax, 1.10, 0.25, 9.80, 0.48, '#ffffff', LINE, radius=0.12, lw=1.0, z=2)
    ax.text(6.00, 0.49, '一句话版：高频题刷对了是“会做题”，代码写干净了才更像“能进团队写项目的人”。', fontproperties=font, fontsize=10.2, color=SLATE, ha='center', va='center')
    save(fig, '03-工程师味自查清单.png', OFFWHITE)


def gen_oop_modules():
    fig, ax = make_canvas(facecolor=OFFWHITE)
    add_gradient(ax, 0, 12, 0, 6.75, '#ffffff', '#f1f5f9', z=0)
    ax.text(6.00, 6.02, 'OOP 设计题：别把所有逻辑塞进一个类里', fontproperties=font_bold, fontsize=22, color=GRAPHITE, ha='center', va='top')
    ax.text(6.00, 5.60, '用 Cache / 调度器练拆分：职责边界清楚，比“写得短”更重要。', fontproperties=font, fontsize=11.5, color=SLATE, ha='center', va='top')

    center_x, center_y = 6.00, 3.25
    add_round_box(ax, center_x - 1.25, center_y - 0.55, 2.50, 1.10, '#dbeafe', BLUE, radius=0.16, lw=1.8, z=3)
    ax.text(center_x, center_y + 0.12, 'Cache / 调度器', fontproperties=font_bold, fontsize=15, color=GRAPHITE, ha='center', va='center', zorder=4)
    ax.text(center_x, center_y - 0.18, '核心对象', fontproperties=font, fontsize=10, color=SLATE, ha='center', va='center', zorder=4)

    modules = [
        ('Storage', 1.25, 3.95, BLUE, LIGHT_BLUE, '存储读写'),
        ('Eviction Policy', 8.35, 3.95, ORANGE, LIGHT_ORANGE, '淘汰策略'),
        ('Expiration Policy', 1.25, 1.55, CYAN, LIGHT_CYAN, '过期机制'),
        ('Metrics', 8.35, 1.55, PURPLE, LIGHT_PURPLE, '命中率统计'),
    ]
    for title, x, y, accent, bg, sub in modules:
        add_round_box(ax, x, y, 2.40, 1.05, bg, accent, radius=0.16, lw=1.5, z=2)
        ax.text(x + 1.20, y + 0.62, title, fontproperties=font_bold, fontsize=12.2, color=GRAPHITE, ha='center', va='center', zorder=4)
        ax.text(x + 1.20, y + 0.30, sub, fontproperties=font, fontsize=9.5, color=SLATE, ha='center', va='center', zorder=4)

    arrows = [
        ((3.65, 4.45), (4.75, 3.75)),
        ((8.35, 4.45), (7.25, 3.75)),
        ((3.65, 2.05), (4.75, 2.75)),
        ((8.35, 2.05), (7.25, 2.75)),
    ]
    for (x1, y1), (x2, y2) in arrows:
        ax.annotate('', xy=(x2, y2), xytext=(x1, y1), arrowprops=dict(arrowstyle='->', color=MUTED, lw=1.8), zorder=3)

    ax.text(6.00, 0.55, '你要让面试官感觉：以后要换淘汰策略、加过期时间、补统计指标，这套结构还能接得住。', fontproperties=font, fontsize=10.1, color=SLATE, ha='center', va='center')
    save(fig, '04-OOP拆分图.png', OFFWHITE)


def gen_ring_buffer():
    fig, ax = make_canvas(facecolor=OFFWHITE)
    add_gradient(ax, 0, 12, 0, 6.75, '#ffffff', '#f8fafc', z=0)
    ax.text(6.00, 6.02, 'Ring Buffer：很像“我会写一个小组件”', fontproperties=font_bold, fontsize=22, color=GRAPHITE, ha='center', va='top')
    ax.text(6.00, 5.60, '固定容量、head / tail、满空判断、线程安全追问，这些都比题面更像工程。', fontproperties=font, fontsize=11.3, color=SLATE, ha='center', va='top')

    cx, cy, r = 4.10, 3.00, 1.45
    angles = np.linspace(np.pi / 2, np.pi / 2 - 2 * np.pi, 8, endpoint=False)
    labels = ['0', '1', '2', '3', '4', '5', '6', '7']
    for i, ang in enumerate(angles):
        x = cx + r * np.cos(ang)
        y = cy + r * np.sin(ang)
        fill = '#dbeafe' if i in [1, 2, 3, 4] else '#ffffff'
        edge = BLUE if i in [1, 2, 3, 4] else LINE
        ax.add_patch(patches.Circle((x, y), 0.34, facecolor=fill, edgecolor=edge, lw=1.5, zorder=2))
        ax.text(x, y, labels[i], fontproperties=font_bold, fontsize=12, color=GRAPHITE, ha='center', va='center', zorder=3)

    ax.text(cx, cy, 'buffer', fontproperties=font_bold, fontsize=16, color=SLATE, ha='center', va='center', zorder=3)
    ax.annotate('head', xy=(cx + r * np.cos(angles[1]), cy + r * np.sin(angles[1]) + 0.38), xytext=(1.45, 4.55), fontproperties=font_bold, fontsize=11, color=CYAN, arrowprops=dict(arrowstyle='->', color=CYAN, lw=1.8), zorder=4)
    ax.annotate('tail', xy=(cx + r * np.cos(angles[5]), cy + r * np.sin(angles[5]) - 0.38), xytext=(1.25, 1.25), fontproperties=font_bold, fontsize=11, color=ORANGE, arrowprops=dict(arrowstyle='->', color=ORANGE, lw=1.8), zorder=4)

    add_round_box(ax, 7.00, 3.70, 3.95, 1.45, LIGHT_BLUE, BLUE, radius=0.18, lw=1.5, z=2)
    ax.text(7.22, 4.82, '基础版本要处理', fontproperties=font_bold, fontsize=13.0, color=BLUE, ha='left', va='top', zorder=3)
    ax.text(7.22, 4.35, '1. 固定容量数组\n2. 入队 / 出队的取模移动\n3. 满和空怎么判断', fontproperties=font, fontsize=10.4, color=GRAPHITE, ha='left', va='top', linespacing=1.45, zorder=3)

    add_round_box(ax, 7.00, 1.35, 3.95, 1.65, LIGHT_ORANGE, ORANGE, radius=0.18, lw=1.5, z=2)
    ax.text(7.22, 2.70, '面试追问通常在这', fontproperties=font_bold, fontsize=13.0, color=ORANGE, ha='left', va='top', zorder=3)
    ax.text(7.22, 2.22, '1. 不用 size 能否判断满？\n2. 多线程 enqueue / dequeue 怎么办？\n3. 做时间窗口统计时如何过期？', fontproperties=font, fontsize=10.1, color=GRAPHITE, ha='left', va='top', linespacing=1.42, zorder=3)
    save(fig, '05-RingBuffer示意图.png', OFFWHITE)


def gen_30day_plan():
    fig, ax = make_canvas(facecolor=OFFWHITE)
    add_gradient(ax, 0, 12, 0, 6.75, '#ffffff', '#f8fafc', z=0)
    ax.text(6.00, 6.05, '微软 SDE 30 天备考路线图', fontproperties=font_bold, fontsize=22, color=GRAPHITE, ha='center', va='top')
    ax.text(6.00, 5.63, '适合已经刷过 100~150 题、准备做一轮冲刺的人。', fontproperties=font, fontsize=11.3, color=SLATE, ha='center', va='top')

    phases = [
        ('第 1 周', '高频算法题', 'Top 20 先过一遍\n树 / 链表 / 数组矩阵优先', BLUE, LIGHT_BLUE, 0.90),
        ('第 2 周', 'OOP 和设计题', '停车场 / 调度器 / Cache\nLRU / Ring Buffer', CYAN, LIGHT_CYAN, 3.65),
        ('第 3 周', 'BEI 和模拟面试', '4 类故事按 STAR 准备\n至少做两次模拟', ORANGE, LIGHT_ORANGE, 6.40),
        ('第 4 周', '查漏补缺', '二刷第一梯队\n补 OS / 网络 / DB 基础', GREEN, LIGHT_GREEN, 9.15),
    ]

    ax.plot([1.00, 10.90], [2.10, 2.10], color=LINE, lw=2.2, zorder=1)
    for week, title, body, accent, bg, x in phases:
        ax.add_patch(patches.Circle((x + 0.55, 2.10), 0.12, facecolor=accent, edgecolor=WHITE, lw=0.8, zorder=3))
        add_round_box(ax, x, 2.55, 2.10, 2.15, bg, accent, radius=0.18, lw=1.5, z=2)
        ax.add_patch(patches.Rectangle((x, 4.28), 2.10, 0.42, facecolor=accent, edgecolor='none', zorder=3))
        ax.text(x + 0.18, 4.49, week, fontproperties=font_bold, fontsize=12.2, color=WHITE, ha='left', va='center', zorder=4)
        ax.text(x + 0.18, 3.95, title, fontproperties=font_bold, fontsize=12.5, color=GRAPHITE, ha='left', va='top', zorder=4)
        ax.text(x + 0.18, 3.22, body, fontproperties=font, fontsize=10.0, color=SLATE, ha='left', va='top', linespacing=1.45, zorder=4)

    add_round_box(ax, 1.20, 0.45, 9.60, 0.52, '#ffffff', LINE, radius=0.12, lw=1.0, z=2)
    ax.text(6.00, 0.71, '最后 2 天别再疯狂开新题。复盘做过的题，准备好面试环境，保证睡眠。', fontproperties=font, fontsize=10.2, color=SLATE, ha='center', va='center')
    save(fig, '06-30天备考路线图.png', OFFWHITE)


def main():
    gen_cover()
    gen_algorithm_tiers()
    gen_engineering_checklist()
    gen_oop_modules()
    gen_ring_buffer()
    gen_30day_plan()
    print('全部图片生成完成')


if __name__ == '__main__':
    main()
