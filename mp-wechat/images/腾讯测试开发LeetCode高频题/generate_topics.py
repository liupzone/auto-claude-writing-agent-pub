import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import numpy as np

# 设置中文字体
chinese_font = fm.FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')

# 创建画布
fig, ax = plt.subplots(figsize=(12, 8), dpi=100, facecolor='white')

# 数据
考点 = ['字符串/\n滑动窗口', '栈的应用', '二分查找/\n矩阵', '树', '动态规划', '手撕排序']
题目数量 = [7, 5, 5, 4, 5, 2]
颜色 = ['#ea4335', '#fbbc04', '#34a853', '#4285f4', '#9c27b0', '#ff6d00']

# 绘制横向柱状图
y_pos = np.arange(len(考点))
bars = ax.barh(y_pos, 题目数量, color=颜色, alpha=0.8)

# 添加数值标签
for i, bar in enumerate(bars):
    width = bar.get_width()
    ax.text(width + 0.2, bar.get_y() + bar.get_height()/2,
            f'{int(width)}道',
            fontproperties=chinese_font, fontsize=14, fontweight='bold',
            ha='left', va='center', color=颜色[i])

# 设置标题和标签
ax.set_title('腾讯测试开发核心考点分布',
             fontproperties=chinese_font, fontsize=24, fontweight='bold', pad=20)
ax.set_xlabel('题目数量', fontproperties=chinese_font, fontsize=16, labelpad=10)
ax.set_yticks(y_pos)
ax.set_yticklabels(考点, fontproperties=chinese_font, fontsize=14)

# 添加网格
ax.grid(axis='x', alpha=0.3, linestyle='--')
ax.set_axisbelow(True)

# 设置x轴范围
ax.set_xlim(0, max(题目数量) + 2)

# 添加说明文字
ax.text(0.5, 0.02, '字符串/滑动窗口是绝对核心，无重复字符的最长子串出现7次',
        transform=ax.transAxes,
        fontproperties=chinese_font, fontsize=12,
        ha='center', va='bottom', color='#5f6368',
        bbox=dict(boxstyle='round', facecolor='#fce8e6', alpha=0.5))

plt.tight_layout()
plt.savefig('/home/lpzone/auto-claude-writing-agent-pub/mp-wechat/images/腾讯测试开发LeetCode高频题/考点分布图.png',
            dpi=100, bbox_inches='tight', facecolor='white')
print("考点分布图生成成功！")
plt.close()
