import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import numpy as np

# 设置中文字体
chinese_font = fm.FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')

# 创建画布
fig, ax = plt.subplots(figsize=(12, 8), dpi=100, facecolor='white')

# 数据
频度 = ['7次', '3次', '2次', '1次']
题目数量 = [1, 3, 5, 21]
颜色 = ['#ea4335', '#fbbc04', '#34a853', '#4285f4']

# 绘制饼图
wedges, texts, autotexts = ax.pie(题目数量, labels=频度, autopct='%1.1f%%',
                                     colors=颜色, startangle=90,
                                     textprops={'fontproperties': chinese_font, 'fontsize': 14})

# 设置百分比文字样式
for autotext in autotexts:
    autotext.set_color('white')
    autotext.set_fontsize(16)
    autotext.set_fontweight('bold')

# 添加图例
legend_labels = [f'{频度[i]}：{题目数量[i]}道' for i in range(len(频度))]
ax.legend(legend_labels, prop=chinese_font, fontsize=12, loc='upper left', bbox_to_anchor=(1, 1))

# 标题
ax.set_title('腾讯测试开发LeetCode题目频度分布',
             fontproperties=chinese_font, fontsize=24, fontweight='bold', pad=20)

# 添加说明
fig.text(0.5, 0.05, '高频题（3次+）仅4道，占比12.9%，但覆盖核心考点',
         fontproperties=chinese_font, fontsize=12, ha='center', color='#5f6368')

plt.tight_layout()
plt.savefig('/home/lpzone/auto-claude-writing-agent-pub/mp-wechat/images/腾讯测试开发LeetCode高频题/频度分布图.png',
            dpi=100, bbox_inches='tight', facecolor='white')
print("频度分布图生成成功！")
plt.close()
