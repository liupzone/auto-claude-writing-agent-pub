import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import numpy as np

# 设置中文字体
chinese_font = fm.FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')

# 创建画布
fig, ax = plt.subplots(figsize=(12, 8), dpi=100, facecolor='white')

# 数据
positions = ['测试开发', '客户端开发', '后端开发']
题目数量 = [31, 68, 200]
最高频度 = [7, 4, 32]

x = np.arange(len(positions))
width = 0.35

# 绘制柱状图
bars1 = ax.bar(x - width/2, 题目数量, width, label='题目数量', color='#1a73e8', alpha=0.8)
bars2 = ax.bar(x + width/2, 最高频度, width, label='最高频度', color='#ea4335', alpha=0.8)

# 添加数值标签
for bar in bars1:
    height = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2., height,
            f'{int(height)}道',
            fontproperties=chinese_font, fontsize=14, fontweight='bold',
            ha='center', va='bottom', color='#1a73e8')

for bar in bars2:
    height = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2., height,
            f'{int(height)}次',
            fontproperties=chinese_font, fontsize=14, fontweight='bold',
            ha='center', va='bottom', color='#ea4335')

# 设置标题和标签
ax.set_title('腾讯三大岗位LeetCode题目对比',
             fontproperties=chinese_font, fontsize=24, fontweight='bold', pad=20)
ax.set_xlabel('岗位', fontproperties=chinese_font, fontsize=16, labelpad=10)
ax.set_ylabel('数量', fontproperties=chinese_font, fontsize=16, labelpad=10)
ax.set_xticks(x)
ax.set_xticklabels(positions, fontproperties=chinese_font, fontsize=14)
ax.legend(prop=chinese_font, fontsize=14, loc='upper left')

# 添加网格
ax.grid(axis='y', alpha=0.3, linestyle='--')
ax.set_axisbelow(True)

# 添加说明文字
ax.text(0.5, 0.95, '测试开发刷题压力最小：31道题 vs 后端200+道',
        transform=ax.transAxes,
        fontproperties=chinese_font, fontsize=12,
        ha='center', va='top', color='#5f6368',
        bbox=dict(boxstyle='round', facecolor='#e8f0fe', alpha=0.5))

plt.tight_layout()
plt.savefig('/home/lpzone/auto-claude-writing-agent-pub/mp-wechat/images/腾讯测试开发LeetCode高频题/岗位对比图.png',
            dpi=100, bbox_inches='tight', facecolor='white')
print("岗位对比图生成成功！")
plt.close()
