#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
from matplotlib.patches import FancyBboxPatch, Circle, Rectangle, FancyArrowPatch
from matplotlib.colors import LinearSegmentedColormap

plt.rcParams['axes.unicode_minus'] = False

FONT_PATH = '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
font = fm.FontProperties(fname=FONT_PATH)
font_bold = fm.FontProperties(fname=FONT_PATH, weight='bold')

OUTPUT_DIR = '/home/lpzone/auto-claude-writing-agent-pub/mp-wechat/images/双非逆袭腾讯补差公式'
os.makedirs(OUTPUT_DIR, exist_ok=True)

BLUE = '#0052D9'
CYAN = '#39C2FF'
NAVY = '#12233D'
DARK = '#0A1424'
LIGHT_BG = '#F6F8FC'
WHITE = '#FFFFFF'
TEXT = '#102A43'
SUBTEXT = '#5B708B'
BORDER = '#D9E2EC'
RED = '#E85D75'
GOLD = '#F4B740'
GREEN = '#1ABC9C'
PURPLE = '#6C63FF'
CARD = '#14263F'


def save(fig, filename, facecolor=WHITE):
    path = os.path.join(OUTPUT_DIR, filename)
    fig.savefig(path, dpi=110, bbox_inches='tight', facecolor=facecolor)
    plt.close(fig)
    print(f'OK {filename}')


def set_canvas(fig, width, height):
    ax = fig.add_subplot(111)
    ax.set_xlim(0, width)
    ax.set_ylim(0, height)
    ax.axis('off')
    return ax


def gradient_background(ax, width, height, colors):
    gradient = np.linspace(0, 1, 512).reshape(512, 1)
    cmap = LinearSegmentedColormap.from_list('grad', colors)
    ax.imshow(gradient, extent=[0, width, 0, height], origin='lower', aspect='auto', cmap=cmap, zorder=0)


def rounded_card(ax, x, y, w, h, facecolor, edgecolor=None, radius=0.22, lw=1.2, alpha=1.0):
    patch = FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f'round,pad=0.02,rounding_size={radius}',
        facecolor=facecolor,
        edgecolor=edgecolor or facecolor,
        linewidth=lw,
        alpha=alpha,
        zorder=2,
    )
    ax.add_patch(patch)
    return patch


def add_grid(ax, width, height, x_step=1.2, y_step=0.8, color='#24466D', alpha=0.22):
    x = 0
    while x <= width:
        ax.plot([x, x], [0, height], color=color, linewidth=0.6, alpha=alpha, zorder=1)
        x += x_step
    y = 0
    while y <= height:
        ax.plot([0, width], [y, y], color=color, linewidth=0.6, alpha=alpha, zorder=1)
        y += y_step


def pill(ax, x, y, w, h, text, face, text_color=WHITE, size=12):
    rounded_card(ax, x, y, w, h, face, edgecolor=face, radius=0.18, lw=0)
    ax.text(x + w / 2, y + h / 2, text, fontproperties=font_bold, fontsize=size,
            color=text_color, ha='center', va='center', zorder=3)


def gen_cover():
    fig = plt.figure(figsize=(12, 6.75))
    ax = set_canvas(fig, 12, 6.75)
    gradient_background(ax, 12, 6.75, ['#08111E', '#0D2340', '#164C8C'])
    add_grid(ax, 12, 6.75)

    for cx, cy, r, a in [(10.6, 5.7, 1.6, 0.08), (9.7, 1.4, 2.1, 0.06), (11.2, 2.2, 1.0, 0.08)]:
        ax.add_patch(Circle((cx, cy), r, color=CYAN, alpha=a, zorder=1))

    ax.add_patch(Rectangle((0.6, 0.8), 0.14, 5.2, facecolor=CYAN, edgecolor='none', zorder=3))
    ax.text(1.0, 5.8, '腾讯技术岗 / 90天路线图', fontproperties=font, fontsize=15, color=CYAN, zorder=4)
    ax.text(1.0, 4.65, '双非逆袭腾讯', fontproperties=font_bold, fontsize=34, color=WHITE, zorder=4)
    ax.text(1.0, 3.75, '不是鸡汤', fontproperties=font_bold, fontsize=28, color=WHITE, zorder=4)
    ax.text(1.0, 2.98, '是一套“补差公式”', fontproperties=font_bold, fontsize=23, color='#DCEBFF', zorder=4)
    ax.text(1.0, 2.15, '主方向 × 项目深度 × 真实经历 × 稳定输出', fontproperties=font,
            fontsize=14, color='#B8CAE5', zorder=4)

    cards = [
        ('方向', BLUE),
        ('项目', RED),
        ('经历', GREEN),
        ('输出', GOLD),
    ]
    positions = [(7.2, 4.2), (9.35, 4.2), (7.2, 2.45), (9.35, 2.45)]
    for (label, color), (x, y) in zip(cards, positions):
        rounded_card(ax, x, y, 1.7, 1.1, CARD, edgecolor=color, radius=0.18, lw=1.8)
        ax.text(x + 0.85, y + 0.66, label, fontproperties=font_bold, fontsize=18,
                color=WHITE, ha='center', va='center', zorder=4)
        ax.text(x + 0.85, y + 0.28, '补差筹码', fontproperties=font, fontsize=10,
                color='#A8BEDA', ha='center', va='center', zorder=4)

    pill(ax, 1.0, 0.8, 1.65, 0.46, '岗位匹配', '#1F6FEB', size=11)
    pill(ax, 2.85, 0.8, 1.65, 0.46, '项目深挖', '#B84A62', size=11)
    pill(ax, 4.7, 0.8, 1.65, 0.46, '面试闭环', '#148F77', size=11)

    save(fig, '封面图.png', facecolor=DARK)


def gen_gate_vs_chips():
    fig = plt.figure(figsize=(12, 6.75))
    ax = set_canvas(fig, 12, 6.75)
    ax.set_facecolor(LIGHT_BG)
    ax.add_patch(Rectangle((0, 0), 12, 6.75, facecolor=LIGHT_BG, edgecolor='none'))

    ax.text(0.8, 6.0, '学历不是全部，它更像第一层过滤器', fontproperties=font_bold,
            fontsize=24, color=TEXT)
    ax.text(0.8, 5.45, '门票决定你能不能靠近，筹码决定你能不能往后走', fontproperties=font,
            fontsize=13, color=SUBTEXT)

    rounded_card(ax, 0.9, 1.15, 3.0, 3.4, WHITE, edgecolor=BORDER, radius=0.18, lw=1.5)
    ax.text(2.4, 4.1, '第一层过滤器', fontproperties=font, fontsize=13, color=SUBTEXT, ha='center')
    ax.add_patch(Rectangle((1.4, 1.8), 1.5, 2.0, facecolor='#E8F0FE', edgecolor=BLUE, linewidth=2.0))
    ax.add_patch(Rectangle((3.05, 1.8), 0.45, 2.0, facecolor='#D6E4FF', edgecolor=BLUE, linewidth=2.0))
    ax.text(2.15, 3.0, '学历\n门票', fontproperties=font_bold, fontsize=24, color=BLUE,
            ha='center', va='center')
    ax.text(2.15, 1.35, '会看，但不是只看', fontproperties=font, fontsize=12, color=SUBTEXT, ha='center')

    arrow = FancyArrowPatch((4.25, 3.0), (6.0, 3.0), arrowstyle='simple', mutation_scale=28,
                            color=CYAN, alpha=0.9)
    ax.add_patch(arrow)
    ax.text(5.1, 3.45, '继续往后走', fontproperties=font_bold, fontsize=13, color=BLUE, ha='center')

    rounded_card(ax, 6.35, 1.0, 4.7, 4.0, WHITE, edgecolor=BORDER, radius=0.18, lw=1.5)
    ax.text(8.7, 4.55, '真正拉开差距的筹码', fontproperties=font_bold, fontsize=18, color=TEXT, ha='center')
    chips = [
        ('方向清晰', BLUE, 6.75, 3.2),
        ('项目讲深', RED, 8.95, 3.2),
        ('真实经历', GREEN, 6.75, 1.75),
        ('稳定输出', GOLD, 8.95, 1.75),
    ]
    for label, color, x, y in chips:
        rounded_card(ax, x, y, 1.8, 1.1, '#F8FBFF', edgecolor=color, radius=0.16, lw=2)
        ax.text(x + 0.9, y + 0.62, label, fontproperties=font_bold, fontsize=16,
                color=TEXT, ha='center', va='center')
        ax.text(x + 0.9, y + 0.27, '更像岗位的人', fontproperties=font, fontsize=9.5,
                color=SUBTEXT, ha='center', va='center')

    save(fig, '门票vs筹码图.png')


def gen_what_tencent_values():
    fig = plt.figure(figsize=(12, 9))
    ax = set_canvas(fig, 12, 9)
    ax.set_facecolor(LIGHT_BG)
    ax.add_patch(Rectangle((0, 0), 12, 9, facecolor=LIGHT_BG, edgecolor='none'))

    ax.text(0.8, 8.1, '腾讯技术面更看什么？', fontproperties=font_bold, fontsize=26, color=TEXT)
    ax.text(0.8, 7.55, '不是只看学校，也不是只看会不会刷题', fontproperties=font, fontsize=13, color=SUBTEXT)

    cards = [
        ('01 压力下写题', '看你能不能在有限时间里\n写对代码、讲清边界', BLUE, 0.8, 4.7),
        ('02 项目抗追问', '项目要能讲到 15-20 分钟\n而不是 3 分钟就发虚', RED, 6.25, 4.7),
        ('03 真懂原理', '后端看数据库缓存网络\n前端看框架工程化性能', GREEN, 0.8, 1.15),
        ('04 岗位匹配', '你投的不是“腾讯”\n而是“腾讯里的具体方向”', GOLD, 6.25, 1.15),
    ]

    for title, desc, color, x, y in cards:
        rounded_card(ax, x, y, 4.95, 2.75, WHITE, edgecolor=color, radius=0.2, lw=2.2)
        ax.add_patch(Circle((x + 0.62, y + 2.08), 0.28, color=color, alpha=0.12))
        ax.text(x + 0.62, y + 2.08, title[:2], fontproperties=font_bold, fontsize=10,
                color=color, ha='center', va='center')
        ax.text(x + 1.1, y + 2.08, title[3:], fontproperties=font_bold, fontsize=19,
                color=TEXT, va='center')
        ax.text(x + 0.45, y + 1.08, desc, fontproperties=font, fontsize=13,
                color=SUBTEXT, va='center')

    pill(ax, 4.25, 0.35, 3.5, 0.6, '核心：像不像这个岗位的人', NAVY, size=13)
    save(fig, '腾讯到底看什么.png')


def gen_formula():
    fig = plt.figure(figsize=(10, 10))
    ax = set_canvas(fig, 10, 10)
    gradient_background(ax, 10, 10, ['#0A1424', '#123153', '#184F8A'])

    ax.text(0.8, 9.0, '补差公式', fontproperties=font_bold, fontsize=28, color=WHITE)
    ax.text(0.8, 8.45, '双非冲腾讯，不是靠鸡汤，是把筹码补厚', fontproperties=font, fontsize=13, color='#C4D7F2')

    blocks = [
        ('主方向', '先选岗位，再谈腾讯', BLUE, 0.9, 5.7),
        ('项目深度', '准备一个能被问很久的主项目', RED, 5.4, 5.7),
        ('真实经历', '没有大厂实习也要补证据链', GREEN, 0.9, 2.25),
        ('稳定输出', '别只追求高光，要做到可复现', GOLD, 5.4, 2.25),
    ]

    for title, sub, color, x, y in blocks:
        rounded_card(ax, x, y, 3.7, 2.2, CARD, edgecolor=color, radius=0.2, lw=2)
        ax.text(x + 1.85, y + 1.42, title, fontproperties=font_bold, fontsize=22,
                color=WHITE, ha='center')
        ax.text(x + 1.85, y + 0.82, sub, fontproperties=font, fontsize=11.5,
                color='#BDD0EA', ha='center')

    ax.text(4.95, 6.72, '×', fontproperties=font_bold, fontsize=28, color=WHITE, ha='center', va='center')
    ax.text(4.95, 3.28, '×', fontproperties=font_bold, fontsize=28, color=WHITE, ha='center', va='center')
    ax.text(3.7, 4.95, '×', fontproperties=font_bold, fontsize=28, color=WHITE, ha='center', va='center')
    ax.text(6.2, 4.95, '×', fontproperties=font_bold, fontsize=28, color=WHITE, ha='center', va='center')

    pill(ax, 2.0, 0.95, 6.0, 0.7, '哪一项太弱，其他项都很难硬抬', '#0D2036', size=14)
    save(fig, '补差公式图.png', facecolor=DARK)


def gen_roadmap():
    fig = plt.figure(figsize=(10, 16))
    ax = set_canvas(fig, 10, 16)
    ax.set_facecolor(LIGHT_BG)
    ax.add_patch(Rectangle((0, 0), 10, 16, facecolor=LIGHT_BG, edgecolor='none'))

    ax.text(0.75, 15.1, '90天补差路线图', fontproperties=font_bold, fontsize=28, color=TEXT)
    ax.text(0.75, 14.55, '别平均用力。每个月只做最关键的事。', fontproperties=font, fontsize=13, color=SUBTEXT)

    ax.plot([1.05, 1.05], [2.1, 13.75], color='#B9C7DA', linewidth=3, zorder=1)

    sections = [
        ('第一个月', '定方向，拆岗位，重写简历', BLUE, 12.1, [
            '只保留 1 个主方向',
            '拆出基础 / 项目 / 手写三张表',
            '改出岗位匹配版简历',
        ]),
        ('第二个月', '做深主项目，补真实经历', RED, 8.1, [
            '补业务背景、方案理由、瓶颈和结果',
            '把主项目练到能扛 15-20 分钟追问',
            '补实验室 / 开源 / 比赛 / side project 证据链',
        ]),
        ('第三个月', '打通高频考点和面试闭环', GREEN, 4.1, [
            '按岗位练常见题型和手写稳定度',
            '基础原理不只背结论，要能解释',
            '每场面试后立刻复盘并更新薄弱点',
        ]),
    ]

    for idx, (month, title, color, y, items) in enumerate(sections, start=1):
        ax.add_patch(Circle((1.05, y + 0.7), 0.22, color=color, zorder=3))
        ax.text(1.05, y + 0.7, str(idx), fontproperties=font_bold, fontsize=12,
                color=WHITE, ha='center', va='center', zorder=4)
        rounded_card(ax, 1.65, y, 7.65, 2.55, WHITE, edgecolor=color, radius=0.18, lw=2)
        ax.text(2.0, y + 1.95, month, fontproperties=font_bold, fontsize=14, color=color)
        ax.text(2.0, y + 1.45, title, fontproperties=font_bold, fontsize=20, color=TEXT)
        base_y = y + 0.92
        for i, item in enumerate(items):
            ax.text(2.05, base_y - i * 0.42, f'• {item}', fontproperties=font,
                    fontsize=11.5, color=SUBTEXT)

    ax.text(0.75, 1.45, '每周固定动作', fontproperties=font_bold, fontsize=20, color=TEXT)
    weekly = [
        ('2次手写训练', BLUE),
        ('2次项目复盘', RED),
        ('1次模拟面试', GREEN),
        ('1次更新薄弱点清单', GOLD),
    ]
    x_positions = [0.8, 3.0, 5.2, 7.4]
    for (label, color), x in zip(weekly, x_positions):
        rounded_card(ax, x, 0.45, 1.8, 0.62, '#FFFFFF', edgecolor=color, radius=0.14, lw=1.8)
        ax.text(x + 0.9, 0.76, label, fontproperties=font_bold, fontsize=10.5,
                color=TEXT, ha='center', va='center')

    save(fig, '90天补差路线图.png')


def gen_pitfalls():
    fig = plt.figure(figsize=(12, 8.5))
    ax = set_canvas(fig, 12, 8.5)
    ax.set_facecolor(LIGHT_BG)
    ax.add_patch(Rectangle((0, 0), 12, 8.5, facecolor=LIGHT_BG, edgecolor='none'))

    ax.text(0.8, 7.75, '这些努力看起来很拼，其实不太值钱', fontproperties=font_bold, fontsize=26, color=TEXT)
    ax.text(0.8, 7.2, '忙，不等于准。很多双非同学输在动作打偏。', fontproperties=font, fontsize=13, color=SUBTEXT)

    items = [
        ('01 焦虑式海投', '岗位看到就投\n投完也不复盘', BLUE, 0.85, 4.4),
        ('02 万能简历', '一份简历打所有方向\n结果哪面都不够锋利', RED, 4.15, 4.4),
        ('03 乱转方向', '今天后端，明天 AI\n后天又想转客户端', PURPLE, 7.45, 4.4),
        ('04 只刷题不补项目', '题会做，但项目讲不深\n就不像来工作的', GOLD, 2.45, 1.45),
        ('05 等准备好了再投', '总想等到完美状态\n结果错过真实反馈', GREEN, 6.35, 1.45),
    ]

    for title, desc, color, x, y in items:
        rounded_card(ax, x, y, 2.75, 2.15, WHITE, edgecolor=color, radius=0.18, lw=2.2)
        ax.text(x + 0.22, y + 1.62, title, fontproperties=font_bold, fontsize=16, color=TEXT)
        ax.text(x + 0.22, y + 0.82, desc, fontproperties=font, fontsize=11.5, color=SUBTEXT)

    pill(ax, 3.05, 0.45, 5.9, 0.72, '真正有用的是：方向收窄 + 项目做深 + 面试闭环', NAVY, size=13)
    save(fig, '低转化努力误区图.png')


def gen_outro():
    fig = plt.figure(figsize=(12, 6.75))
    ax = set_canvas(fig, 12, 6.75)
    gradient_background(ax, 12, 6.75, ['#09111D', '#0E223D', '#143A68'])

    for cx, cy, r, a in [(2.0, 5.5, 1.1, 0.07), (10.4, 1.6, 1.6, 0.08), (8.7, 4.8, 0.7, 0.06)]:
        ax.add_patch(Circle((cx, cy), r, color=CYAN, alpha=a, zorder=1))

    ax.text(1.0, 5.0, '逆袭不是玄学', fontproperties=font_bold, fontsize=34, color=WHITE)
    ax.text(1.0, 3.95, '是把力使对地方', fontproperties=font_bold, fontsize=34, color=WHITE)
    ax.text(1.0, 2.9, '90天，把自己补成更像目标岗位的人。', fontproperties=font, fontsize=17, color='#C6D7F0')
    ax.plot([1.0, 4.4], [2.35, 2.35], color=CYAN, linewidth=3)

    chips = [
        ('方向', BLUE, 7.2),
        ('项目', RED, 8.35),
        ('经历', GREEN, 9.5),
        ('输出', GOLD, 10.65),
    ]
    for label, color, x in chips:
        rounded_card(ax, x, 1.35, 0.9, 0.9, CARD, edgecolor=color, radius=0.15, lw=1.8)
        ax.text(x + 0.45, 1.8, label, fontproperties=font_bold, fontsize=13,
                color=WHITE, ha='center', va='center')

    save(fig, '结尾图.png', facecolor=DARK)


def main():
    gen_cover()
    gen_gate_vs_chips()
    gen_what_tencent_values()
    gen_formula()
    gen_roadmap()
    gen_pitfalls()
    gen_outro()


if __name__ == '__main__':
    main()
