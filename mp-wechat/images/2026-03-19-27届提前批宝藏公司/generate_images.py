#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import matplotlib.patches as patches
import numpy as np

chinese_font = fm.FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')

COLORS = {
    'blue': '#1a73e8',
    'blue2': '#4285f4',
    'cyan': '#00acc1',
    'green': '#34a853',
    'yellow': '#fbbc04',
    'orange': '#ff8f00',
    'red': '#ea4335',
    'text': '#202124',
    'muted': '#5f6368',
    'bg': '#f7faff',
    'card': '#ffffff',
    'border': '#dbe7ff',
}


def add_round_rect(ax, xy, w, h, fc, ec='none', lw=1.5, radius=0.15, alpha=1.0):
    rect = patches.FancyBboxPatch(
        xy, w, h,
        boxstyle=patches.BoxStyle('Round', pad=0.02, rounding_size=radius),
        linewidth=lw, facecolor=fc, edgecolor=ec, alpha=alpha
    )
    ax.add_patch(rect)
    return rect


def generate_cover():
    fig = plt.figure(figsize=(16, 9), dpi=100, facecolor='white')
    ax = fig.add_subplot(111)
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 9)
    ax.axis('off')

    for i in range(120):
        alpha = 0.02 + i * 0.0018
        color = '#eef5ff' if i % 2 == 0 else '#e8f2ff'
        ax.add_patch(patches.Rectangle((0, i * 0.075), 16, 0.075, facecolor=color, edgecolor='none', alpha=alpha))

    ax.add_patch(patches.Circle((13.5, 7.4), 1.3, color='#d9ecff', alpha=0.8))
    ax.add_patch(patches.Circle((2.0, 1.5), 1.0, color='#e7f7ff', alpha=0.9))

    add_round_rect(ax, (0.9, 0.9), 14.2, 7.2, COLORS['card'], ec=COLORS['border'], lw=2, radius=0.28)

    ax.text(1.5, 7.15, '27届同学们，千万别错过！', fontproperties=chinese_font,
            fontsize=32, weight='bold', color=COLORS['text'], ha='left', va='center')
    ax.text(1.5, 6.25, '那些“提前批”等同于“多一次机会”的宝藏公司', fontproperties=chinese_font,
            fontsize=22, weight='bold', color=COLORS['blue'], ha='left', va='center')

    ax.text(1.5, 5.35, '别死等“提前批”三个字', fontproperties=chinese_font,
            fontsize=18, color=COLORS['muted'], ha='left', va='center')
    ax.text(1.5, 4.85, '很多公司的第一轮机会，3月就已经开始了', fontproperties=chinese_font,
            fontsize=18, color=COLORS['muted'], ha='left', va='center')

    tags = [
        ('前置机会', COLORS['blue']),
        ('暑期实习', COLORS['green']),
        ('转正实习', COLORS['orange']),
        ('提前上桌', COLORS['cyan']),
    ]
    x = 1.5
    for label, color in tags:
        add_round_rect(ax, (x, 3.95), 1.9, 0.58, color, radius=0.12, alpha=0.95)
        ax.text(x + 0.95, 4.24, label, fontproperties=chinese_font, fontsize=12,
                color='white', ha='center', va='center', weight='bold')
        x += 2.15

    companies = [
        ('华为', COLORS['blue']), ('百度', COLORS['green']), ('字节', COLORS['cyan']),
        ('PDD', COLORS['orange']), ('腾讯', '#00A870'), ('美团', '#FFD100')
    ]
    start_x = 1.5
    for i, (name, color) in enumerate(companies):
        cx = start_x + i * 1.9
        add_round_rect(ax, (cx, 2.5), 1.45, 0.82, '#ffffff', ec=color, lw=2, radius=0.12)
        ax.text(cx + 0.72, 2.92, name, fontproperties=chinese_font, fontsize=16,
                color=COLORS['text'], ha='center', va='center', weight='bold')

    add_round_rect(ax, (10.8, 2.0), 3.2, 3.8, '#f4f9ff', ec=COLORS['border'], lw=1.8, radius=0.18)
    ax.text(11.2, 5.35, '为什么它等于', fontproperties=chinese_font, fontsize=15,
            color=COLORS['muted'], ha='left', va='center')
    ax.text(11.2, 4.85, '“多一次机会”？', fontproperties=chinese_font, fontsize=22,
            color=COLORS['text'], ha='left', va='center', weight='bold')
    points = ['更早拿反馈', '更早试错', '更早进人才池', '秋招前先预演']
    y = 4.0
    for idx, p in enumerate(points, start=1):
        ax.add_patch(patches.Circle((11.4, y), 0.12, color=COLORS['blue']))
        ax.text(11.75, y, p, fontproperties=chinese_font, fontsize=14,
                color=COLORS['text'], ha='left', va='center')
        y -= 0.55

    ax.text(1.5, 1.45, '计算机类校招生｜截至 2026-03-20 公开信息整理', fontproperties=chinese_font,
            fontsize=13, color=COLORS['muted'], ha='left', va='center')

    plt.tight_layout()
    plt.savefig('封面图.png', dpi=100, bbox_inches='tight', facecolor='white')
    plt.close()


def generate_layers_chart():
    fig = plt.figure(figsize=(10.8, 13.5), dpi=100, facecolor='white')
    ax = fig.add_subplot(111)
    ax.set_xlim(0, 10.8)
    ax.set_ylim(0, 13.5)
    ax.axis('off')

    ax.add_patch(patches.Rectangle((0, 0), 10.8, 13.5, facecolor=COLORS['bg'], edgecolor='none'))
    ax.text(0.8, 12.75, '27届前置机会，先盯这 3 层', fontproperties=chinese_font,
            fontsize=24, weight='bold', color=COLORS['text'], ha='left')
    ax.text(0.8, 12.15, '别只看“提前批”命名，先看机会有没有开始', fontproperties=chinese_font,
            fontsize=12.5, color=COLORS['muted'], ha='left')

    layers = [
        ('第一层｜官方已经明确启动', ['华为', '百度', '字节跳动', '拼多多 PDD'], COLORS['blue'], 8.7, 3.0),
        ('第二层｜官方入口明确，公开同步信息已出现', ['腾讯', '美团'], COLORS['cyan'], 5.25, 2.55),
        ('第三层｜已出现招募信号，建议高频盯官网', ['快手', '京东'], COLORS['green'], 2.0, 2.25),
    ]

    widths = [9.0, 7.2, 5.6]
    xs = [0.9, 1.8, 2.6]

    for idx, (title, names, color, y, h) in enumerate(layers):
        w = widths[idx]
        x = xs[idx]
        add_round_rect(ax, (x, y), w, h, color, ec='none', lw=0, radius=0.2, alpha=0.96)
        ax.text(x + 0.4, y + h - 0.55, title, fontproperties=chinese_font,
                fontsize=16, weight='bold', color='white', ha='left', va='center')
        tag_y = y + h - 1.45
        tag_x = x + 0.45
        for name in names:
            add_round_rect(ax, (tag_x, tag_y), 1.8 if len(name) <= 3 else 2.3, 0.62, '#ffffff', ec='none', radius=0.1)
            ax.text(tag_x + (0.9 if len(name) <= 3 else 1.15), tag_y + 0.31, name, fontproperties=chinese_font,
                    fontsize=12, color=color, ha='center', va='center', weight='bold')
            tag_x += 2.05 if len(name) <= 3 else 2.55
            if tag_x > x + w - 2.2:
                tag_x = x + 0.45
                tag_y -= 0.8

    ax.text(0.9, 0.95, '结论：3月阶段最该盯的是“前置机会”，而不是只等“提前批”按钮出现',
            fontproperties=chinese_font, fontsize=12.5, color=COLORS['muted'], ha='left')

    plt.tight_layout()
    plt.savefig('三层机会结构图.png', dpi=100, bbox_inches='tight', facecolor='white')
    plt.close()


def generate_actions_chart():
    fig = plt.figure(figsize=(10.8, 13.5), dpi=100, facecolor='white')
    ax = fig.add_subplot(111)
    ax.set_xlim(0, 10.8)
    ax.set_ylim(0, 13.5)
    ax.axis('off')

    ax.add_patch(patches.Rectangle((0, 0), 10.8, 13.5, facecolor='white', edgecolor='none'))
    ax.text(0.8, 12.75, '27届同学，现在就能做的 5 件事', fontproperties=chinese_font,
            fontsize=23, weight='bold', color=COLORS['text'], ha='left')
    ax.text(0.8, 12.15, '别只收藏，先把动作做起来', fontproperties=chinese_font,
            fontsize=12.5, color=COLORS['muted'], ha='left')

    items = [
        ('01', '做一张前置机会表', '记录公司、岗位、入口、截止时间和投递状态'),
        ('02', '先定主方向，再投公司', '后端、算法、前端、测试、客户端不要混着准备'),
        ('03', '现在就改简历', '主项目、亮点、成果和技术栈要一一对应'),
        ('04', '投完一定复盘', '笔试、面试、追问点都记下来，秋招还会再见'),
        ('05', '养成看官网的习惯', '官网才是岗位变化和批次更新的第一现场'),
    ]
    card_colors = [COLORS['blue'], COLORS['cyan'], COLORS['green'], COLORS['orange'], COLORS['blue2']]

    y = 10.85
    for i, (num, title, desc) in enumerate(items):
        add_round_rect(ax, (0.8, y), 9.2, 1.55, '#f8fbff', ec=COLORS['border'], lw=1.6, radius=0.16)
        add_round_rect(ax, (1.05, y + 0.27), 1.1, 1.0, card_colors[i], radius=0.14)
        ax.text(1.6, y + 0.77, num, fontproperties=chinese_font, fontsize=16,
                color='white', ha='center', va='center', weight='bold')
        ax.text(2.45, y + 1.02, title, fontproperties=chinese_font, fontsize=16,
                color=COLORS['text'], ha='left', va='center', weight='bold')
        ax.text(2.45, y + 0.55, desc, fontproperties=chinese_font, fontsize=11.5,
                color=COLORS['muted'], ha='left', va='center')
        y -= 2.05

    ax.text(0.8, 1.0, '动作越早，秋招越不容易被打得措手不及。', fontproperties=chinese_font,
            fontsize=13, color=COLORS['muted'], ha='left')

    plt.tight_layout()
    plt.savefig('5件事行动清单.png', dpi=100, bbox_inches='tight', facecolor='white')
    plt.close()


if __name__ == '__main__':
    generate_cover()
    generate_layers_chart()
    generate_actions_chart()
    print('Images generated successfully.')
