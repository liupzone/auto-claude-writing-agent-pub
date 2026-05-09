import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch
import numpy as np

# 设置中文字体
chinese_font = fm.FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')

# 创建画布 (16:9比例)
fig = plt.figure(figsize=(16, 9), dpi=100, facecolor='white')
ax = fig.add_subplot(111)
ax.set_xlim(0, 16)
ax.set_ylim(0, 9)
ax.axis('off')

# 背景渐变色 (深蓝到浅蓝)
gradient = np.linspace(0, 1, 256).reshape(1, -1)
gradient = np.vstack((gradient, gradient))
ax.imshow(gradient, extent=[0, 16, 0, 9], aspect='auto', cmap='Blues', alpha=0.3)

# 主标题
ax.text(8, 6.5, '2026年腾讯测试开发',
        fontproperties=chinese_font, fontsize=48, fontweight='bold',
        ha='center', va='center', color='#1a73e8')

ax.text(8, 5.5, 'LeetCode高频题汇总',
        fontproperties=chinese_font, fontsize=48, fontweight='bold',
        ha='center', va='center', color='#1a73e8')

# 副标题 - 三个关键数据
data_y = 3.8
box_width = 3.5
box_height = 1.2
spacing = 0.3

# 数据1: 31道题
box1 = FancyBboxPatch((1.5, data_y), box_width, box_height,
                       boxstyle="round,pad=0.1",
                       edgecolor='#1a73e8', facecolor='#e8f0fe', linewidth=2)
ax.add_patch(box1)
ax.text(3.25, data_y + 0.75, '31道题',
        fontproperties=chinese_font, fontsize=32, fontweight='bold',
        ha='center', va='center', color='#1a73e8')
ax.text(3.25, data_y + 0.25, '刷题压力最小',
        fontproperties=chinese_font, fontsize=18,
        ha='center', va='center', color='#5f6368')

# 数据2: 最高频7次
box2 = FancyBboxPatch((6.25, data_y), box_width, box_height,
                       boxstyle="round,pad=0.1",
                       edgecolor='#ea4335', facecolor='#fce8e6', linewidth=2)
ax.add_patch(box2)
ax.text(8, data_y + 0.75, '最高频7次',
        fontproperties=chinese_font, fontsize=32, fontweight='bold',
        ha='center', va='center', color='#ea4335')
ax.text(8, data_y + 0.25, '高度集中',
        fontproperties=chinese_font, fontsize=18,
        ha='center', va='center', color='#5f6368')

# 数据3: 10道核心题
box3 = FancyBboxPatch((11, data_y), box_width, box_height,
                       boxstyle="round,pad=0.1",
                       edgecolor='#34a853', facecolor='#e6f4ea', linewidth=2)
ax.add_patch(box3)
ax.text(12.75, data_y + 0.75, '10道核心题',
        fontproperties=chinese_font, fontsize=32, fontweight='bold',
        ha='center', va='center', color='#34a853')
ax.text(12.75, data_y + 0.25, '覆盖80%考点',
        fontproperties=chinese_font, fontsize=18,
        ha='center', va='center', color='#5f6368')

# 底部装饰 - 代码元素
code_lines = [
    'def slidingWindow(s):',
    '    left, right = 0, 0',
    '    window = {}',
    '    # 滑动窗口核心逻辑',
]

code_y = 1.8
for i, line in enumerate(code_lines):
    ax.text(1.5, code_y - i*0.35, line,
            fontfamily='monospace', fontsize=14,
            ha='left', va='center', color='#5f6368', alpha=0.6)

# 底部标注
ax.text(8, 0.5, '基于真实面经整理 | 按频度排序',
        fontproperties=chinese_font, fontsize=16,
        ha='center', va='center', color='#5f6368', alpha=0.8)

# 保存图片
plt.savefig('/home/lpzone/auto-claude-writing-agent-pub/mp-wechat/images/腾讯测试开发LeetCode高频题/封面图.png',
            dpi=100, bbox_inches='tight', facecolor='white', pad_inches=0.2)
print("封面图生成成功！")
plt.close()
