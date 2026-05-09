import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import matplotlib.patches as patches
import numpy as np

# 设置中文字体
chinese_font = fm.FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')
chinese_font_bold = fm.FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc')

# ============================================================
# 图1：封面图
# ============================================================
fig1 = plt.figure(figsize=(16, 9), dpi=75)
ax1 = fig1.add_subplot(111)
ax1.set_xlim(0, 16)
ax1.set_ylim(0, 9)
ax1.axis('off')

# 背景渐变
gradient = np.linspace(0, 1, 256).reshape(1, -1)
ax1.imshow(gradient, extent=[0, 16, 0, 9], aspect='auto',
           cmap=plt.cm.Blues, alpha=0.15, zorder=0)

# 背景色块
bg = patches.FancyBboxPatch((0, 0), 16, 9,
    boxstyle="square,pad=0", facecolor='#0a1628', zorder=1)
ax1.add_patch(bg)

# 装饰线条
for i, y in enumerate([1.5, 7.5]):
    ax1.plot([1, 15], [y, y], color='#1a73e8', linewidth=1.5, alpha=0.5, zorder=2)

# 左侧色块装饰
left_bar = patches.FancyBboxPatch((0.8, 2.5), 0.15, 4,
    boxstyle="square,pad=0", facecolor='#1a73e8', zorder=2)
ax1.add_patch(left_bar)

# 主标题
ax1.text(8, 6.2, '2026年阿里算法岗位',
         fontproperties=chinese_font_bold, fontsize=38,
         color='white', ha='center', va='center', zorder=3)
ax1.text(8, 5.0, 'LeetCode 高频题和备考建议',
         fontproperties=chinese_font_bold, fontsize=32,
         color='#4da6ff', ha='center', va='center', zorder=3)

# 数字亮点
ax1.text(8, 3.5, '18道高频题  ·  3阶段刷题计划  ·  非算法题备考',
         fontproperties=chinese_font, fontsize=18,
         color='#aaccff', ha='center', va='center', zorder=3)

# 数据来源标注
ax1.text(8, 2.2, '数据来源：牛客网真实面经 | LeetcodeTop 开源项目',
         fontproperties=chinese_font, fontsize=13,
         color='#6688aa', ha='center', va='center', zorder=3)

# 右下角装饰数字
ax1.text(14.5, 1.2, '18',
         fontproperties=chinese_font_bold, fontsize=72,
         color='#1a73e8', ha='center', va='center', alpha=0.2, zorder=2)

plt.tight_layout(pad=0)
plt.savefig('封面图.png', dpi=100, bbox_inches='tight', facecolor='#0a1628')
plt.close()
print("封面图生成完成")

# ============================================================
# 图2：题目类型分布饼图
# ============================================================
fig2, ax2 = plt.subplots(figsize=(10, 7), dpi=100)
ax2.set_facecolor('#f8f9fa')
fig2.patch.set_facecolor('#f8f9fa')

labels = ['动态规划\n5题', '树相关\n4题', '链表相关\n3题', '其他专题\n6题']
sizes = [5, 4, 3, 6]
colors = ['#1a73e8', '#34a853', '#fbbc04', '#ea4335']
explode = (0.05, 0.05, 0.05, 0.05)

wedges, texts, autotexts = ax2.pie(
    sizes, explode=explode, labels=None,
    colors=colors, autopct='%1.0f%%',
    shadow=False, startangle=90,
    pctdistance=0.75,
    wedgeprops=dict(linewidth=2, edgecolor='white')
)

for autotext in autotexts:
    autotext.set_fontsize(14)
    autotext.set_fontweight('bold')
    autotext.set_color('white')

# 图例
legend_labels = [f'{l}  ({s}题)' for l, s in zip(['动态规划', '树相关', '链表相关', '其他专题'], sizes)]
legend = ax2.legend(wedges, legend_labels,
                    title="题目类型",
                    loc="center left",
                    bbox_to_anchor=(1, 0, 0.5, 1),
                    prop=chinese_font,
                    title_fontproperties=chinese_font)

ax2.set_title('阿里算法岗 LeetCode 高频题 — 类型分布（共18题）',
              fontproperties=chinese_font_bold, fontsize=16, pad=20, color='#333333')

plt.tight_layout()
plt.savefig('题目类型分布.png', dpi=100, bbox_inches='tight', facecolor='#f8f9fa')
plt.close()
print("题目类型分布图生成完成")

# ============================================================
# 图3：难度分布柱状图
# ============================================================
fig3, ax3 = plt.subplots(figsize=(10, 6), dpi=100)
ax3.set_facecolor('#f8f9fa')
fig3.patch.set_facecolor('#f8f9fa')

categories = ['简单题', '中等题', '困难题']
values = [7, 7, 4]
colors_bar = ['#34a853', '#fbbc04', '#ea4335']

bars = ax3.bar(categories, values, color=colors_bar, width=0.5,
               edgecolor='white', linewidth=2)

# 数值标签
for bar, val in zip(bars, values):
    ax3.text(bar.get_x() + bar.get_width()/2., bar.get_height() + 0.1,
             f'{val}题\n({val/18*100:.0f}%)',
             ha='center', va='bottom',
             fontproperties=chinese_font_bold, fontsize=14, color='#333333')

ax3.set_ylim(0, 10)
ax3.set_ylabel('题目数量', fontproperties=chinese_font, fontsize=13, color='#555555')
ax3.set_title('阿里算法岗 LeetCode 高频题 — 难度分布',
              fontproperties=chinese_font_bold, fontsize=16, pad=15, color='#333333')

ax3.set_xticklabels(categories, fontproperties=chinese_font, fontsize=14)
ax3.yaxis.set_tick_params(labelsize=12)
ax3.spines['top'].set_visible(False)
ax3.spines['right'].set_visible(False)
ax3.grid(axis='y', alpha=0.3)

plt.tight_layout()
plt.savefig('难度分布.png', dpi=100, bbox_inches='tight', facecolor='#f8f9fa')
plt.close()
print("难度分布图生成完成")

# ============================================================
# 图4：3阶段刷题计划时间轴
# ============================================================
fig4, ax4 = plt.subplots(figsize=(14, 6), dpi=100)
ax4.set_facecolor('#f8f9fa')
fig4.patch.set_facecolor('#f8f9fa')
ax4.set_xlim(0, 14)
ax4.set_ylim(0, 6)
ax4.axis('off')

# 标题
ax4.text(7, 5.5, '3阶段刷题计划（共12天）',
         fontproperties=chinese_font_bold, fontsize=18,
         color='#333333', ha='center', va='center')

# 时间轴主线
ax4.plot([1, 13], [3, 3], color='#cccccc', linewidth=3, zorder=1)

# 阶段数据
stages = [
    {'x': 2.5, 'title': '第一阶段', 'sub': '动态规划专题', 'days': '5天 · 5题',
     'color': '#1a73e8', 'detail': '最大子序和→LCS\n→编辑距离→通配符\n→铺瓷砖'},
    {'x': 7, 'title': '第二阶段', 'sub': '链表+树专题', 'days': '4天 · 7题',
     'color': '#34a853', 'detail': '反转链表→反转II\n→重排链表\n→树的遍历×4'},
    {'x': 11.5, 'title': '第三阶段', 'sub': '其他专题', 'days': '3天 · 6题',
     'color': '#ea4335', 'detail': '第K大元素\n→合并区间→全排列\n→解数独→剑指×2'},
]

for s in stages:
    # 圆点
    circle = plt.Circle((s['x'], 3), 0.35, color=s['color'], zorder=3)
    ax4.add_patch(circle)

    # 上方文字
    ax4.text(s['x'], 4.0, s['title'],
             fontproperties=chinese_font_bold, fontsize=14,
             color=s['color'], ha='center', va='center')
    ax4.text(s['x'], 3.55, s['sub'],
             fontproperties=chinese_font, fontsize=12,
             color='#555555', ha='center', va='center')

    # 下方文字
    ax4.text(s['x'], 2.4, s['days'],
             fontproperties=chinese_font_bold, fontsize=12,
             color=s['color'], ha='center', va='center')
    ax4.text(s['x'], 1.5, s['detail'],
             fontproperties=chinese_font, fontsize=10,
             color='#777777', ha='center', va='center')

# 天数标注
ax4.text(4.75, 3.15, '→', fontsize=16, color='#aaaaaa', ha='center', va='center')
ax4.text(9.25, 3.15, '→', fontsize=16, color='#aaaaaa', ha='center', va='center')

plt.tight_layout()
plt.savefig('刷题计划时间轴.png', dpi=100, bbox_inches='tight', facecolor='#f8f9fa')
plt.close()
print("刷题计划时间轴生成完成")

print("\n✅ 所有图片生成完成！")
