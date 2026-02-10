#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
生成百度前端LeetCode高频题封面图
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, Rectangle
import matplotlib.font_manager as fm
import numpy as np

# 设置中文字体 - 使用字体文件路径
chinese_font = fm.FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')

# 创建画布 (16:9比例, 1200x675)
fig = plt.figure(figsize=(16, 9), dpi=75)
ax = fig.add_subplot(111)
ax.set_xlim(0, 16)
ax.set_ylim(0, 9)
ax.axis('off')

# 背景渐变 (蓝色渐变)
gradient = np.linspace(0, 1, 256).reshape(1, -1)
gradient = np.vstack((gradient, gradient))
ax.imshow(gradient, extent=[0, 16, 0, 9], aspect='auto', cmap='Blues', alpha=0.3)

# 添加白色背景层
bg_rect = FancyBboxPatch((0.5, 0.5), 15, 8,
                          boxstyle="round,pad=0.1",
                          facecolor='white',
                          edgecolor='none',
                          alpha=0.95)
ax.add_patch(bg_rect)

# 标题
title_text = "百度前端 LeetCode 高频题"
ax.text(8, 7.5, title_text,
        fontsize=48,
        weight='bold',
        ha='center',
        va='center',
        color='#1a73e8',
        fontproperties=chinese_font)

# 副标题
subtitle_text = "57道题 · 按频度排序 · 高效刷题"
ax.text(8, 6.5, subtitle_text,
        fontsize=24,
        ha='center',
        va='center',
        color='#5f6368',
        fontproperties=chinese_font)

# 绘制代码编辑器窗口
editor_rect = FancyBboxPatch((1.5, 2), 6, 3.5,
                              boxstyle="round,pad=0.05",
                              facecolor='#f8f9fa',
                              edgecolor='#dadce0',
                              linewidth=2)
ax.add_patch(editor_rect)

# 代码编辑器标题栏
title_bar = Rectangle((1.5, 5.3), 6, 0.2,
                       facecolor='#e8eaed',
                       edgecolor='none')
ax.add_patch(title_bar)

# 代码内容 (模拟)
code_lines = [
    "function levelOrder(root) {",
    "  if (!root) return [];",
    "  const result = [];",
    "  const queue = [root];",
    "  // BFS traversal",
    "  while (queue.length) {",
    "    ...",
    "  }",
    "}"
]

y_pos = 5.0
for i, line in enumerate(code_lines):
    color = '#1a73e8' if 'function' in line or 'const' in line else '#202124'
    ax.text(1.8, y_pos - i*0.35, line,
            fontsize=10,
            family='monospace',
            color=color,
            va='top')

# 绘制二叉树示意图
tree_x = 11
tree_y = 4

# 树节点
node_positions = [
    (tree_x, tree_y),           # root
    (tree_x-1.2, tree_y-1),     # left
    (tree_x+1.2, tree_y-1),     # right
    (tree_x-1.8, tree_y-2),     # left-left
    (tree_x-0.6, tree_y-2),     # left-right
    (tree_x+0.6, tree_y-2),     # right-left
    (tree_x+1.8, tree_y-2),     # right-right
]

# 绘制连接线
connections = [
    (0, 1), (0, 2),  # root to children
    (1, 3), (1, 4),  # left to children
    (2, 5), (2, 6),  # right to children
]

for start, end in connections:
    x_start, y_start = node_positions[start]
    x_end, y_end = node_positions[end]
    ax.plot([x_start, x_end], [y_start, y_end],
            color='#5f6368', linewidth=2, alpha=0.6)

# 绘制节点
for i, (x, y) in enumerate(node_positions):
    circle = plt.Circle((x, y), 0.25,
                        facecolor='#1a73e8',
                        edgecolor='white',
                        linewidth=2)
    ax.add_patch(circle)
    ax.text(x, y, str(i+1),
            fontsize=14,
            weight='bold',
            color='white',
            ha='center',
            va='center')

# 添加统计信息框
stats_data = [
    ("频度5", "1题"),
    ("频度3", "6题"),
    ("频度2", "9题"),
    ("频度1", "40题"),
]

stats_x = 9.5
stats_y = 1.5

for i, (label, value) in enumerate(stats_data):
    y_offset = stats_y - i * 0.4

    # 标签
    ax.text(stats_x, y_offset, label,
            fontsize=12,
            color='#5f6368',
            ha='left',
            va='center',
            fontproperties=chinese_font)

    # 数值
    ax.text(stats_x + 1.5, y_offset, value,
            fontsize=12,
            weight='bold',
            color='#1a73e8',
            ha='right',
            va='center',
            fontproperties=chinese_font)

# 百度Logo文字 (简化版)
ax.text(14.5, 8.2, "Baidu",
        fontsize=20,
        weight='bold',
        color='#de5246',
        ha='right',
        va='top')

# LeetCode标识
ax.text(1.5, 1.2, "LeetCode",
        fontsize=16,
        weight='bold',
        color='#ffa116',
        ha='left',
        va='center')

# 底部装饰线
ax.plot([1, 15], [0.8, 0.8],
        color='#1a73e8',
        linewidth=3,
        alpha=0.3)

# 保存图片
plt.tight_layout(pad=0)
output_path = '/home/lpzone/auto-claude-writing-agent-pub/mp-wechat/images/百度前端LeetCode高频题/封面图.png'
plt.savefig(output_path, dpi=100, bbox_inches='tight', facecolor='white')
print(f"封面图已生成: {output_path}")
print(f"尺寸: 1200x675 (16:9)")
