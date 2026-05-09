"""
图3最终修复：甘特图改为标准布局，阶段名放y轴，描述在条形内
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
    ('排序专项',    6,  9,  '#E76F51', '快排 · 堆排 · 归并 — 三排默写'),
    ('树专项',     10, 13, '#F4A261', '层序遍历变形 · BST · LCA'),
    ('动态规划',   14, 19, '#2A9D8F', '背包 · 子序列 · 股票买卖'),
    ('字符串+双指针',20, 22, '#0052D9', 'atoi · 滑动窗口 · 三数之和'),
    ('系统知识',   23, 27, '#7B2D8B', 'OS · 计算机网络 · C++八股'),
    ('冲刺收尾',   28, 30, '#4CAF50', '面经整理 · 写框架 · 模拟面试'),
]

n = len(phases)
fig, ax = plt.subplots(figsize=(14, 6.5), dpi=100)
fig.patch.set_facecolor(DARK_BG)
ax.set_facecolor(DARK_BG)

for i, (name, start, end, color, desc) in enumerate(phases):
    y = n - 1 - i
    width = end - start + 1
    # 条形
    ax.barh(y, width, left=start - 1, height=0.58,
            color=color, alpha=0.88, zorder=3)
    # 描述放条形内居中（仅描述，不放阶段名）
    bar_mid = (start - 1) + width / 2
    ax.text(bar_mid, y, desc, fontproperties=font,
            fontsize=9.8, va='center', ha='center',
            color=WHITE, alpha=0.92, zorder=4)
    # Day标注在条形右侧
    ax.text(end + 0.2, y, f'Day {start}–{end}',
            fontproperties=font, fontsize=9.5,
            va='center', color=LIGHT_GRAY, zorder=4)

# y轴标签 = 阶段名（加粗）
ax.set_yticks(range(n))
ax.set_yticklabels(
    [phases[n - 1 - i][0] for i in range(n)],
    fontproperties=font_bold, fontsize=12.5, color=WHITE
)
ax.set_xlim(-0.5, 33)
ax.set_ylim(-0.5, n - 0.3)
ax.set_xlabel('备考天数', fontproperties=font, fontsize=13, color=LIGHT_GRAY)
ax.set_title('腾讯校招 30天备考计划（适合LeetCode 200+基础）',
             fontproperties=font_bold, fontsize=16, color=WHITE, pad=15)

ticks = list(range(0, 31, 5))
ax.set_xticks(ticks)
ax.set_xticklabels([f'Day {t}' for t in ticks],
                    fontproperties=font, fontsize=10, color=LIGHT_GRAY)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_color('#2A3F5F')
ax.spines['bottom'].set_color('#2A3F5F')
ax.xaxis.grid(True, color='#1E3A5F', linestyle='--', alpha=0.4, zorder=0)
ax.tick_params(axis='x', colors=LIGHT_GRAY)
ax.tick_params(axis='y', left=False)

plt.tight_layout()
plt.savefig(OUT_DIR + '03-30天备考计划.png', dpi=100,
            bbox_inches='tight', facecolor=DARK_BG)
plt.close()
print('✅ 图3 最终修复完成')
