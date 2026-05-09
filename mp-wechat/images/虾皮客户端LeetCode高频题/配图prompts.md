# 虾皮客户端开发LeetCode高频题 - 配图Prompts

## 配图1：封面图

### 图片描述（中文）
虾皮（Shopee）客户端开发主题封面图，包含：
- 主标题："虾皮客户端开发LeetCode高频题全解析"
- 副标题："29题精准备考指南"
- 视觉元素：代码、移动设备、虾皮Logo色系（橙色#EE4D2D）
- 风格：现代、科技感、专业

### Prompt Version 1（通用版）
```
A modern tech-themed cover image for Shopee mobile development interview preparation.
Main title: "Shopee Client Development LeetCode High-Frequency Questions"
Subtitle: "29 Questions Precise Preparation Guide"
Visual elements: code snippets, mobile device silhouette, orange accent color (#EE4D2D)
Style: clean, professional, tech-focused
Aspect ratio: 16:9
Background: gradient from white to light orange
```

### Prompt Version 2（细节增强版）
```
Professional cover image for technical interview guide, 16:9 aspect ratio.
Main title in bold sans-serif font: "虾皮客户端开发LeetCode高频题全解析"
Subtitle: "29题精准备考指南"
Visual composition:
- Left side: abstract mobile phone outline with code snippets overlay
- Right side: data visualization elements (bar charts, numbers)
- Color scheme: Shopee orange (#EE4D2D), white, light gray (#F5F5F5)
- Background: subtle gradient, modern and clean
- Include small icons: linked list, binary tree, algorithm symbols
Style: minimalist, professional, tech industry standard
```

### Prompt Version 3（风格化版）
```
Eye-catching tech interview preparation cover, cinematic lighting.
Title: "Shopee Client Development - 29 LeetCode Questions"
Visual style: isometric 3D illustration
Elements:
- Floating code blocks with syntax highlighting
- 3D mobile device mockup showing app interface
- Abstract data structures (linked lists, trees) as 3D objects
- Shopee brand color orange as primary accent
- Soft shadows and depth of field
- Modern, engaging, slightly playful but professional
Lighting: soft ambient with orange rim light
Resolution: high quality, suitable for social media
```

### 建议尺寸
- 横版：1200x675 (16:9) - 推荐用于封面
- 微信公众号封面：900x383

### 备选方案
如果AI生成效果不好，可以使用Python生成简洁版封面图（纯色背景+文字+简单图形）

---

## 配图2：数据速览图

### 图片描述（中文）
数据统计信息图，展示虾皮客户端开发面试的核心数据：
- 题目总数：29题
- 最高频题目：53题（5次）
- 链表题目：9题（31%）
- 树相关题目：8题（28%）
- 简单题：16题（55%）
- 中等题：11题（38%）
- 困难题：2题（7%）

### Prompt Version 1（通用版）
```
Clean infographic showing interview statistics.
Data points:
- Total: 29 questions
- Most frequent: Question 53 (5 times)
- Linked List: 9 questions (31%)
- Tree: 8 questions (28%)
- Easy: 16 (55%), Medium: 11 (38%), Hard: 2 (7%)
Style: modern data visualization, icons for each category
Color scheme: orange, blue, gray
Layout: grid or card-based
```

### Prompt Version 2（细节增强版）
```
Professional data dashboard infographic, 1200x800px.
Title: "数据速览"
Layout: 3x3 grid of data cards
Each card contains:
- Icon (emoji-style or line icon)
- Large number (primary data)
- Label text
- Optional percentage bar
Color coding:
- Orange (#EE4D2D) for highlights
- Blue (#1890FF) for secondary data
- Gray (#8C8C8C) for labels
Typography: clean sans-serif, hierarchy clear
Background: white with subtle shadows for depth
```

### Prompt Version 3（风格化版）
```
Modern animated-style infographic with depth.
Visual style: flat design with long shadows
Data presented as:
- Large circular progress indicators for percentages
- Number counters with icons
- Mini bar charts for comparisons
Color palette: vibrant orange, teal, purple accents
Layout: asymmetric but balanced
Include subtle patterns or textures in background
Style inspiration: Dribbble top shots, modern SaaS dashboards
```

### 建议尺寸
- 1200x800 (3:2)

### 备选方案（Python生成）
使用matplotlib创建柱状图和饼图，展示题目类型分布和难度分布

---

## 配图3：题目类型分布图

### 图片描述（中文）
饼图或柱状图，展示题目类型分布：
- 链表：9题（31%）
- 树：8题（28%）
- 动态规划：6题（21%）
- 排序/查找：5题（17%）
- 其他：4题（3%）

### Prompt Version 1（通用版）
```
Pie chart showing question type distribution.
Categories:
- Linked List: 31%
- Tree: 28%
- Dynamic Programming: 21%
- Sorting/Searching: 17%
- Others: 3%
Style: clean, modern, with labels and percentages
Color scheme: distinct colors for each category
```

### Prompt Version 2（细节增强版）
```
Professional donut chart with legend, 1000x1000px.
Title: "题目类型分布"
Chart specifications:
- Donut chart (hollow center)
- Each segment labeled with percentage
- Legend on the right with icons
- Color palette: orange, blue, green, purple, gray
- Center text: "29题总计"
- Subtle drop shadow
- Clean white background
Typography: modern sans-serif
```

### Prompt Version 3（风格化版）
```
Creative data visualization combining pie chart and icons.
Style: isometric 3D pie chart
Each slice:
- Different height based on percentage
- Icon representing the category (chain for linked list, tree for tree problems)
- Gradient fill
- Floating labels with connecting lines
Lighting: soft top-down light with shadows
Background: minimal, light gradient
Modern, engaging, suitable for tech audience
```

### 建议尺寸
- 方形：1000x1000

### 备选方案（Python生成）
```python
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm

# 数据
categories = ['链表\n31%', '树\n28%', '动态规划\n21%', '排序/查找\n17%', '其他\n3%']
sizes = [31, 28, 21, 17, 3]
colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A', '#D3D3D3']

# 创建饼图
fig, ax = plt.subplots(figsize=(10, 10))
ax.pie(sizes, labels=categories, colors=colors, autopct='%1.0f%%', startangle=90)
ax.axis('equal')
plt.title('题目类型分布', fontsize=20, fontweight='bold')
plt.savefig('题目类型分布.png', dpi=100, bbox_inches='tight')
```

---

## 配图4：三阶段备考计划图

### 图片描述（中文）
时间轴图，展示三阶段备考计划：
- 第一阶段（1周）：基础巩固，6题
- 第二阶段（2周）：类型突破，23题
- 第三阶段（1周）：查漏补缺，模拟面试

### Prompt Version 1（通用版）
```
Timeline infographic showing 3-stage study plan.
Stages:
1. Week 1: Foundation (6 questions)
2. Week 2-3: Category Breakthrough (23 questions)
3. Week 4: Review & Mock Interview
Style: horizontal timeline with milestones
Color scheme: orange gradient
Icons for each stage
```

### Prompt Version 2（细节增强版）
```
Professional roadmap infographic, 1400x600px.
Title: "三阶段备考计划"
Layout: horizontal timeline from left to right
Each stage:
- Large number badge (1, 2, 3)
- Stage name in bold
- Duration (1周, 2周, 1周)
- Key tasks in bullet points
- Progress indicator
Visual elements:
- Connecting line between stages
- Icons: book, code, trophy
- Color progression: light orange → orange → dark orange
Background: white with subtle grid pattern
```

### Prompt Version 3（风格化版）
```
Modern journey map with 3D elements.
Style: isometric illustration
Visual metaphor: climbing stairs or mountain path
Each stage represented as:
- Platform or checkpoint
- Character figure progressing
- Floating task cards
- Achievement badges
Color scheme: vibrant orange, blue accents
Lighting: soft ambient with highlights
Style: friendly, motivational, game-like but professional
```

### 建议尺寸
- 横版：1400x600

### 备选方案（Python生成）
使用matplotlib创建甘特图样式的时间轴

---

## 配图5：高频题Top6图

### 图片描述（中文）
展示超高频和高频题目（6题）：
1. 最大子序和（5次）
2. 反转链表（3次）
3. 平衡二叉树（2次）
4. 二叉树的前序遍历（2次）
5. 螺旋矩阵（2次）
6. 链表中倒数第k个节点（2次）

### Prompt Version 1（通用版）
```
Ranking list showing top 6 high-frequency questions.
Format: numbered list with:
- Question number and name
- Frequency count (5x, 3x, 2x)
- Difficulty badge (Easy/Medium)
Style: clean card design
Color scheme: gold for #1, silver for #2, bronze for #3-6
```

### Prompt Version 2（细节增强版）
```
Professional ranking infographic, 1000x1200px.
Title: "高频题Top6"
Layout: vertical list of cards
Each card contains:
- Rank number (large, on left)
- Question number and name
- Frequency indicator (star icons or number badge)
- Difficulty tag (colored pill)
- Small icon representing question type
Visual hierarchy:
- Top 2 questions highlighted (larger, different color)
- Remaining 4 in consistent style
Color scheme:
- Rank 1: gold gradient
- Rank 2: silver gradient
- Rank 3-6: orange to light orange
Typography: clear hierarchy, sans-serif
```

### Prompt Version 3（风格化版）
```
Podium-style visualization with 3D elements.
Visual metaphor: award podium
Top 3 questions on elevated platforms
Remaining 3 as floating cards
Each element includes:
- Trophy or medal icon
- Question name
- Frequency as glowing number
- Animated sparkle effects
Style: celebratory, motivational
Color palette: gold, silver, bronze, orange
Lighting: spotlight effect on top items
```

### 建议尺寸
- 竖版：1000x1200

### 备选方案（Python生成）
使用matplotlib创建横向柱状图，按频度排序

---

## 配图6：虾皮面试特点图

### 图片描述（中文）
总结虾皮面试的4个特点：
1. 重视基础，不玩花活
2. 链表+树占大半江山
3. 手撕代码跑不掉
4. 剑指Offer是真爱

### Prompt Version 1（通用版）
```
4-panel infographic showing interview characteristics.
Each panel:
- Icon representing the point
- Short title
- Brief description
Style: grid layout (2x2)
Color scheme: orange and blue
Icons: simple line style
```

### Prompt Version 2（细节增强版）
```
Professional summary infographic, 1200x800px.
Title: "虾皮面试特点分析"
Layout: 2x2 grid of feature cards
Each card:
- Large icon (top)
- Feature title (bold)
- Supporting data or description
- Visual indicator (chart or percentage)
Card design:
- White background
- Subtle shadow
- Orange accent border on hover
- Icon in circle with gradient background
Typography: clear hierarchy
Overall style: modern, clean, professional
```

### Prompt Version 3（风格化版）
```
Creative illustration combining all 4 points.
Visual style: connected ecosystem diagram
Central element: Shopee logo or mobile device
4 branches extending outward, each representing a characteristic
Each branch:
- Illustrated icon (hand-drawn style)
- Text label
- Supporting visual (mini chart, code snippet, book icon)
Style: friendly, approachable, slightly playful
Color palette: warm oranges, blues, with pops of color
Connections shown with flowing lines or arrows
```

### 建议尺寸
- 横版：1200x800

### 备选方案（Python生成）
使用matplotlib创建4个子图，每个展示一个特点的关键数据

---

## Python生成封面图示例

如果AI生成效果不理想，可以使用以下Python代码生成简洁的封面图：

```python
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import matplotlib.patches as patches

# 设置中文字体
chinese_font = fm.FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')

# 创建画布
fig = plt.figure(figsize=(16, 9), dpi=75)
ax = fig.add_subplot(111)
ax.set_xlim(0, 16)
ax.set_ylim(0, 9)
ax.axis('off')

# 背景渐变（使用矩形模拟）
for i in range(100):
    alpha = 0.3 * (1 - i/100)
    rect = patches.Rectangle((0, i*0.09), 16, 0.09,
                             facecolor='#EE4D2D', alpha=alpha)
    ax.add_patch(rect)

# 主标题
ax.text(8, 6, '虾皮客户端开发',
        fontproperties=chinese_font, fontsize=48,
        ha='center', va='center', fontweight='bold', color='#333')

ax.text(8, 5, 'LeetCode高频题全解析',
        fontproperties=chinese_font, fontsize=48,
        ha='center', va='center', fontweight='bold', color='#333')

# 副标题
ax.text(8, 3.5, '29题精准备考指南',
        fontproperties=chinese_font, fontsize=32,
        ha='center', va='center', color='#666')

# 装饰元素
ax.text(2, 7.5, '{ }', fontsize=60, ha='center', va='center',
        color='#EE4D2D', alpha=0.3)
ax.text(14, 7.5, '< />', fontsize=60, ha='center', va='center',
        color='#EE4D2D', alpha=0.3)

# 保存
plt.savefig('封面图.png', dpi=100, bbox_inches='tight', facecolor='white')
print("封面图生成完成！")
```

---

## 使用说明

### 推荐工具
- **AI生成**：Midjourney v6、DALL-E 3、Stable Diffusion XL
- **Python生成**：matplotlib（适合数据图表）
- **设计工具**：Figma、Canva（手动设计）

### 生成顺序建议
1. 先生成封面图（最重要）
2. 再生成数据图表（Python更合适）
3. 最后生成装饰性配图

### 注意事项
- ✅ 所有图片保持统一的色系（橙色#EE4D2D为主）
- ✅ 字体清晰可读，避免过小
- ✅ 图片大小控制在100KB以内（微信公众号限制）
- ✅ 确保在手机端显示效果良好

---

**配图Prompts准备完成！你可以使用这些Prompt在AI工具中生成图片，或者使用Python代码生成数据图表。**
