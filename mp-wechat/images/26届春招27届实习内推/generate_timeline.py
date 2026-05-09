import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np

# 设置中文字体
chinese_font = fm.FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')

# 创建画布
fig, ax = plt.subplots(figsize=(14, 8), dpi=100)
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
ax.axis('off')

# 标题
ax.text(5, 9.2, '春招/实习黄金时间线', fontproperties=chinese_font,
        fontsize=28, fontweight='bold', ha='center', color='#1a73e8')

# 定义三个月份的位置和颜色
months = [
    {'name': '3月', 'x': 1.5, 'color': '#34a853', 'title': '黄金投递期'},
    {'name': '4月', 'x': 5, 'color': '#fbbc04', 'title': '面试集中期'},
    {'name': '5月', 'x': 8.5, 'color': '#ea4335', 'title': 'Offer发放期'}
]

# 绘制时间线箭头
arrow = FancyArrowPatch((1, 7), (9, 7),
                       arrowstyle='->', mutation_scale=30,
                       linewidth=3, color='#5f6368', zorder=1)
ax.add_patch(arrow)

# 绘制每个月份的信息
for month in months:
    # 月份圆圈
    circle = plt.Circle((month['x'], 7), 0.4, color=month['color'], zorder=2)
    ax.add_patch(circle)

    # 月份文字
    ax.text(month['x'], 7, month['name'], fontproperties=chinese_font,
            fontsize=18, fontweight='bold', ha='center', va='center',
            color='white', zorder=3)

    # 月份标题
    ax.text(month['x'], 7.8, month['title'], fontproperties=chinese_font,
            fontsize=16, fontweight='bold', ha='center', color=month['color'])

# 3月的详细信息
march_items = [
    '✓ 大部分公司开启春招/实习招聘',
    '✓ 内推码开始发放',
    '✓ 简历投递高峰期'
]
y_pos = 5.8
for item in march_items:
    ax.text(1.5, y_pos, item, fontproperties=chinese_font,
            fontsize=12, ha='center', va='top', color='#202124')
    y_pos -= 0.5

# 4月的详细信息
april_items = [
    '✓ 笔试、面试集中期',
    '✓ 部分岗位开始招满',
    '✓ 内推码逐渐用完'
]
y_pos = 5.8
for item in april_items:
    ax.text(5, y_pos, item, fontproperties=chinese_font,
            fontsize=12, ha='center', va='top', color='#202124')
    y_pos -= 0.5

# 5月的详细信息
may_items = [
    '✓ Offer发放期',
    '✓ 大部分岗位已关闭',
    '✓ 错过就要等秋招'
]
y_pos = 5.8
for item in may_items:
    ax.text(8.5, y_pos, item, fontproperties=chinese_font,
            fontsize=12, ha='center', va='top', color='#202124')
    y_pos -= 0.5

# 底部结论框
conclusion_box = FancyBboxPatch((1, 1.5), 8, 1.2,
                               boxstyle="round,pad=0.1",
                               facecolor='#e8f0fe',
                               edgecolor='#1a73e8',
                               linewidth=2)
ax.add_patch(conclusion_box)

ax.text(5, 2.4, '⚡ 关键结论', fontproperties=chinese_font,
        fontsize=14, fontweight='bold', ha='center', color='#1a73e8')
ax.text(5, 1.9, '3月投递，4月面试，5月拿offer', fontproperties=chinese_font,
        fontsize=16, fontweight='bold', ha='center', color='#202124')

# 警告提示
ax.text(5, 0.8, '⚠️ 错过3月，机会就少了！', fontproperties=chinese_font,
        fontsize=14, fontweight='bold', ha='center', color='#ea4335')

plt.tight_layout()
plt.savefig('/home/lpzone/auto-claude-writing-agent-pub/mp-wechat/images/26届春招27届实习内推/时间线图表.png',
            dpi=150, bbox_inches='tight', facecolor='white')
print("时间线图表生成成功！")
