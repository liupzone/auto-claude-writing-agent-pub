import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

# 设置中文字体
chinese_font = fm.FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')

# 创建画布
fig, ax = plt.subplots(figsize=(14, 10), dpi=100, facecolor='white')
ax.set_xlim(0, 14)
ax.set_ylim(0, 10)
ax.axis('off')

# 标题
ax.text(7, 9.2, '腾讯测试开发备考路线图',
        fontproperties=chinese_font, fontsize=32, fontweight='bold',
        ha='center', va='center', color='#1a73e8')

# 阶段1
stage1_y = 7.5
box1 = FancyBboxPatch((1, stage1_y), 4, 1.2,
                       boxstyle="round,pad=0.1",
                       edgecolor='#ea4335', facecolor='#fce8e6', linewidth=3)
ax.add_patch(box1)
ax.text(3, stage1_y + 0.85, '第一阶段：必刷',
        fontproperties=chinese_font, fontsize=20, fontweight='bold',
        ha='center', va='center', color='#ea4335')
ax.text(3, stage1_y + 0.45, '1道题 | 1-2天',
        fontproperties=chinese_font, fontsize=14,
        ha='center', va='center', color='#5f6368')
ax.text(3, stage1_y + 0.1, '无重复字符的最长子串(7次)',
        fontproperties=chinese_font, fontsize=12,
        ha='center', va='center', color='#5f6368')

# 箭头1
arrow1 = FancyArrowPatch((5.2, stage1_y + 0.6), (6.8, stage1_y + 0.6),
                         arrowstyle='->', mutation_scale=30, linewidth=2,
                         color='#5f6368')
ax.add_patch(arrow1)

# 阶段2
box2 = FancyBboxPatch((7, stage1_y), 4, 1.2,
                       boxstyle="round,pad=0.1",
                       edgecolor='#fbbc04', facecolor='#fef7e0', linewidth=3)
ax.add_patch(box2)
ax.text(9, stage1_y + 0.85, '第二阶段：优先刷',
        fontproperties=chinese_font, fontsize=20, fontweight='bold',
        ha='center', va='center', color='#fbbc04')
ax.text(9, stage1_y + 0.45, '3道题 | 2-3天',
        fontproperties=chinese_font, fontsize=14,
        ha='center', va='center', color='#5f6368')
ax.text(9, stage1_y + 0.1, '基本计算器II、搜索矩阵、相同的树',
        fontproperties=chinese_font, fontsize=11,
        ha='center', va='center', color='#5f6368')

# 箭头2（向下）
arrow2 = FancyArrowPatch((9, stage1_y - 0.1), (9, 5.9),
                         arrowstyle='->', mutation_scale=30, linewidth=2,
                         color='#5f6368')
ax.add_patch(arrow2)

# 阶段3
stage3_y = 4.5
box3 = FancyBboxPatch((7, stage3_y), 4, 1.2,
                       boxstyle="round,pad=0.1",
                       edgecolor='#34a853', facecolor='#e6f4ea', linewidth=3)
ax.add_patch(box3)
ax.text(9, stage3_y + 0.85, '第三阶段：时间充裕',
        fontproperties=chinese_font, fontsize=20, fontweight='bold',
        ha='center', va='center', color='#34a853')
ax.text(9, stage3_y + 0.45, '5道题 | 4-5天',
        fontproperties=chinese_font, fontsize=14,
        ha='center', va='center', color='#5f6368')
ax.text(9, stage3_y + 0.1, '手撕快排⭐、有效括号、LCS等',
        fontproperties=chinese_font, fontsize=11,
        ha='center', va='center', color='#5f6368')

# 箭头3（向左）
arrow3 = FancyArrowPatch((6.8, stage3_y + 0.6), (5.2, stage3_y + 0.6),
                         arrowstyle='->', mutation_scale=30, linewidth=2,
                         color='#5f6368')
ax.add_patch(arrow3)

# 阶段4
box4 = FancyBboxPatch((1, stage3_y), 4, 1.2,
                       boxstyle="round,pad=0.1",
                       edgecolor='#4285f4', facecolor='#e8f0fe', linewidth=3)
ax.add_patch(box4)
ax.text(3, stage3_y + 0.85, '第四阶段：查漏补缺',
        fontproperties=chinese_font, fontsize=20, fontweight='bold',
        ha='center', va='center', color='#4285f4')
ax.text(3, stage3_y + 0.45, '21道题 | 按需刷',
        fontproperties=chinese_font, fontsize=14,
        ha='center', va='center', color='#5f6368')
ax.text(3, stage3_y + 0.1, 'DP、链表、回溯等低频题',
        fontproperties=chinese_font, fontsize=11,
        ha='center', va='center', color='#5f6368')

# 箭头4（向下）
arrow4 = FancyArrowPatch((3, stage3_y - 0.1), (3, 3.4),
                         arrowstyle='->', mutation_scale=30, linewidth=2,
                         color='#5f6368')
ax.add_patch(arrow4)

# 最终目标
goal_y = 2
goal_box = FancyBboxPatch((2, goal_y), 10, 1.2,
                          boxstyle="round,pad=0.15",
                          edgecolor='#9c27b0', facecolor='#f3e5f5', linewidth=4)
ax.add_patch(goal_box)
ax.text(7, goal_y + 0.75, '✅ 成功拿到腾讯测试开发 Offer',
        fontproperties=chinese_font, fontsize=24, fontweight='bold',
        ha='center', va='center', color='#9c27b0')
ax.text(7, goal_y + 0.25, '总计：9道核心题 + 按需补充',
        fontproperties=chinese_font, fontsize=14,
        ha='center', va='center', color='#5f6368')

# 底部说明
ax.text(7, 0.5, '建议：前三阶段必做（9道题，7-10天），第四阶段按时间和薄弱环节选择性刷题',
        fontproperties=chinese_font, fontsize=12,
        ha='center', va='center', color='#5f6368', style='italic')

plt.tight_layout()
plt.savefig('/home/lpzone/auto-claude-writing-agent-pub/mp-wechat/images/腾讯测试开发LeetCode高频题/备考路线图.png',
            dpi=100, bbox_inches='tight', facecolor='white')
print("备考路线图生成成功！")
plt.close()
