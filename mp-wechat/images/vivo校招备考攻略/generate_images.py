#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch

FONT_PATH = '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
OUT_DIR = '/home/lpzone/auto-claude-writing-agent-pub/mp-wechat/images/vivo校招备考攻略'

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
ANDROID = '#2563eb'
ANDROID_LIGHT = '#dbeafe'
BSP = '#334155'
BSP_LIGHT = '#e2e8f0'
IMAGING = '#06b6d4'
IMAGING_LIGHT = '#cffafe'
TEST = '#0891b2'
TEST_LIGHT = '#e0f2fe'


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
    path = os.path.join(OUT_DIR, filename)
    fig.savefig(path, dpi=100, facecolor=facecolor)
    plt.close(fig)
    print(f'生成完成: {path}')


def gen_cover():
    fig, ax = make_canvas(facecolor=NAVY)
    add_gradient(ax, 0, 12, 0, 6.75, NAVY, '#11355f', z=0)
    add_gradient(ax, 0, 12, 0, 6.75, NAVY_2, NAVY, alpha=0.65, z=1)

    for x in np.arange(0.8, 12, 1.1):
        ax.plot([x, x], [0.3, 6.45], color='#2b4b73', lw=0.6, alpha=0.28, zorder=2)
    for y in np.arange(0.8, 6.6, 0.9):
        ax.plot([0.5, 11.5], [y, y], color='#2b4b73', lw=0.6, alpha=0.20, zorder=2)

    ax.add_patch(patches.Circle((10.6, 5.4), 1.4, facecolor=CYAN, edgecolor='none', alpha=0.08, zorder=1))
    ax.add_patch(patches.Circle((9.8, 1.0), 2.0, facecolor=BLUE, edgecolor='none', alpha=0.10, zorder=1))

    add_chip(ax, 0.85, 5.8, '2026 校招', '#10243f', CYAN, CYAN, fontsize=9.5, width=1.35)
    add_chip(ax, 2.35, 5.8, '岗位地图', '#10243f', SKY, SKY, fontsize=9.5, width=1.35)
    add_chip(ax, 3.85, 5.8, '30 天路线', '#10243f', BLUE, '#93c5fd', fontsize=9.5, width=1.55)

    ax.text(0.85, 5.15, 'vivo 校招', fontproperties=font_bold, fontsize=30, color=WHITE, ha='left', va='top', zorder=5)
    ax.text(0.85, 4.35, '别先乱刷题', fontproperties=font_bold, fontsize=27, color=WHITE, ha='left', va='top', zorder=5)
    ax.text(0.85, 3.65, '先把岗位和节奏拆开', fontproperties=font_bold, fontsize=24, color='#c7d2fe', ha='left', va='top', zorder=5)
    ax.text(0.85, 2.85, '先认岗位，再定节奏，再刷题。', fontproperties=font, fontsize=13.5, color='#cbd5e1', ha='left', va='top', zorder=5)
    ax.text(0.85, 2.45, 'Android / BSP / 影像算法 / 测试数据', fontproperties=font, fontsize=11.5, color='#94a3b8', ha='left', va='top', zorder=5)

    add_round_box(ax, 6.45, 1.18, 3.25, 4.45, '#0b1220', '#334155', radius=0.30, lw=2.0, z=4)
    add_round_box(ax, 7.18, 5.18, 1.8, 0.16, '#233349', '#233349', radius=0.08, lw=0.0, z=5)

    inner_panels = [
        (6.85, 4.35, 2.45, 0.48, '#10243f', '#1d4ed8'),
        (6.85, 3.62, 1.25, 0.42, '#0f2746', '#2563eb'),
        (8.22, 3.62, 1.08, 0.42, '#103149', '#06b6d4'),
        (6.85, 2.78, 2.45, 0.46, '#0f2746', '#38bdf8'),
        (6.85, 1.95, 1.55, 0.42, '#10243f', '#334155'),
        (8.56, 1.95, 0.74, 0.42, '#103149', '#22d3ee'),
    ]
    for x, y, w, h, fc, ec in inner_panels:
        add_round_box(ax, x, y, w, h, fc, ec, radius=0.10, lw=1.0, z=5)

    chip_x, chip_y, chip_w, chip_h = 7.78, 2.55, 1.15, 1.15
    add_round_box(ax, chip_x, chip_y, chip_w, chip_h, '#11283f', CYAN, radius=0.12, lw=1.4, z=6)
    ax.text(chip_x + chip_w / 2, chip_y + chip_h / 2, 'CORE', fontproperties=font_bold, fontsize=12, color=WHITE, ha='center', va='center', zorder=7)
    pin_color = '#67e8f9'
    for offset in np.linspace(0.16, 0.92, 5):
        ax.plot([chip_x - 0.14, chip_x], [chip_y + offset, chip_y + offset], color=pin_color, lw=1.0, zorder=6)
        ax.plot([chip_x + chip_w, chip_x + chip_w + 0.14], [chip_y + offset, chip_y + offset], color=pin_color, lw=1.0, zorder=6)
    for offset in np.linspace(0.16, 0.92, 4):
        ax.plot([chip_x + offset, chip_x + offset], [chip_y - 0.14, chip_y], color=pin_color, lw=1.0, zorder=6)
        ax.plot([chip_x + offset, chip_x + offset], [chip_y + chip_h, chip_y + chip_h + 0.14], color=pin_color, lw=1.0, zorder=6)

    route_specs = [
        ('Android', 4.85, 4.75, '#10243f', BLUE, [(8.35, 3.65), (7.30, 4.55), (6.20, 5.06)]),
        ('BSP', 4.95, 2.10, '#10243f', '#64748b', [(8.35, 2.70), (7.20, 2.50), (6.15, 2.42)]),
        ('影像算法', 10.00, 4.75, '#103149', CYAN, [(8.35, 3.65), (9.20, 4.55), (10.00, 5.06)]),
        ('测试/数据', 9.85, 2.10, '#103149', SKY, [(8.35, 2.70), (9.25, 2.52), (9.85, 2.42)]),
    ]
    for label, x, y, fc, ec, points in route_specs:
        add_round_box(ax, x, y, 1.55, 0.62, fc, ec, radius=0.14, lw=1.2, z=6)
        xs, ys = zip(*points)
        ax.plot(xs, ys, color=ec, lw=1.8, alpha=0.9, zorder=5)
        ax.scatter(xs[-1], ys[-1], s=18, color=ec, zorder=6)
        ax.text(x + 0.78, y + 0.31, label, fontproperties=font_bold, fontsize=10.2, color=WHITE, ha='center', va='center', zorder=7)

    ax.text(7.05, 1.30, '30 天备考路线', fontproperties=font_bold, fontsize=11.2, color=WHITE, ha='left', va='center', zorder=6)
    timeline_x = [7.15, 8.35, 9.55, 10.75]
    timeline_labels = [('W1', '算法'), ('W2', '基础'), ('W3', '项目'), ('W4', '冲刺')]
    ax.plot([timeline_x[0], timeline_x[-1]], [0.92, 0.92], color='#60a5fa', lw=2.2, alpha=0.9, zorder=5)
    for x, (w_label, sub) in zip(timeline_x, timeline_labels):
        ax.add_patch(patches.Circle((x, 0.92), 0.09, facecolor=CYAN, edgecolor=WHITE, lw=0.9, zorder=6))
        ax.text(x, 0.66, w_label, fontproperties=font_bold, fontsize=9.3, color=WHITE, ha='center', zorder=6)
        ax.text(x, 0.42, sub, fontproperties=font, fontsize=8.8, color='#cbd5e1', ha='center', zorder=6)

    ax.text(0.85, 0.42, '公众号头图 | 深蓝 + 天青 + 石墨灰', fontproperties=font, fontsize=10.5, color='#94a3b8', ha='left', va='center', zorder=6)
    save(fig, '01-封面图.png', NAVY)


def draw_track_card(ax, x, title, accent, light_bg, keyword_text, fit_text, focus_text):
    y = 1.00
    w = 2.45
    h = 4.25
    add_round_box(ax, x, y, w, h, light_bg, accent, radius=0.18, lw=1.5, z=2)
    ax.add_patch(patches.Rectangle((x, y + h - 0.72), w, 0.72, facecolor=accent, edgecolor='none', zorder=3))
    ax.text(x + 0.18, y + h - 0.36, title, fontproperties=font_bold, fontsize=13.5, color=WHITE, ha='left', va='center', zorder=4)

    ax.text(x + 0.18, y + 3.22, '关键词', fontproperties=font_bold, fontsize=9.8, color=accent, ha='left', va='top', zorder=4)
    ax.text(x + 0.18, y + 2.95, keyword_text, fontproperties=font, fontsize=9.1, color=GRAPHITE, ha='left', va='top', linespacing=1.40, zorder=4)

    ax.text(x + 0.18, y + 2.15, '适合背景', fontproperties=font_bold, fontsize=9.8, color=accent, ha='left', va='top', zorder=4)
    ax.text(x + 0.18, y + 1.88, fit_text, fontproperties=font, fontsize=9.1, color=GRAPHITE, ha='left', va='top', linespacing=1.40, zorder=4)

    ax.text(x + 0.18, y + 1.10, '核心考点', fontproperties=font_bold, fontsize=9.8, color=accent, ha='left', va='top', zorder=4)
    ax.text(x + 0.18, y + 0.83, focus_text, fontproperties=font, fontsize=9.0, color=GRAPHITE, ha='left', va='top', linespacing=1.38, zorder=4)


def gen_job_map():
    fig, ax = make_canvas(facecolor=OFFWHITE)
    add_gradient(ax, 0, 12, 0, 6.75, '#ffffff', '#f1f5f9', z=0)
    ax.text(0.70, 6.08, 'vivo 的计算机岗，不是一锅炖', fontproperties=font_bold, fontsize=22, color=GRAPHITE, ha='left', va='top')
    ax.text(0.70, 5.68, '按备考视角，更适合拆成 4 条主线。', fontproperties=font, fontsize=11.8, color=SLATE, ha='left', va='top')

    centers = [1.93, 4.58, 7.23, 9.88]
    ax.plot([centers[0], centers[-1]], [5.12, 5.12], color='#94a3b8', lw=1.6, alpha=0.9, zorder=1)
    for cx, color in zip(centers, [ANDROID, BSP, IMAGING, TEST]):
        ax.add_patch(patches.Circle((cx, 5.12), 0.08, facecolor=color, edgecolor=WHITE, lw=0.8, zorder=2))

    draw_track_card(
        ax,
        0.70,
        'Android / 客户端',
        ANDROID,
        ANDROID_LIGHT,
        'Framework\n性能优化\n系统能力',
        '移动端 / 客户端\n项目经验更占优',
        '四大组件\nBinder / IPC\n卡顿与内存问题',
    )
    draw_track_card(
        ax,
        3.35,
        '系统软件 / BSP',
        BSP,
        BSP_LIGHT,
        '驱动 / 设备树\n内核 / 硬件适配',
        '嵌入式 / 底层\n系统背景更匹配',
        '驱动模型\nDTS / 中断机制\n内存管理',
    )
    draw_track_card(
        ax,
        6.00,
        '影像算法 / AI',
        IMAGING,
        IMAGING_LIGHT,
        'ISP / Camera\n图像处理 / 端侧推理',
        'CV / 图像算法\n影像处理背景',
        'ISP 流程\n图像算法\n模型落地部署',
    )
    draw_track_card(
        ax,
        8.65,
        '测试 / 数据 / 通软',
        TEST,
        TEST_LIGHT,
        '自动化 / 数据\n工程实现 / 排障',
        '基础扎实\n工程实践较多',
        'Python / Java\nSQL / 日志分析\n稳定性思维',
    )

    add_round_box(ax, 0.95, 0.28, 10.10, 0.42, '#ffffff', LINE, radius=0.12, lw=1.0, z=2)
    ax.text(6.00, 0.49, '先问自己：我到底想投哪条线？方向没拆开，后面越准备越乱。', fontproperties=font, fontsize=10.5, color=SLATE, ha='center', va='center', zorder=3)
    save(fig, '02-岗位地图图.png', OFFWHITE)


def draw_compare_panel(ax, x, title, accent, light_bg, subtitle, items, footer):
    y = 1.05
    w = 4.85
    h = 4.65
    add_round_box(ax, x, y, w, h, light_bg, accent, radius=0.22, lw=1.8, z=2)
    ax.add_patch(patches.Rectangle((x, y + h - 0.82), w, 0.82, facecolor=accent, edgecolor='none', zorder=3))
    ax.text(x + 0.25, y + h - 0.39, title, fontproperties=font_bold, fontsize=18, color=WHITE, ha='left', va='center', zorder=4)
    ax.text(x + 0.25, y + h - 1.08, subtitle, fontproperties=font, fontsize=11.0, color=GRAPHITE, ha='left', va='top', zorder=4)

    item_y = [4.20, 3.28, 2.36]
    for idx, (yy, item) in enumerate(zip(item_y, items), start=1):
        ax.add_patch(patches.Circle((x + 0.42, yy), 0.13, facecolor=accent, edgecolor='none', zorder=4))
        ax.text(x + 0.42, yy, str(idx), fontproperties=font_bold, fontsize=10, color=WHITE, ha='center', va='center', zorder=5)
        ax.text(x + 0.70, yy, item, fontproperties=font, fontsize=11.0, color=GRAPHITE, ha='left', va='center', zorder=4)

    add_round_box(ax, x + 0.25, 1.42, w - 0.50, 0.72, '#ffffff', accent, radius=0.14, lw=1.2, z=3)
    ax.text(x + w / 2, 1.78, footer, fontproperties=font_bold, fontsize=10.8, color=accent, ha='center', va='center', zorder=4)


def gen_class_compare():
    fig, ax = make_canvas(facecolor=OFFWHITE)
    add_gradient(ax, 0, 12, 0, 6.75, '#ffffff', '#f8fafc', z=0)
    ax.text(6.00, 6.02, '26 届 vs 27 届：同一篇攻略，不同用法', fontproperties=font_bold, fontsize=22, color=GRAPHITE, ha='center', va='top')
    add_chip(ax, 4.70, 5.42, '先看你处在哪个时间点', '#eef2ff', BLUE, BLUE, fontsize=9.5, width=2.60)

    draw_compare_panel(
        ax,
        0.70,
        '26 届',
        BLUE,
        '#eff6ff',
        '更偏短期结果。先补录、先上场、先把缺口补齐。',
        ['看补录机会和当前批次', '简历与项目马上能上场', '高频题 + 岗位专项快速补齐'],
        '目标：尽快提升面试转化率',
    )
    draw_compare_panel(
        ax,
        6.45,
        '27 届',
        CYAN,
        '#ecfeff',
        '更偏提前布局。先定方向，再稳语言，再补对口项目。',
        ['尽早定方向，别平均发力', '先打稳一门主语言', '补一个更贴岗位的项目'],
        '目标：为暑期实习和秋招提前铺路',
    )

    ax.plot([6.00, 6.00], [1.10, 5.55], color='#cbd5e1', lw=1.2, ls='--', zorder=1)
    ax.text(6.00, 0.58, '26 届先补结果，27 届先补方向。', fontproperties=font_bold, fontsize=11.3, color=SLATE, ha='center', va='center')
    save(fig, '03-26届vs27届准备差异图.png', OFFWHITE)


def draw_logic_card(ax, x, accent, light_bg, title, body_lines, footer):
    y = 2.08
    w = 3.00
    h = 2.85
    add_round_box(ax, x, y, w, h, light_bg, accent, radius=0.18, lw=1.6, z=2)
    ax.add_patch(patches.Rectangle((x, y + h - 0.70), w, 0.70, facecolor=accent, edgecolor='none', zorder=3))
    ax.text(x + 0.18, y + h - 0.35, title, fontproperties=font_bold, fontsize=12.6, color=WHITE, ha='left', va='center', zorder=4)
    ax.text(x + 0.18, y + 1.74, body_lines, fontproperties=font, fontsize=10.2, color=GRAPHITE, ha='left', va='top', linespacing=1.45, zorder=4)
    ax.text(x + 0.18, y + 0.36, footer, fontproperties=font_bold, fontsize=9.6, color=accent, ha='left', va='center', zorder=4)


def gen_interview_logic():
    fig, ax = make_canvas(facecolor=OFFWHITE)
    add_gradient(ax, 0, 12, 0, 6.75, '#ffffff', '#f8fafc', z=0)
    ax.text(6.00, 6.02, 'vivo 在筛什么人？', fontproperties=font_bold, fontsize=23, color=GRAPHITE, ha='center', va='top')
    ax.text(6.00, 5.60, '重点不只是“会写代码”，而是这 3 件事能不能落到岗位上。', fontproperties=font, fontsize=11.5, color=SLATE, ha='center', va='top')

    draw_logic_card(
        ax,
        0.70,
        BLUE,
        '#eff6ff',
        '1. 基础要落到岗位上',
        'Android：生命周期 / Binder\nBSP：设备树 / 驱动模型\n同样叫“基础”，追问深度完全不同',
        '岗位匹配度，比泛泛懂一点更重要',
    )
    draw_logic_card(
        ax,
        4.50,
        CYAN,
        '#ecfeff',
        '2. 项目要讲到原理层',
        '不只讲做了什么\n还要讲为什么这么做\n以及底层怎么跑、问题怎么排',
        '能讲到原理层，项目才算真站住',
    )
    draw_logic_card(
        ax,
        8.30,
        SKY,
        '#e0f2fe',
        '3. 算法要边写边讲',
        '思路要说清\n复杂度要说明白\n卡住时也要能继续沟通',
        '别把刷题准备成 silent mode',
    )

    for start_x in [3.75, 7.55]:
        ax.annotate('', xy=(start_x + 0.55, 3.50), xytext=(start_x, 3.50), arrowprops=dict(arrowstyle='->', color=MUTED, lw=1.8), zorder=3)

    add_round_box(ax, 1.15, 0.58, 9.70, 0.48, '#ffffff', LINE, radius=0.12, lw=1.0, z=2)
    ax.text(6.00, 0.82, '岗位匹配度 × 项目深度 × 解释能力 = vivo 技术面更在意的判断组合', fontproperties=font, fontsize=10.6, color=SLATE, ha='center', va='center', zorder=3)
    save(fig, '04-面试筛选逻辑图.png', OFFWHITE)


def gen_algo_priority():
    fig, ax = make_canvas(facecolor=OFFWHITE)
    add_gradient(ax, 0, 12, 0, 6.75, '#ffffff', '#f1f5f9', z=0)
    ax.text(6.00, 6.04, '算法优先级：先刷什么，一眼看明白', fontproperties=font_bold, fontsize=22, color=GRAPHITE, ha='center', va='top')
    ax.text(6.00, 5.66, '不是每天瞎刷 5 道新题，而是先高频、再变形、再限时重写。', fontproperties=font, fontsize=11.4, color=SLATE, ha='center', va='top')

    tiers = [
        (2.55, 4.10, 6.90, 1.02, BLUE, '#eef2ff', WHITE, '第一梯队 · 必须刷熟', ['206 反转', '3 无重复', '102 层序', '快排', '146 LRU']),
        (1.60, 2.78, 8.80, 1.08, CYAN, '#ecfeff', GRAPHITE, '第二梯队 · 强烈推荐补齐', ['142 环链 II', '21 合并链表', '215 第 K 大', '53 最大子序和', '200 岛屿数量']),
        (0.70, 1.20, 10.60, 1.24, '#dbeafe', '#e2e8f0', GRAPHITE, '第三梯队 · 有余力再扩', ['1 两数之和', '56 合并区间', '70 爬楼梯', '64 最小路径和', '20 有效括号', '236 LCA', '226 翻转树', '322 零钱兑换']),
    ]

    for idx, (x, y, w, h, color, chip_bg, text_color, title, labels) in enumerate(tiers):
        add_round_box(ax, x, y, w, h, color, color, radius=0.18, lw=0.0, z=2)
        title_color = WHITE if idx == 0 else (GRAPHITE if idx == 1 else GRAPHITE)
        ax.text(x + w / 2, y + h - 0.28, title, fontproperties=font_bold, fontsize=13, color=title_color, ha='center', va='center', zorder=3)

        if idx < 2:
            chip_x = x + 0.45
            for label in labels:
                chip_w = add_chip(ax, chip_x, y + 0.18, label, chip_bg, WHITE, text_color, fontsize=8.8)
                chip_x += chip_w + 0.14
        else:
            row1 = labels[:4]
            row2 = labels[4:]
            chip_x = x + 0.38
            for label in row1:
                chip_w = add_chip(ax, chip_x, y + 0.50, label, '#ffffff', LINE, GRAPHITE, fontsize=8.5)
                chip_x += chip_w + 0.12
            chip_x = x + 1.10
            for label in row2:
                chip_w = add_chip(ax, chip_x, y + 0.14, label, '#ffffff', LINE, GRAPHITE, fontsize=8.5)
                chip_x += chip_w + 0.12

    add_round_box(ax, 1.10, 0.34, 9.80, 0.46, '#ffffff', LINE, radius=0.12, lw=1.0, z=2)
    ax.text(6.00, 0.57, '刷法建议：高频核心题 → 同类变形 → 限时重写。会做，不等于面试里能稳住。', fontproperties=font, fontsize=10.4, color=SLATE, ha='center', va='center', zorder=3)
    save(fig, '05-算法优先级图.png', OFFWHITE)


def gen_30day_timeline():
    fig, ax = make_canvas(facecolor=OFFWHITE)
    add_gradient(ax, 0, 12, 0, 6.75, '#ffffff', '#f8fafc', z=0)
    ax.text(6.00, 6.04, '30 天备考时间线', fontproperties=font_bold, fontsize=23, color=GRAPHITE, ha='center', va='top')
    ax.text(6.00, 5.66, '先把算法基础盘拉起来，再补专项、练项目表达，最后冲刺复盘。', fontproperties=font, fontsize=11.5, color=SLATE, ha='center', va='top')

    grid_x0 = 2.15
    grid_x1 = 10.95
    scale = (grid_x1 - grid_x0) / 30.0
    rows = [
        ('第 1 周', 1, 7, BLUE, '算法基础盘', '链表 / BFS / 滑窗 / DP'),
        ('第 2 周', 8, 14, CYAN, '通用基础 + 方向专项', 'OS / 网络 + Android/BSP/AI/测试'),
        ('第 3 周', 15, 21, SKY, '项目表达 + 模拟面试', '项目 4 问 + 边写边讲'),
        ('第 4 周', 22, 30, '#0ea5e9', '冲刺复盘', '高频题回刷 + 岗位认知 + 反问'),
    ]
    y_positions = [4.75, 3.70, 2.65, 1.60]

    ax.plot([grid_x0, grid_x1], [5.10, 5.10], color=LINE, lw=1.2, zorder=1)
    for day in [1, 7, 14, 21, 30]:
        x = grid_x0 + (day - 1) * scale
        ax.plot([x, x], [1.10, 5.10], color='#e2e8f0', lw=1.0, ls='--', zorder=1)
        label = f'Day {day}'
        x_text = x if day != 30 else grid_x1
        ax.text(x_text, 5.28, label, fontproperties=font, fontsize=9.6, color=MUTED, ha='center', va='bottom', zorder=2)

    for y, (week, start, end, color, title, desc) in zip(y_positions, rows):
        ax.text(1.20, y, week, fontproperties=font_bold, fontsize=12.2, color=GRAPHITE, ha='left', va='center', zorder=3)
        start_x = grid_x0 + (start - 1) * scale
        width = (end - start + 1) * scale
        add_round_box(ax, start_x, y - 0.24, width, 0.48, color, color, radius=0.12, lw=0.0, z=2)
        ax.text(start_x + 0.18, y + 0.02, title, fontproperties=font_bold, fontsize=11.0, color=WHITE, ha='left', va='center', zorder=3)
        ax.text(start_x + width - 0.18, y - 0.01, desc, fontproperties=font, fontsize=9.0, color=WHITE, ha='right', va='center', zorder=3)

    add_round_box(ax, 0.95, 0.36, 10.10, 0.48, '#ffffff', LINE, radius=0.12, lw=1.0, z=2)
    ax.text(6.00, 0.60, '顺序别反：先高频题，再补基础和专项，再把项目讲顺，最后冲刺查漏补缺。', fontproperties=font, fontsize=10.5, color=SLATE, ha='center', va='center', zorder=3)
    save(fig, '06-30天备考时间线.png', OFFWHITE)


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    print('开始生成 vivo 校招备考攻略配图...')
    gen_cover()
    gen_job_map()
    gen_class_compare()
    gen_interview_logic()
    gen_algo_priority()
    gen_30day_timeline()
    print('全部配图生成完成。')


if __name__ == '__main__':
    main()
