#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle
import numpy as np

chinese_font = fm.FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')

fig = plt.figure(figsize=(16, 9), dpi=100, facecolor='white')
ax = fig.add_subplot(111)
ax.set_xlim(0, 16)
ax.set_ylim(0, 9)
ax.axis('off')

# Background gradient
gradient = np.linspace(0, 1, 256).reshape(1, -1)
gradient = np.vstack((gradient, gradient))
ax.imshow(gradient, extent=[0, 16, 0, 9], aspect='auto', cmap='Blues', alpha=0.25)

# Main white panel
panel = FancyBboxPatch(
    (0.45, 0.45), 15.1, 8.1,
    boxstyle='round,pad=0.08,rounding_size=0.28',
    facecolor='white', edgecolor='none', alpha=0.96
)
ax.add_patch(panel)

# Decorative circles
for x, y, r, color, alpha in [
    (14.7, 7.95, 0.18, '#de5246', 0.95),
    (14.25, 7.65, 0.10, '#1a73e8', 0.85),
    (13.95, 8.05, 0.07, '#7baaf7', 0.7),
]:
    ax.add_patch(Circle((x, y), r, color=color, alpha=alpha, ec='none'))

# Title
ax.text(
    8, 6.95, '百度测试开发',
    fontproperties=chinese_font, fontsize=46, fontweight='bold',
    ha='center', va='center', color='#1a73e8'
)
ax.text(
    8, 5.95, 'LeetCode 高频题',
    fontproperties=chinese_font, fontsize=46, fontweight='bold',
    ha='center', va='center', color='#1a73e8'
)
ax.text(
    8, 5.08, '17道精选 · 8道优先刷 · 7天路线图',
    fontproperties=chinese_font, fontsize=22,
    ha='center', va='center', color='#5f6368'
)

# Stat boxes
boxes = [
    (1.35, 3.45, 3.9, 1.35, '#1a73e8', '#e8f0fe', '17道题', '题量不多，分布集中'),
    (6.05, 3.45, 3.9, 1.35, '#de5246', '#fdecea', '8道优先刷', '时间紧先拿核心题'),
    (10.75, 3.45, 3.9, 1.35, '#34a853', '#e6f4ea', '7天路线', '能直接照着安排'),
]

for x, y, w, h, edge, fill, title, subtitle in boxes:
    rect = FancyBboxPatch(
        (x, y), w, h,
        boxstyle='round,pad=0.08,rounding_size=0.15',
        edgecolor=edge, facecolor=fill, linewidth=2.2
    )
    ax.add_patch(rect)
    ax.text(
        x + w / 2, y + 0.82, title,
        fontproperties=chinese_font, fontsize=26, fontweight='bold',
        ha='center', va='center', color=edge
    )
    ax.text(
        x + w / 2, y + 0.35, subtitle,
        fontproperties=chinese_font, fontsize=14,
        ha='center', va='center', color='#5f6368'
    )

# Code editor block
editor = FancyBboxPatch(
    (1.2, 1.18), 5.6, 1.7,
    boxstyle='round,pad=0.05,rounding_size=0.12',
    facecolor='#f8f9fa', edgecolor='#d2e3fc', linewidth=1.6
)
ax.add_patch(editor)
header = Rectangle((1.2, 2.66), 5.6, 0.22, facecolor='#e8eaed', edgecolor='none')
ax.add_patch(header)

code_lines = [
    'slow = head',
    'fast = head',
    'while fast and fast.next:',
    '    slow = slow.next',
    '    fast = fast.next.next',
]

start_y = 2.45
for i, line in enumerate(code_lines):
    color = '#1a73e8' if 'while' in line else '#3c4043'
    ax.text(
        1.5, start_y - i * 0.28, line,
        fontsize=13, fontfamily='monospace', color=color,
        ha='left', va='top'
    )

# Linked list motif
node_y = 1.95
node_xs = [8.2, 9.1, 10.0, 10.9]
for x in node_xs:
    ax.add_patch(Circle((x, node_y), 0.18, facecolor='#1a73e8', edgecolor='white', linewidth=1.4))
for i in range(len(node_xs) - 1):
    ax.annotate('', xy=(node_xs[i + 1] - 0.2, node_y), xytext=(node_xs[i] + 0.2, node_y),
                arrowprops=dict(arrowstyle='->', lw=1.8, color='#5f6368'))

# Tree motif
tree_nodes = [
    (13.0, 2.35),
    (12.35, 1.65), (13.65, 1.65),
    (11.95, 1.05), (12.75, 1.05), (13.25, 1.05), (14.05, 1.05),
]
connections = [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5), (2, 6)]
for a, b in connections:
    xa, ya = tree_nodes[a]
    xb, yb = tree_nodes[b]
    ax.plot([xa, xb], [ya, yb], color='#7baaf7', linewidth=1.8)
for x, y in tree_nodes:
    ax.add_patch(Circle((x, y), 0.13, facecolor='#de5246', edgecolor='white', linewidth=1.2))

# Footer
ax.plot([1.0, 15.0], [0.78, 0.78], color='#d2e3fc', linewidth=2.0)
ax.text(
    8, 0.48, '基于公开面经整理 | 链表、二叉树、数组、DP为主',
    fontproperties=chinese_font, fontsize=14,
    ha='center', va='center', color='#5f6368'
)

output_path = '/home/lpzone/auto-claude-writing-agent-pub/mp-wechat/images/百度测试开发LeetCode高频题/封面图.png'
plt.savefig(output_path, dpi=100, bbox_inches='tight', facecolor='white', pad_inches=0.18)
print(f'封面图生成成功: {output_path}')
plt.close()
