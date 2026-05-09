"""
腾讯校招备考攻略 - 配图生成脚本
生成6张配图：封面图、高频题柱状图、30天计划甘特图、考察维度图、追问链、岗位难度图
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import matplotlib.font_manager as fm
import matplotlib.patheffects as pe
import numpy as np

# 中文字体
FONT_PATH = '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
font = fm.FontProperties(fname=FONT_PATH)
font_bold = fm.FontProperties(fname=FONT_PATH, weight='bold')

OUT_DIR = '/home/lpzone/auto-claude-writing-agent-pub/mp-wechat/images/腾讯校招备考攻略/'

# 颜色方案
TENCENT_BLUE = '#0052D9'
DARK_BG = '#0D1B2A'
ACCENT_RED = '#E63946'
ACCENT_ORANGE = '#F4A261'
ACCENT_YELLOW = '#E9C46A'
LIGHT_GRAY = '#B0BEC5'
WHITE = '#FFFFFF'
CARD_BG = '#162032'


# ────────────────────────────────────────────────
# 图1：封面图
# ────────────────────────────────────────────────
def gen_cover():
    fig = plt.figure(figsize=(12, 6.75), dpi=100)
    ax = fig.add_subplot(111)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 6.75)
    ax.axis('off')

    # 背景渐变（用矩形模拟）
    for i in range(100):
        ratio = i / 100
        color = (
            0.05 + ratio * 0.02,
            0.11 + ratio * 0.04,
            0.20 + ratio * 0.10
        )
        ax.add_patch(patches.Rectangle((0, i * 0.0675), 12, 0.07, color=color, zorder=0))

    # 装饰网格线
    for x in np.arange(0, 12.5, 1.5):
        ax.plot([x, x], [0, 6.75], color='#1E3A5F', linewidth=0.5, alpha=0.4, zorder=1)
    for y in np.arange(0, 7, 1.0):
        ax.plot([0, 12], [y, y], color='#1E3A5F', linewidth=0.5, alpha=0.4, zorder=1)

    # 左侧蓝色竖条
    ax.add_patch(patches.Rectangle((0.5, 0.8), 0.12, 5.2, color=TENCENT_BLUE, zorder=3))

    # 标签
    ax.text(1.0, 5.7, '2026届校招', fontproperties=font, fontsize=16,
            color=TENCENT_BLUE, zorder=4)

    # 大标题
    ax.text(1.0, 4.5, '腾讯', fontproperties=font_bold, fontsize=72,
            color=WHITE, zorder=4, va='center')
    ax.text(1.0, 3.2, '备考全攻略', fontproperties=font_bold, fontsize=46,
            color=WHITE, zorder=4, va='center')

    # 副标题
    ax.text(1.0, 2.2, '高频题 Top 20  ·  面试风格  ·  30天备考计划', fontproperties=font,
            fontsize=16, color=LIGHT_GRAY, zorder=4)

    # 数据亮点标签
    highlights = [
        ('LRU', '被问32次'),
        ('追问制', '3层深挖'),
        ('C++', '主力语言'),
    ]
    for i, (title, sub) in enumerate(highlights):
        x = 8.5 + i * 1.0
        y = 2.5
        ax.add_patch(patches.FancyBboxPatch((x - 0.4, y - 0.55), 0.9, 1.1,
                     boxstyle='round,pad=0.05', facecolor=CARD_BG,
                     edgecolor=TENCENT_BLUE, linewidth=1.2, zorder=3))
        ax.text(x + 0.05, y + 0.35, title, fontproperties=font_bold, fontsize=13,
                color=TENCENT_BLUE, ha='center', zorder=4)
        ax.text(x + 0.05, y - 0.2, sub, fontproperties=font, fontsize=9.5,
                color=LIGHT_GRAY, ha='center', zorder=4)

    # 右下角装饰圆
    circle = plt.Circle((10.5, 1.2), 1.8, color=TENCENT_BLUE, alpha=0.07, zorder=1)
    ax.add_patch(circle)
    circle2 = plt.Circle((10.5, 1.2), 1.2, color=TENCENT_BLUE, alpha=0.06, zorder=1)
    ax.add_patch(circle2)

    # 底部标注
    ax.text(1.0, 0.35, '数据来源：真实面经整理  |  2026年3月更新',
            fontproperties=font, fontsize=11, color='#4A6FA5', zorder=4)

    plt.tight_layout(pad=0)
    plt.savefig(OUT_DIR + '01-封面图.png', dpi=100, bbox_inches='tight', facecolor=DARK_BG)
    plt.close()
    print('✅ 封面图生成完成')


# ────────────────────────────────────────────────
# 图2：LeetCode 高频题 Top 20 频次柱状图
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

    # 在条形末端显示数字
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

    # 网格线
    ax.xaxis.grid(True, color='#1E3A5F', linestyle='--', alpha=0.5, zorder=0)

    # 图例
    from matplotlib.patches import Patch
    legend_elements = [
        Patch(facecolor=ACCENT_RED, label='🔴 第一梯队（20次以上）'),
        Patch(facecolor=ACCENT_ORANGE, label='🟠 第二梯队（7-19次）'),
        Patch(facecolor=ACCENT_YELLOW, label='🟡 第三梯队（4-9次）'),
    ]
    legend = ax.legend(handles=legend_elements, loc='lower right',
                       prop=fm.FontProperties(fname=FONT_PATH, size=11),
                       facecolor=CARD_BG, edgecolor='#2A3F5F', labelcolor=WHITE)

    plt.tight_layout()
    plt.savefig(OUT_DIR + '02-LeetCode高频题Top20.png', dpi=100,
                bbox_inches='tight', facecolor=DARK_BG)
    plt.close()
    print('✅ LeetCode高频题图生成完成')


# ────────────────────────────────────────────────
# 图3：30天备考计划甘特图
# ────────────────────────────────────────────────
def gen_30day_plan():
    phases = [
        ('链表专项', 1, 5, ACCENT_RED, '反转/LRU/LFU/合并/环形'),
        ('排序专项', 6, 9, '#E76F51', '快排/堆排/归并默写'),
        ('树专项', 10, 13, ACCENT_ORANGE, '层序遍历/BST/LCA'),
        ('动态规划', 14, 19, '#2A9D8F', '背包/子序列/股票'),
        ('字符串+双指针', 20, 22, TENCENT_BLUE, 'atoi/滑动窗口/双指针'),
        ('系统知识', 23, 27, '#7B2D8B', 'OS+网络+C++八股'),
        ('冲刺收尾', 28, 30, '#4CAF50', '面经整理+模拟面试'),
    ]

    fig, ax = plt.subplots(figsize=(14, 6), dpi=100)
    fig.patch.set_facecolor(DARK_BG)
    ax.set_facecolor(DARK_BG)

    for i, (name, start, end, color, desc) in enumerate(phases):
        y = len(phases) - 1 - i
        width = end - start + 1
        ax.barh(y, width, left=start - 1, height=0.6,
                color=color, alpha=0.85, zorder=3)
        # 阶段名
        ax.text(start - 0.8, y, name, fontproperties=font_bold,
                fontsize=12, va='center', color=WHITE, zorder=4)
        # 描述
        ax.text(start + width / 2 - 0.5, y, desc, fontproperties=font,
                fontsize=9.5, va='center', ha='center',
                color=WHITE, alpha=0.9, zorder=4)
        # 时间标注
        ax.text(end + 0.2, y, f'Day {start}-{end}', fontproperties=font,
                fontsize=9, va='center', color=LIGHT_GRAY, zorder=4)

    ax.set_xlim(-0.5, 32)
    ax.set_ylim(-0.5, len(phases) - 0.3)
    ax.set_xlabel('备考天数', fontproperties=font, fontsize=13, color=LIGHT_GRAY)
    ax.set_title('腾讯校招 30天备考计划（适合LeetCode 200+基础）',
                 fontproperties=font_bold, fontsize=16, color=WHITE, pad=15)

    ax.set_xticks(range(0, 31, 5))
    ax.set_xticklabels([f'Day {d}' for d in range(0, 31, 5)],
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
    print('✅ 30天备考计划图生成完成')


# ────────────────────────────────────────────────
# 图4：技术面考察维度权重图
# ────────────────────────────────────────────────
def gen_tech_weights():
    categories = ['算法\n数据结构', '计算机\n网络', '操作\n系统', 'C++\n专项', '数据库']
    weights = [5, 4, 4, 5, 3]

    fig, ax = plt.subplots(figsize=(10, 6), dpi=100)
    fig.patch.set_facecolor(DARK_BG)
    ax.set_facecolor(DARK_BG)

    colors = [ACCENT_RED, ACCENT_ORANGE, ACCENT_ORANGE, ACCENT_RED, ACCENT_YELLOW]
    x = np.arange(len(categories))
    bars = ax.bar(x, weights, color=colors, width=0.55, zorder=3)

    # 星形标注
    star_labels = ['⭐⭐⭐⭐⭐', '⭐⭐⭐⭐', '⭐⭐⭐⭐', '⭐⭐⭐⭐⭐', '⭐⭐⭐']
    for i, (bar, stars) in enumerate(zip(bars, star_labels)):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.08,
                stars, ha='center', fontsize=12, color=WHITE, zorder=4)

    # 分值标注
    for bar, val in zip(bars, weights):
        ax.text(bar.get_x() + bar.get_width() / 2,
                bar.get_height() / 2,
                f'{val}/5', ha='center', va='center',
                fontproperties=font_bold, fontsize=18, color=WHITE, zorder=4)

    ax.set_xticks(x)
    ax.set_xticklabels(categories, fontproperties=font, fontsize=14, color=WHITE)
    ax.set_ylim(0, 6.5)
    ax.set_yticks([])
    ax.set_title('腾讯技术面考察维度权重',
                 fontproperties=font_bold, fontsize=17, color=WHITE, pad=15)

    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_visible(False)
    ax.spines['bottom'].set_color('#2A3F5F')
    ax.tick_params(axis='x', bottom=False)

    # 核心提示
    ax.text(0.5, -0.18, '后台/客户端岗位：C++专项权重提升至 ⭐⭐⭐⭐⭐',
            transform=ax.transAxes, ha='center', fontproperties=font,
            fontsize=11, color=LIGHT_GRAY)

    plt.tight_layout()
    plt.savefig(OUT_DIR + '04-技术面考察维度.png', dpi=100,
                bbox_inches='tight', facecolor=DARK_BG)
    plt.close()
    print('✅ 技术面考察维度图生成完成')


# ────────────────────────────────────────────────
# 图5：腾讯追问链示意图
# ────────────────────────────────────────────────
def gen_followup_chain():
    fig, ax = plt.subplots(figsize=(13, 7), dpi=100)
    fig.patch.set_facecolor(DARK_BG)
    ax.set_facecolor(DARK_BG)
    ax.axis('off')
    ax.set_xlim(0, 13)
    ax.set_ylim(0, 7)

    # 标题
    ax.text(6.5, 6.5, '腾讯面试"追问链"模式',
            fontproperties=font_bold, fontsize=18, color=WHITE,
            ha='center', va='center')

    # 4条追问链
    chains = [
        [('LRU\n实现', ACCENT_RED), ('追问：LFU\n怎么做？', ACCENT_ORANGE), ('追问：线程\n安全版本？', ACCENT_YELLOW)],
        [('反转链表\n(206)', ACCENT_RED), ('追问：K个\n一组翻转', ACCENT_ORANGE), ('追问：区间\n反转(92)', ACCENT_YELLOW)],
        [('TCP三次\n握手', TENCENT_BLUE), ('追问：为何\n不是两次？', '#2196F3'), ('追问：TIME_WAIT\n为何等2MSL？', '#64B5F6')],
        [('手撕\n快排', '#9C27B0'), ('追问：堆排序\n怎么写？', '#AB47BC'), ('追问：两者\n复杂度对比？', '#CE93D8')],
    ]

    y_positions = [5.2, 3.9, 2.6, 1.3]
    for row_i, (chain, y) in enumerate(zip(chains, y_positions)):
        for col_i, (text, color) in enumerate(chain):
            x = 1.5 + col_i * 3.8
            # 圆角矩形
            box = patches.FancyBboxPatch(
                (x - 1.0, y - 0.45), 2.1, 0.9,
                boxstyle='round,pad=0.08',
                facecolor=color, edgecolor='white',
                alpha=0.85, linewidth=1, zorder=3
            )
            ax.add_patch(box)
            ax.text(x + 0.05, y, text, fontproperties=font_bold, fontsize=10.5,
                    ha='center', va='center', color=WHITE, zorder=4)
            # 箭头
            if col_i < len(chain) - 1:
                ax.annotate('', xy=(x + 2.8, y), xytext=(x + 1.15, y),
                            arrowprops=dict(arrowstyle='->', color=LIGHT_GRAY,
                                           lw=1.8), zorder=4)

    # 左侧层级标注
    ax.text(0.3, 5.2, '第1层', fontproperties=font, fontsize=9, color=LIGHT_GRAY, va='center')
    ax.text(0.3, 3.9, '第2层', fontproperties=font, fontsize=9, color=LIGHT_GRAY, va='center')
    ax.text(0.3, 2.6, '第3层', fontproperties=font, fontsize=9, color=LIGHT_GRAY, va='center')
    ax.text(0.3, 1.3, '第4层', fontproperties=font, fontsize=9, color=LIGHT_GRAY, va='center')

    # 右侧提示
    tip_box = patches.FancyBboxPatch((9.8, 0.3), 2.8, 1.1,
                                      boxstyle='round,pad=0.1',
                                      facecolor=CARD_BG, edgecolor=TENCENT_BLUE,
                                      linewidth=1.5, zorder=3)
    ax.add_patch(tip_box)
    ax.text(11.2, 0.98, '应对策略：', fontproperties=font_bold, fontsize=10,
            color=TENCENT_BLUE, ha='center', zorder=4)
    ax.text(11.2, 0.6, '每个知识点备到\n能回答3层追问', fontproperties=font, fontsize=9.5,
            color=WHITE, ha='center', zorder=4)

    plt.tight_layout()
    plt.savefig(OUT_DIR + '05-追问链示意图.png', dpi=100,
                bbox_inches='tight', facecolor=DARK_BG)
    plt.close()
    print('✅ 追问链示意图生成完成')


# ────────────────────────────────────────────────
# 图6：各岗位竞争难度对比
# ────────────────────────────────────────────────
def gen_difficulty_chart():
    positions = ['后台开发', '算法工程师', '游戏引擎', '客户端开发', '前端开发', '测试开发']
    stacks = ['C++/Go/Java', 'Python/C++ DL', 'C++图形学', 'C++/iOS/Android', 'JS/TS React', 'Python/Java']
    difficulty = [5, 5, 5, 4, 4, 3]
    colors_map = {5: ACCENT_RED, 4: ACCENT_ORANGE, 3: ACCENT_YELLOW, 2: '#8BC34A', 1: '#4CAF50'}

    fig, ax = plt.subplots(figsize=(11, 6.5), dpi=100)
    fig.patch.set_facecolor(DARK_BG)
    ax.set_facecolor(DARK_BG)

    y = np.arange(len(positions))
    bar_colors = [colors_map[d] for d in difficulty]
    bars = ax.barh(y, difficulty, color=bar_colors, height=0.55, zorder=3)

    # 星级标注
    star_texts = {5: '⭐⭐⭐⭐⭐', 4: '⭐⭐⭐⭐', 3: '⭐⭐⭐'}
    for i, (bar, d, stack) in enumerate(zip(bars, difficulty, stacks)):
        stars = star_texts.get(d, '')
        ax.text(d + 0.05, bar.get_y() + bar.get_height() / 2,
                f' {stars}', va='center', fontsize=11, color=WHITE, zorder=4)
        ax.text(0.1, bar.get_y() + bar.get_height() / 2,
                stack, va='center', fontproperties=font, fontsize=10,
                color=WHITE, alpha=0.75, zorder=4)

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
    print('✅ 岗位竞争难度图生成完成')


# ────────────────────────────────────────────────
# 主程序
# ────────────────────────────────────────────────
if __name__ == '__main__':
    print('开始生成腾讯校招备考攻略配图...\n')
    gen_cover()
    gen_leetcode_chart()
    gen_30day_plan()
    gen_tech_weights()
    gen_followup_chain()
    gen_difficulty_chart()
    print('\n全部配图生成完成！')
    print(f'保存路径：{OUT_DIR}')
