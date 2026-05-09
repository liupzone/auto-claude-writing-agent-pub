"""
修复版：重新生成有问题的配图
- 图2：修复图例emoji
- 图3：修复甘特图标签布局
- 图4：修复星级显示
- 图6：修复星级显示
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import matplotlib.font_manager as fm
import numpy as np

FONT_PATH = '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
font = fm.FontProperties(fname=FONT_PATH)
font_bold = fm.FontProperties(fname=FONT_PATH, weight='bold')

OUT_DIR = '/home/lpzone/auto-claude-writing-agent-pub/mp-wechat/images/腾讯校招备考攻略/'

TENCENT_BLUE = '#0052D9'
DARK_BG = '#0D1B2A'
ACCENT_RED = '#E63946'
ACCENT_ORANGE = '#F4A261'
ACCENT_YELLOW = '#E9C46A'
LIGHT_GRAY = '#B0BEC5'
WHITE = '#FFFFFF'
CARD_BG = '#162032'


# ────────────────────────────────────────────────
# 图2：修复图例（去掉emoji）
# ────────────────────────────────────────────────
def gen_leetcode_chart():
    topics = [
        'LRU缓存(146)', '反转链表(206)', '手撕快排',
        '合并有序链表(21)', 'Rand7→10(470)', '回文链表(234)',
        'atoi(8)', '最大子序和(53)', 'LFU缓存(460)', '第K大元素(215)',
        '旋转数组最小值(153)', '最长无重复子串(3)', '二分查找(704)',
        '字符串相加(415)', '接雨水(42)', '层序遍历(102)',
        '三数之和(15)', '最长回文子串(5)', '最长上升子序列(300)', '零钱兑换(322)'
    ]
    counts = [32, 30, 24, 18, 15, 14, 13, 12, 12, 10,
              10, 10, 10, 10, 7, 7, 6, 6, 6, 5]

    colors = []
    for c in counts:
        if c >= 20:
            colors.append(ACCENT_RED)
        elif c >= 10:
            colors.append(ACCENT_ORANGE)
        else:
            colors.append(ACCENT_YELLOW)

    fig, ax = plt.subplots(figsize=(14, 9), dpi=100)
    fig.patch.set_facecolor(DARK_BG)
    ax.set_facecolor(DARK_BG)

    y_pos = np.arange(len(topics))
    bars = ax.barh(y_pos, counts, color=colors, height=0.65, zorder=3)

    for bar, val in zip(bars, counts):
        ax.text(val + 0.3, bar.get_y() + bar.get_height() / 2,
                f'{val}次', va='center', fontproperties=font,
                fontsize=10, color=WHITE, zorder=4)

    ax.set_yticks(y_pos)
    ax.set_yticklabels(topics, fontproperties=font, fontsize=11, color=WHITE)
    ax.set_xlabel('出现频次（次）', fontproperties=font, fontsize=13, color=LIGHT_GRAY)
    ax.set_title('腾讯校招 LeetCode 高频题 Top 20（真实面经数据）',
                 fontproperties=font_bold, fontsize=16, color=WHITE, pad=15)

    ax.invert_yaxis()
    ax.set_xlim(0, 38)
    ax.tick_params(colors=LIGHT_GRAY, labelsize=11)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_color('#2A3F5F')
    ax.spines['bottom'].set_color('#2A3F5F')
    ax.xaxis.label.set_color(LIGHT_GRAY)
    ax.tick_params(axis='x', colors=LIGHT_GRAY)
    ax.xaxis.grid(True, color='#1E3A5F', linestyle='--', alpha=0.5, zorder=0)

    # 图例（纯文字，不用emoji）
    from matplotlib.patches import Patch
    legend_elements = [
        Patch(facecolor=ACCENT_RED,    label='第一梯队（20次以上）'),
        Patch(facecolor=ACCENT_ORANGE, label='第二梯队（7-19次）'),
        Patch(facecolor=ACCENT_YELLOW, label='第三梯队（4-9次）'),
    ]
    ax.legend(handles=legend_elements, loc='lower right',
              prop=fm.FontProperties(fname=FONT_PATH, size=11),
              facecolor=CARD_BG, edgecolor='#2A3F5F', labelcolor=WHITE)

    plt.tight_layout()
    plt.savefig(OUT_DIR + '02-LeetCode高频题Top20.png', dpi=100,
                bbox_inches='tight', facecolor=DARK_BG)
    plt.close()
    print('✅ 图2 修复完成')


# ────────────────────────────────────────────────
# 图3：修复甘特图（分离标签和描述）
# ────────────────────────────────────────────────
def gen_30day_plan():
    phases = [
        ('链表专项', 1, 5,  ACCENT_RED,    'LRU/LFU · 反转系列 · 合并/环形'),
        ('排序专项', 6, 9,  '#E76F51',     '快排 · 堆排 · 归并默写'),
        ('树专项',  10, 13, ACCENT_ORANGE, '层序遍历 · BST · LCA'),
        ('动态规划', 14, 19,'#2A9D8F',     '背包 · 子序列 · 股票'),
        ('字符串+双指针', 20, 22, TENCENT_BLUE, 'atoi · 滑动窗口 · 双指针'),
        ('系统知识', 23, 27, '#7B2D8B',    'OS + 网络 + C++八股'),
        ('冲刺收尾', 28, 30, '#4CAF50',    '面经整理 + 模拟面试'),
    ]

    fig, ax = plt.subplots(figsize=(15, 7), dpi=100)
    fig.patch.set_facecolor(DARK_BG)
    ax.set_facecolor(DARK_BG)

    # 左侧留出空间放阶段名，条形从day 1开始
    ax.set_xlim(-0.5, 33)
    ax.set_ylim(-0.5, len(phases) - 0.3)

    for i, (name, start, end, color, desc) in enumerate(phases):
        y = len(phases) - 1 - i
        width = end - start + 1

        # 条形
        ax.barh(y, width, left=start - 1, height=0.58,
                color=color, alpha=0.88, zorder=3)

        # 阶段名在条形内左侧（白色加粗）
        ax.text(start - 0.7, y, name, fontproperties=font_bold,
                fontsize=12.5, va='center', color=WHITE, zorder=4)

        # 描述在条形内右半部分（稍小字体）
        mid = (start - 1 + start - 1 + width) / 2 + 1.0
        ax.text(mid, y, desc, fontproperties=font,
                fontsize=9.5, va='center', ha='center',
                color=WHITE, alpha=0.85, zorder=4)

        # 时间标注在条形右侧
        ax.text(end + 0.3, y, f'Day {start}-{end}', fontproperties=font,
                fontsize=9.5, va='center', color=LIGHT_GRAY, zorder=4)

    ax.set_xlabel('备考天数', fontproperties=font, fontsize=13, color=LIGHT_GRAY)
    ax.set_title('腾讯校招 30天备考计划（适合LeetCode 200+基础）',
                 fontproperties=font_bold, fontsize=16, color=WHITE, pad=15)

    ticks = list(range(0, 31, 5))
    ax.set_xticks([t for t in ticks])
    ax.set_xticklabels([f'Day {t}' for t in ticks],
                        fontproperties=font, fontsize=10, color=LIGHT_GRAY)
    ax.set_yticks([])
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_visible(False)
    ax.spines['bottom'].set_color('#2A3F5F')
    ax.xaxis.grid(True, color='#1E3A5F', linestyle='--', alpha=0.4, zorder=0)
    ax.tick_params(axis='x', colors=LIGHT_GRAY)

    plt.tight_layout()
    plt.savefig(OUT_DIR + '03-30天备考计划.png', dpi=100,
                bbox_inches='tight', facecolor=DARK_BG)
    plt.close()
    print('✅ 图3 修复完成')


# ────────────────────────────────────────────────
# 图4：修复星级（用★代替⭐emoji）
# ────────────────────────────────────────────────
def gen_tech_weights():
    categories = ['算法\n数据结构', '计算机\n网络', '操作\n系统', 'C++\n专项', '数据库']
    weights    = [5, 4, 4, 5, 3]
    star_texts = {5: '★★★★★', 4: '★★★★', 3: '★★★', 2: '★★', 1: '★'}

    fig, ax = plt.subplots(figsize=(10, 6), dpi=100)
    fig.patch.set_facecolor(DARK_BG)
    ax.set_facecolor(DARK_BG)

    colors = [ACCENT_RED, ACCENT_ORANGE, ACCENT_ORANGE, ACCENT_RED, ACCENT_YELLOW]
    x = np.arange(len(categories))
    bars = ax.bar(x, weights, color=colors, width=0.55, zorder=3)

    for i, (bar, w) in enumerate(zip(bars, weights)):
        # 星级标注在柱子上方
        ax.text(bar.get_x() + bar.get_width() / 2,
                bar.get_height() + 0.1,
                star_texts[w], ha='center', fontsize=14,
                color=ACCENT_YELLOW, zorder=4,
                fontproperties=font)
        # 数值在柱子中间
        ax.text(bar.get_x() + bar.get_width() / 2,
                bar.get_height() / 2,
                f'{w}/5', ha='center', va='center',
                fontproperties=font_bold, fontsize=20, color=WHITE, zorder=4)

    ax.set_xticks(x)
    ax.set_xticklabels(categories, fontproperties=font, fontsize=14, color=WHITE)
    ax.set_ylim(0, 6.8)
    ax.set_yticks([])
    ax.set_title('腾讯技术面考察维度权重',
                 fontproperties=font_bold, fontsize=17, color=WHITE, pad=15)

    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_visible(False)
    ax.spines['bottom'].set_color('#2A3F5F')
    ax.tick_params(axis='x', bottom=False)

    ax.text(0.5, -0.15,
            '后台 / 客户端岗位：C++专项权重提升至 ★★★★★',
            transform=ax.transAxes, ha='center',
            fontproperties=font, fontsize=11, color=LIGHT_GRAY)

    plt.tight_layout()
    plt.savefig(OUT_DIR + '04-技术面考察维度.png', dpi=100,
                bbox_inches='tight', facecolor=DARK_BG)
    plt.close()
    print('✅ 图4 修复完成')


# ────────────────────────────────────────────────
# 图6：修复星级（用★代替⭐emoji）
# ────────────────────────────────────────────────
def gen_difficulty_chart():
    positions  = ['后台开发', '算法工程师', '游戏引擎', '客户端开发', '前端开发', '测试开发']
    stacks     = ['C++/Go/Java', 'Python/C++ DL', 'C++图形学', 'C++/iOS/Android', 'JS/TS React', 'Python/Java']
    difficulty = [5, 5, 5, 4, 4, 3]
    star_texts = {5: '★★★★★', 4: '★★★★', 3: '★★★'}
    colors_map = {5: ACCENT_RED, 4: ACCENT_ORANGE, 3: ACCENT_YELLOW}

    fig, ax = plt.subplots(figsize=(11, 6.5), dpi=100)
    fig.patch.set_facecolor(DARK_BG)
    ax.set_facecolor(DARK_BG)

    y = np.arange(len(positions))
    bar_colors = [colors_map[d] for d in difficulty]
    bars = ax.barh(y, difficulty, color=bar_colors, height=0.55, zorder=3)

    for i, (bar, d, stack) in enumerate(zip(bars, difficulty, stacks)):
        # 技术栈标注在条形内左侧
        ax.text(0.12, bar.get_y() + bar.get_height() / 2,
                stack, va='center', fontproperties=font, fontsize=10.5,
                color=WHITE, alpha=0.85, zorder=4)
        # 星级在条形右侧
        ax.text(d + 0.08, bar.get_y() + bar.get_height() / 2,
                star_texts.get(d, ''), va='center',
                fontproperties=font, fontsize=12,
                color=ACCENT_YELLOW, zorder=4)

    ax.set_yticks(y)
    ax.set_yticklabels(positions, fontproperties=font_bold, fontsize=13, color=WHITE)
    ax.set_xlim(0, 7.5)
    ax.set_xticks([1, 2, 3, 4, 5])
    ax.set_xticklabels(['1', '2', '3', '4', '5'], color=LIGHT_GRAY)
    ax.set_xlabel('竞争难度（满分5）', fontproperties=font, fontsize=12, color=LIGHT_GRAY)
    ax.set_title('腾讯校招各岗位竞争难度对比',
                 fontproperties=font_bold, fontsize=16, color=WHITE, pad=15)
    ax.invert_yaxis()
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_color('#2A3F5F')
    ax.spines['bottom'].set_color('#2A3F5F')
    ax.xaxis.grid(True, color='#1E3A5F', linestyle='--', alpha=0.4, zorder=0)
    ax.tick_params(axis='x', colors=LIGHT_GRAY)

    plt.tight_layout()
    plt.savefig(OUT_DIR + '06-岗位竞争难度.png', dpi=100,
                bbox_inches='tight', facecolor=DARK_BG)
    plt.close()
    print('✅ 图6 修复完成')


if __name__ == '__main__':
    print('修复配图中...\n')
    gen_leetcode_chart()
    gen_30day_plan()
    gen_tech_weights()
    gen_difficulty_chart()
    print('\n全部修复完成！')
