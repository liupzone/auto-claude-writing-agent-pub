#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch

FONT_PATH = '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
OUT_DIR = '/home/lpzone/auto-claude-writing-agent-pub/mp-wechat/images/google校招备考攻略'

font = fm.FontProperties(fname=FONT_PATH)
font_bold = fm.FontProperties(fname=FONT_PATH, weight='bold')

NAVY = '#0b1220'
NAVY_2 = '#111827'
WHITE = '#ffffff'
OFFWHITE = '#f8fafc'
GRAPHITE = '#1f2937'
SLATE = '#64748b'
LINE = '#334155'

GOOGLE_BLUE = '#4285F4'
GOOGLE_RED = '#EA4335'
GOOGLE_YELLOW = '#FBBC05'
GOOGLE_GREEN = '#34A853'
BLUE_LIGHT = '#dbeafe'
RED_LIGHT = '#fee2e2'
YELLOW_LIGHT = '#fef3c7'
GREEN_LIGHT = '#dcfce7'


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
    add_gradient(ax, 0, 12, 0, 6.75, NAVY, '#183250', z=0)
    add_gradient(ax, 0, 12, 0, 6.75, NAVY_2, NAVY, alpha=0.68, z=1)

    for x in np.arange(0.8, 12, 1.1):
        ax.plot([x, x], [0.3, 6.45], color='#29486d', lw=0.6, alpha=0.25, zorder=2)
    for y in np.arange(0.8, 6.6, 0.9):
        ax.plot([0.5, 11.5], [y, y], color='#29486d', lw=0.6, alpha=0.18, zorder=2)

    ax.add_patch(patches.Circle((10.4, 5.5), 1.5, facecolor=GOOGLE_BLUE, edgecolor='none', alpha=0.10, zorder=1))
    ax.add_patch(patches.Circle((9.8, 1.0), 2.1, facecolor=GOOGLE_GREEN, edgecolor='none', alpha=0.08, zorder=1))
    ax.add_patch(patches.Circle((11.2, 2.2), 1.0, facecolor=GOOGLE_YELLOW, edgecolor='none', alpha=0.08, zorder=1))

    add_chip(ax, 0.85, 5.82, '2026/27 届', '#10243f', GOOGLE_BLUE, '#93c5fd', fontsize=9.2, width=1.55)
    add_chip(ax, 2.55, 5.82, 'SWE / ML', '#10243f', GOOGLE_GREEN, '#86efac', fontsize=9.2, width=1.45)
    add_chip(ax, 4.15, 5.82, '30 天路线', '#10243f', GOOGLE_YELLOW, '#fde68a', fontsize=9.2, width=1.55)

    ax.text(0.85, 5.16, 'Google 校招', fontproperties=font_bold, fontsize=29, color=WHITE, ha='left', va='top', zorder=5)
    ax.text(0.85, 4.38, '不是只刷题', fontproperties=font_bold, fontsize=28, color=WHITE, ha='left', va='top', zorder=5)
    ax.text(0.85, 3.65, '题更难只是表面', fontproperties=font_bold, fontsize=23, color='#dbeafe', ha='left', va='top', zorder=5)
    ax.text(0.85, 3.05, '表达 / 裸写代码 / 行为面', fontproperties=font_bold, fontsize=22, color='#dbeafe', ha='left', va='top', zorder=5)
    ax.text(0.85, 2.24, '算法深度 + 过程表达 + 无 IDE 稳定性 + Googleyness', fontproperties=font, fontsize=12.2, color='#cbd5e1', ha='left', va='top', zorder=5)

    add_round_box(ax, 6.55, 1.15, 3.65, 4.60, '#0b1220', '#334155', radius=0.30, lw=2.0, z=4)
    add_round_box(ax, 7.18, 5.17, 2.40, 0.16, '#233349', '#233349', radius=0.08, lw=0.0, z=5)

    panel_specs = [
        (6.95, 4.45, 2.85, 0.46, '#10243f', GOOGLE_BLUE),
        (6.95, 3.72, 1.35, 0.40, '#0f2746', GOOGLE_BLUE),
        (8.45, 3.72, 1.35, 0.40, '#103149', GOOGLE_GREEN),
        (6.95, 2.88, 2.85, 0.46, '#0f2746', GOOGLE_RED),
        (6.95, 2.05, 1.80, 0.40, '#10243f', GOOGLE_YELLOW),
        (8.95, 2.05, 0.85, 0.40, '#103149', GOOGLE_GREEN),
    ]
    for x, y, w, h, fc, ec in panel_specs:
        add_round_box(ax, x, y, w, h, fc, ec, radius=0.10, lw=1.0, z=5)

    cx, cy = 8.38, 2.57
    add_round_box(ax, cx - 0.58, cy - 0.58, 1.16, 1.16, '#11283f', GOOGLE_BLUE, radius=0.12, lw=1.4, z=6)
    ax.text(cx, cy, 'INT', fontproperties=font_bold, fontsize=15, color=WHITE, ha='center', va='center', zorder=7)
    for offset in np.linspace(-0.42, 0.42, 5):
        ax.plot([cx - 0.73, cx - 0.58], [cy + offset, cy + offset], color='#93c5fd', lw=1.0, zorder=6)
        ax.plot([cx + 0.58, cx + 0.73], [cy + offset, cy + offset], color='#86efac', lw=1.0, zorder=6)
    for offset in np.linspace(-0.32, 0.32, 4):
        ax.plot([cx + offset, cx + offset], [cy - 0.73, cy - 0.58], color='#fde68a', lw=1.0, zorder=6)
        ax.plot([cx + offset, cx + offset], [cy + 0.58, cy + 0.73], color='#fca5a5', lw=1.0, zorder=6)

    route_specs = [
        ('算法深度', 5.02, 4.85, '#10243f', GOOGLE_BLUE, [(8.38, 3.60), (7.30, 4.58), (6.18, 5.08)]),
        ('表达过程', 9.72, 4.85, '#103149', GOOGLE_GREEN, [(8.38, 3.60), (9.10, 4.58), (9.72, 5.08)]),
        ('裸写代码', 5.02, 2.08, '#10243f', GOOGLE_YELLOW, [(8.38, 2.76), (7.28, 2.45), (6.18, 2.38)]),
        ('行为面', 9.72, 2.08, '#103149', GOOGLE_RED, [(8.38, 2.76), (9.12, 2.45), (9.72, 2.38)]),
    ]
    for label, x, y, fc, ec, points in route_specs:
        add_round_box(ax, x, y, 1.78, 0.62, fc, ec, radius=0.14, lw=1.2, z=6)
        xs, ys = zip(*points)
        ax.plot(xs, ys, color=ec, lw=1.8, alpha=0.9, zorder=5)
        ax.scatter(xs[-1], ys[-1], s=18, color=ec, zorder=6)
        ax.text(x + 0.89, y + 0.31, label, fontproperties=font_bold, fontsize=10.0, color=WHITE, ha='center', va='center', zorder=7)

    ax.text(7.02, 1.28, '30 天备考路线', fontproperties=font_bold, fontsize=10.8, color=WHITE, ha='left', va='center', zorder=6)
    timeline_x = [7.12, 8.10, 9.08, 10.06]
    timeline_labels = [('W1', '基础'), ('W2', '专项'), ('W3', '分线'), ('W4', '模拟')]
    ax.plot([timeline_x[0], timeline_x[-1]], [0.92, 0.92], color='#93c5fd', lw=2.2, alpha=0.95, zorder=5)
    colors = [GOOGLE_BLUE, GOOGLE_GREEN, GOOGLE_YELLOW, GOOGLE_RED]
    for x, (w_label, sub), c in zip(timeline_x, timeline_labels, colors):
        ax.add_patch(patches.Circle((x, 0.92), 0.09, facecolor=c, edgecolor=WHITE, lw=0.9, zorder=6))
        ax.text(x, 0.66, w_label, fontproperties=font_bold, fontsize=9.2, color=WHITE, ha='center', zorder=6)
        ax.text(x, 0.42, sub, fontproperties=font, fontsize=8.6, color='#cbd5e1', ha='center', zorder=6)

    ax.text(0.85, 0.42, '公众号头图 | 深蓝底 + Google 四色强调 + 信息图式构图', fontproperties=font, fontsize=10.2, color='#94a3b8', ha='left', va='center', zorder=6)
    save(fig, '01-封面图.png', NAVY)


if __name__ == '__main__':
    gen_cover()

