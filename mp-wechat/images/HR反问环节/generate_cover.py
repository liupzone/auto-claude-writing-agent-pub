#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
封面图生成脚本：HR反问环节
"""

import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
from matplotlib.patches import FancyBboxPatch, Polygon, Circle
import numpy as np


OUTPUT = "/home/lpzone/auto-claude-writing-agent-pub/mp-wechat/images/HR反问环节/封面图.png"
FONT_PATH = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"


def add_round_box(ax, x, y, w, h, fc, ec="none", lw=1.5, radius=0.2, alpha=1.0):
    box = FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle=f"round,pad=0.02,rounding_size={radius}",
        facecolor=fc,
        edgecolor=ec,
        linewidth=lw,
        alpha=alpha,
    )
    ax.add_patch(box)
    return box


def main():
    chinese_font = fm.FontProperties(fname=FONT_PATH)

    fig = plt.figure(figsize=(12, 6.75), dpi=100, facecolor="white")
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 6.75)
    ax.axis("off")

    # Background gradient
    width, height = 1200, 675
    x = np.linspace(0, 1, width)
    y = np.linspace(0, 1, height)
    xx, yy = np.meshgrid(x, y)

    start = np.array([244, 248, 255]) / 255.0
    end = np.array([214, 230, 255]) / 255.0
    vertical = (0.58 * xx + 0.42 * (1 - yy))[:, :, None]
    bg = start * (1 - vertical) + end * vertical
    ax.imshow(bg, extent=[0, 12, 0, 6.75], origin="lower", aspect="auto")

    # Soft decorative circles
    for cx, cy, r, color, alpha in [
        (1.1, 6.0, 1.3, "#dce9ff", 0.55),
        (10.7, 5.8, 1.6, "#e7f1ff", 0.65),
        (11.4, 1.1, 1.5, "#d6e8ff", 0.5),
        (2.0, 0.7, 0.9, "#eaf4ff", 0.7),
    ]:
        ax.add_patch(Circle((cx, cy), r, facecolor=color, edgecolor="none", alpha=alpha))

    # Left highlight strip
    add_round_box(ax, 0.7, 0.7, 0.18, 5.2, "#1d4ed8", radius=0.1)
    add_round_box(ax, 0.95, 0.7, 0.09, 5.2, "#60a5fa", radius=0.08, alpha=0.9)

    # Top-left badge
    add_round_box(ax, 1.25, 5.95, 1.65, 0.46, "#0f172a", radius=0.16)
    ax.text(
        2.075,
        6.18,
        "校招面试",
        fontproperties=chinese_font,
        fontsize=16,
        color="white",
        ha="center",
        va="center",
        fontweight="bold",
    )

    # Main title block
    ax.text(
        1.25,
        5.15,
        "HR最后问",
        fontproperties=chinese_font,
        fontsize=30,
        color="#0f172a",
        ha="left",
        va="center",
        fontweight="bold",
    )
    ax.text(
        1.25,
        4.32,
        "“你还有什么问题吗？”",
        fontproperties=chinese_font,
        fontsize=28,
        color="#1d4ed8",
        ha="left",
        va="center",
        fontweight="bold",
    )
    ax.text(
        1.25,
        3.3,
        "别答“没有了”",
        fontproperties=chinese_font,
        fontsize=34,
        color="#dc2626",
        ha="left",
        va="center",
        fontweight="bold",
    )

    # Subtitle and pills
    ax.text(
        1.28,
        2.52,
        "最后几分钟，不是礼貌收尾，是信息窗口",
        fontproperties=chinese_font,
        fontsize=16,
        color="#475569",
        ha="left",
        va="center",
    )

    pill_specs = [
        (1.28, 1.72, 1.35, "技术面"),
        (2.82, 1.72, 1.12, "HR面"),
        (4.12, 1.72, 1.65, "反问清单"),
    ]
    for x0, y0, w0, text in pill_specs:
        add_round_box(ax, x0, y0, w0, 0.48, "#e6f0ff", ec="#bfdbfe", lw=1.2, radius=0.18)
        ax.text(
            x0 + w0 / 2,
            y0 + 0.24,
            text,
            fontproperties=chinese_font,
            fontsize=13,
            color="#1d4ed8",
            ha="center",
            va="center",
            fontweight="bold",
        )

    # Right speech bubble card
    add_round_box(ax, 7.15, 3.65, 3.8, 1.45, "#ffffff", ec="#bfdbfe", lw=2.2, radius=0.24)
    bubble_tail = Polygon(
        [[8.0, 3.65], [8.36, 3.65], [8.18, 3.28]],
        closed=True,
        facecolor="white",
        edgecolor="#bfdbfe",
        linewidth=2.0,
        joinstyle="round",
    )
    ax.add_patch(bubble_tail)
    ax.text(
        9.05,
        4.58,
        "你还有什么问题吗？",
        fontproperties=chinese_font,
        fontsize=19,
        color="#0f172a",
        ha="center",
        va="center",
        fontweight="bold",
    )
    ax.text(
        9.05,
        4.08,
        "Any questions?",
        fontsize=13,
        color="#64748b",
        ha="center",
        va="center",
    )

    # Wrong answer chip
    add_round_box(ax, 7.52, 2.52, 1.36, 0.56, "#fee2e2", ec="#fca5a5", lw=1.5, radius=0.16)
    ax.text(
        8.2,
        2.8,
        "错误回答",
        fontproperties=chinese_font,
        fontsize=13,
        color="#b91c1c",
        ha="center",
        va="center",
        fontweight="bold",
    )

    add_round_box(ax, 8.95, 2.32, 1.9, 0.96, "#fff7ed", ec="#fdba74", lw=1.6, radius=0.18)
    ax.text(
        9.9,
        2.96,
        "“没有了”",
        fontproperties=chinese_font,
        fontsize=20,
        color="#9a3412",
        ha="center",
        va="center",
        fontweight="bold",
    )
    ax.text(10.55, 2.5, "×", fontsize=32, color="#dc2626", ha="center", va="center", fontweight="bold")

    # Bottom-right memo card
    add_round_box(ax, 7.18, 0.78, 3.9, 1.12, "#f8fbff", ec="#cbd5e1", lw=1.4, radius=0.2)
    ax.text(
        7.52,
        1.58,
        "最后 5 分钟要问：",
        fontproperties=chinese_font,
        fontsize=14,
        color="#0f172a",
        ha="left",
        va="center",
        fontweight="bold",
    )
    checklist = [
        "做什么",
        "怎么安排",
        "缺什么信息",
    ]
    for i, item in enumerate(checklist):
        yy = 1.23 - i * 0.25
        ax.add_patch(Circle((7.55, yy), 0.045, facecolor="#2563eb", edgecolor="none"))
        ax.text(
            7.68,
            yy,
            item,
            fontproperties=chinese_font,
            fontsize=12.5,
            color="#334155",
            ha="left",
            va="center",
        )

    # Footer micro text
    ax.text(
        1.28,
        0.88,
        "26届 / 27届计算机校招",
        fontproperties=chinese_font,
        fontsize=13,
        color="#64748b",
        ha="left",
        va="center",
    )

    plt.savefig(
        OUTPUT,
        dpi=100,
        facecolor="white",
        edgecolor="none",
    )
    plt.close(fig)
    print(f"封面图生成成功：{OUTPUT}")


if __name__ == "__main__":
    main()
