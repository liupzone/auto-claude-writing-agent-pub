"""
图3最终版：描述文字放右侧，彻底解决溢出问题
"""
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import numpy as np

FONT_PATH = '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
font = fm.FontProperties(fname=FONT_PATH)
font_bold = fm.FontProperties(fname=FONT_PATH, weight='bold')

OUT_DIR = '/home/lpzone/auto-claude-writing-agent-pub/mp-wechat/images/腾讯校招备考攻略/'
DARK_BG = '#0D1B2A'
LIGHT_GRAY = '#B0BEC5'
WHITE = '#FFFFFF'

phases = [
    ('链表专项',    1,  5,  '#E63946', 'LRU/LFU · 反转全系列 · 合并/环形'),
    ('排序专项',    6,  9,  '#E76F51', '快排 · 堆排 · 归并  三排全默写'),
    ('树专项',     10, 13, '#F4A261', '层序遍历变形 · BST · LCA'),
    ('动态规划',   14, 19, '#2A9D8F', '背包系列 · 子序列 · 股票买卖'),
    ('字符串+双指针',20, 22,'#0052D9', 'atoi · 滑动窗口 · 三数之和'),
    ('系统知识',   23, 27, '#7B2D8B', 'OS · 计算机网络 · C++八股'),
    ('冲刺收尾',   28, 30, '#4CAF50', '面经整理 · 写框架 · 模拟面试'),
]

n = len(phases)
fig, ax = plt.subplots(figsize=(15, 6), dpi=100)
fig.patch.set_facecolor(DARK_BG)
ax.set_facecolor(DARK_BG)

for i, (name, start, end, color, desc) in enumerate(phases):
    y = n - 1 - i
    width = end - start + 1
    # 条形（不放文字，只填色）
    ax.barh(y, width, left=start - 1, height=0.55,
            color=color, alpha=0.88, zorder=3)
    # 阶段名 + 天数标注在条形内（仅名字，字号小一点以免溢出）
    ax.text((start - 1) + 0.15, y, f'Day {start}–{end}',
            fontproperties=font, fontsize=8.5,
            va='center', color=WHITE, alpha=0.7, zorder=4)

# y轴标签 = 阶段名
ax.set_yticks(range(n))
ax.set_yticklabels(
    [phases[n - 1 - i][0] for i in range(n)],
    fontproperties=font_bold, fontsize=12.5, color=WHITE
)

# 右侧注释区域：描述文字
ax.set_xlim(-0.5, 43)
for i, (name, start, end, color, desc) in enumerate(phases):
    y = n - 1 - i
    ax.text(31.5, y, desc, fontproperties=font, fontsize=9.8,
            va='center', color=LIGHT_GRAY, zorder=4)

# 分隔线
ax.axvline(x=30.8, color='#2A3F5F', linewidth=1.2, linestyle='--', alpha=0.6)

ax.set_ylim(-0.5, n - 0.3)
ax.set_xlabel('备考天数', fontproperties=font, fontsize=13, color=LIGHT_GRAY)
ax.set_title('腾讯校招 30天备考计划（适合LeetCode 200+基础）',
             fontproperties=font_bold, fontsize=16, color=WHITE, pad=15)

ticks = list(range(0, 31, 5))
ax.set_xticks(ticks)
ax.set_xticklabels([f'Day {t}' if t <= 30 else '' for t in ticks],
                    fontproperties=font, fontsize=10, color=LIGHT_GRAY)

ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_color('#2A3F5F')
ax.spines['bottom'].set_color('#2A3F5F')
ax.xaxis.grid(True, which='major', color='#1E3A5F', linestyle='--', alpha=0.3, zorder=0)
ax.tick_params(axis='x', colors=LIGHT_GRAY)
ax.tick_params(axis='y', left=False)

# 右侧标题
ax.text(37, n - 0.0, '备考重点', fontproperties=font_bold, fontsize=11,
        color=LIGHT_GRAY, ha='center', va='center')

plt.tight_layout()
plt.savefig(OUT_DIR + '03-30天备考计划.png', dpi=100,
            bbox_inches='tight', facecolor=DARK_BG)
plt.close()
print('✅ 图3 完成')
