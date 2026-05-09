# 米哈游C++追问链条 - 配图 Prompt 方案

---

## 配图1：封面图（必须）

**位置**：文章头图
**用途**：吸引点击，传达"C++硬核考察"的主题

### 图片描述（中文）
深色代码背景，左侧是C++代码片段（智能指针相关），右侧浮现"追问链条"四个大字，下方副标题"米哈游2026春招备考"。整体风格偏暗系、技术感强，但有米哈游游戏感的渐变色彩（深蓝→紫）。

### Prompt Version 1（通用版）
```
A dark-themed tech cover image for a Chinese WeChat article about miHoYo 2026 campus recruitment C++ interview preparation. Left side shows C++ code snippet with smart pointers highlighted in syntax colors. Right side shows bold Chinese text "追问链条" (Chain of Follow-up Questions) in white, with subtitle "米哈游2026春招备考" below. Background is deep navy-to-purple gradient, professional and modern. 16:9 ratio, 1200x675px.
// 中文注释：深色背景，左代码右文字，蓝紫渐变，专业技术感
```

### Prompt Version 2（细节增强版）
```
Dark tech-themed cover image for WeChat blog post. Background: deep navy blue (#0d1117) to purple (#4a0072) gradient. Left half: C++ code editor window showing shared_ptr, unique_ptr, lambda syntax with green/yellow/blue syntax highlighting. Right half: Large bold white Chinese characters "追问链条" (size ~80px), below it smaller text "米哈游2026春招·C++深度备考". Bottom right corner: small miHoYo-style decorative element in gold. Clean, modern, serious but engaging. 1200x675px.
// 中文注释：代码编辑器样式，金色装饰元素，专业感
```

### Prompt Version 3（风格化版）
```
Cyberpunk-inspired tech cover image. Deep dark background with subtle grid lines. C++ code fragments floating in 3D space on the left, slightly blurred for depth. Center-right: glowing white text "追问链条" with subtle blue neon glow effect, "米哈游2026春招" in smaller gold text below. Background has faint game controller silhouette suggesting gaming industry. High contrast, visually striking. 1200x675px horizontal.
// 中文注释：赛博朋克风，霓虹发光效果，游戏手柄剪影
```

### 替代方案
如果AI生成效果不好，可参考：Unsplash搜索"C++ code dark background"，叠加文字使用Canva处理

### 使用说明
- 推荐尺寸：1200×675（16:9）
- 微信公众号封面图建议尺寸：900×383

---

## 配图2：追问链条示意图（核心图）

**位置**：文章"追问链条：6个高频考点"章节前
**用途**：可视化"4层追问"的递进结构，让读者一眼看懂考察逻辑

### 图片描述（中文）
竖向阶梯式图表，共4层：第一层浅色（普通水平），第二层、第三层依次加深，第四层最深（深蓝/紫色）。每层旁边有简短文字说明难度。左侧标注"米哈游面试官追问到这里"的箭头指向第四层。整体简洁，信息图风格。

### Prompt Version 1（通用版）
```
A clean infographic showing 4 levels of interview question depth, staircase style going upward left to right. Level 1 (lightest blue): "背诵定义" (Recite definition). Level 2 (medium blue): "理解原理" (Understand principle). Level 3 (dark blue): "追问细节" (Deep dive details). Level 4 (deepest navy/purple): "实战场景" (Real-world scenario). Arrow on right pointing to level 4 labeled "米哈游追问到这里". Clean, modern infographic style, white background. 1200x675px.
// 中文注释：四层阶梯，从浅到深，箭头标注
```

### Prompt Version 2（细节增强版）
```
Professional infographic: horizontal 4-step staircase diagram. Each step slightly higher than previous, colored in gradient from light sky blue (#87CEEB) to deep navy (#0a192f). Step labels in Chinese: Step 1 "第一层：背出定义", Step 2 "第二层：理解底层原理", Step 3 "第三层：追问边界情况", Step 4 "第四层：游戏场景实战". A bold red arrow points to Step 4 with text "米哈游面试官的终点". Small person icon at Step 1 starting point. Minimalist design, white background. 1200x675px.
// 中文注释：红色箭头标注终点，人物图标起点
```

### Prompt Version 3（风格化版）
```
Dark-themed 4-level progression chart for technical interview preparation. Vertical pyramid design with 4 tiers, bottom tier widest. Colors: light gray (tier 1) → light blue (tier 2) → blue (tier 3) → dark purple glowing (tier 4). Chinese labels on each tier. Glowing crown icon at the top tier. Subtle hexagon grid background texture. Modern dark UI aesthetic. 1080x1080px square format.
// 中文注释：金字塔结构，顶层发光，暗色UI风格
```

### 替代方案
使用Python matplotlib生成阶梯图，颜色从浅蓝到深蓝，添加中文标签

---

## 配图3：6大高频考点汇总图

**位置**：追问链条章节内，或全章节结束后
**用途**：让读者快速看到6个考点全貌，便于收藏

### 图片描述（中文）
六宫格卡片布局，每格一个考点，图标+标题形式。考点：智能指针、lambda捕获、虚函数多态、移动语义、STL容器、多线程。整体深色背景，每张卡片有对应图标。

### Prompt Version 1（通用版）
```
A 2x3 grid infographic card layout on dark background. Each card shows a C++ concept: 1) "智能指针" with pointer icon, 2) "lambda捕获" with function brackets icon, 3) "虚函数多态" with inheritance diagram icon, 4) "移动语义" with arrow icon, 5) "STL容器" with container/box icon, 6) "多线程" with parallel lines icon. Each card has dark navy background with blue/white text. Clean tech style. 1200x800px.
// 中文注释：六宫格卡片，深色背景，图标+中文标题
```

### Prompt Version 2（细节增强版）
```
Professional dark-themed 2x3 grid card layout (1200x800px). Background: #0d1117. Each card: rounded corners, #1e2a3a background, white title text in bold. Cards: (1) smart pointer icon + "智能指针" + "引用计数·循环引用·所有权"; (2) lambda icon + "lambda捕获" + "值捕获·引用捕获·生命周期"; (3) virtual table icon + "虚函数多态" + "vtable·多继承·性能优化"; (4) move arrow icon + "移动语义" + "右值引用·std::move·资源管理"; (5) container icon + "STL容器" + "map/unordered_map·vector扩容"; (6) thread icon + "多线程" + "mutex·死锁·条件变量". Blue accent color #1a73e8.
// 中文注释：每张卡带三个子要点，蓝色强调色
```

### Prompt Version 3（风格化版）
```
Hexagonal grid layout (honeycomb pattern) showing 6 C++ interview topics. Each hexagon has a unique tech icon and Chinese label. Colors alternate between #1a237e (deep blue) and #4a148c (deep purple). White text labels. Center hexagon slightly larger as focus point. Glowing border effect on each hexagon. Dark background with subtle circuit board pattern. Modern cyberpunk-lite aesthetic. 1080x1080px.
// 中文注释：蜂巢六边形布局，赛博朋克风格
```

### 替代方案
使用Python生成六宫格图，配合matplotlib的patch功能绘制卡片

---

## 配图4：备考优先级清单图

**位置**："备考优先级"章节
**用途**：让读者一眼看到优先级顺序，便于截图保存

### 图片描述（中文）
纵向优先级排列图，用"火焰/重要性"视觉强调第一优先级（C++深度），依次往下排列。右侧标注预计投入比例。整体简洁，适合截图分享。

### Prompt Version 1（通用版）
```
A vertical priority list infographic for C++ interview preparation. Items listed top to bottom with priority indicators: 1st "C++深度" (fire icon, highest priority), 2nd "算法刷题" (code icon), 3rd "OS+网络" (server icon), 4th "图形学" (triangle/render icon, "加分项" badge), 5th "游戏了解" (gamepad icon, "别忽略" badge). Clean list style, left-aligned, icons in circle badges colored from red (most important) to gray (supplemental). White background. 900x600px.
// 中文注释：纵向优先级列表，火焰图标强调，颜色从红到灰
```

### Prompt Version 2（细节增强版）
```
Ranked priority infographic 900x600px on white background. Top title: "米哈游2026春招·备考优先级" in dark blue bold text. Five ranked rows with left color bar indicating priority (red→orange→yellow→green→gray): Row 1 (red bar, flame icon): "第一优先：C++深度" subtitle "每个知识点问到第四层"; Row 2 (orange, code icon): "第二优先：算法" subtitle "LeetCode中等·前两道必须AC"; Row 3 (yellow, server icon): "第三优先：OS+网络" subtitle "与C++联动着聊"; Row 4 (green, triangle icon): "加分项：图形学" subtitle "OpenGL项目经验"; Row 5 (gray, gamepad): "别忽略：了解米哈游游戏". Clean sans-serif typography.
// 中文注释：彩色左侧色条，每行有副标题说明
```

### Prompt Version 3（风格化版）
```
Dark themed priority pyramid infographic. Mountain/pyramid shape with 5 levels, widest at bottom, narrowest at top. Top (smallest, brightest): "C++深度" in gold. Level 2: "算法刷题" in silver. Level 3: "OS+网络" in bronze. Level 4: "图形学" in blue. Base (widest): "游戏了解" in gray. Gradient dark purple background. Achievement/trophy aesthetic suggesting climbing to mastery. 1080x1080px square.
// 中文注释：金字塔形，从顶到底，游戏成就风格
```

### 替代方案
用Python matplotlib绘制水平条形图，颜色从深红（高优先级）到浅灰（低优先级）

---

## 配图5：笔试注意事项图

**位置**："笔试：两个很多人没想到的坑"章节
**用途**：让两个坑可视化，易于记忆和分享

### 图片描述（中文）
两张并列警告卡片。左卡：语言限制（C++/C#/C only），有红色禁止符号圈住Python/Java。右卡：游戏知识题，有游戏手柄图标，表示"文化考察"。整体用警示风格，红色/橙色为主色调。

### Prompt Version 1（通用版）
```
Two-panel warning infographic. Left panel (red border): title "坑1：语言限制" with red X marks over Python and Java logos, green checkmarks next to C++, C#, C logos. Right panel (orange border): title "坑2：游戏知识题" with gamepad icon and text "考文化兴趣，非技术题". Both panels on light background with alert triangle icons at top. Bold, clear, easy to read. 1200x600px.
// 中文注释：双栏警示，左禁止Python/Java，右游戏知识图标
```

### Prompt Version 2（细节增强版）
```
Two-column warning card infographic (1200x600px). Background: light warm white. Left card (rounded, red left border, #f44336 accent): Header "⚠️ 坑1：语言限制" in bold red. Body: "笔试只支持" in dark text, then red X + "Python" and red X + "Java", then green ✓ + "C++" and green ✓ + "C#" and green ✓ + "C". Footer: "从现在开始，刷题用C++" in italic. Right card (rounded, orange left border, #FF9800 accent): Header "⚠️ 坑2：游戏知识题" in bold orange. Body: gamepad emoji + "笔试会考当季动漫、游戏知识". Footer: "原神/崩铁/绝区零 至少了解一个". Clean professional design.
// 中文注释：精确指定颜色值，对号叉号对比
```

### Prompt Version 3（风格化版）
```
Dark themed double-warning card (1200x600px). Dark gray background (#1e1e1e). Two floating cards with subtle shadow. Left card: dark red (#c62828) gradient background, white text "只能用 C++ / C# / C", crossed-out icons for Python and Java (gray, translucent). Right card: dark orange (#e65100) gradient background, white text "答不出游戏题也扣分", subtle anime-style outline art as background watermark. Bold modern sans-serif typography.
// 中文注释：暗色双卡片，背景水印装饰
```

### 替代方案
截图使用Canva模板，手动添加图标和文字，保持警示风格

---

## 配图6：自测互动图（可选）

**位置**：文章结尾自测部分
**用途**：鼓励读者互动，增加评论区讨论

### 图片描述（中文）
问卷/测评风格，4个等级：第四层（顶尖）、第三层（优秀）、第二层（还需加强）、第一层（需要加把劲）。读者可以对号入座，评论区回复自己的档位。

### Prompt Version 1（通用版）
```
A self-assessment quiz infographic with 4 tiers. Title: "你的C++追问链条能到第几层？" (Which level can you reach?). Four badge-style levels: Level 4 (gold badge) "第四层 · 游刃有余 稳拿Offer"; Level 3 (silver) "第三层 · 良好 继续加油"; Level 2 (bronze) "第二层 · 还差一口气 重点补强"; Level 1 (gray) "第一层 · 加把劲 系统复习". Bottom CTA: "评论区说说你到哪一层了". Clean, engaging, social-media friendly. 1080x1080px square.
// 中文注释：四档测评，金银铜灰，引导评论互动
```

### Prompt Version 2（细节增强版）
```
Square infographic (1080x1080px) for social media. Dark navy background (#0a192f). Title at top: "你的C++追问链条，能到第几层？" in bold white. Four circular badge designs stacked vertically: ① Gold glowing circle "第四层" label "游刃有余，Offer已是囊中之物" ② Silver circle "第三层" label "不错，再巩固两周" ③ Bronze circle "第二层" label "还差点，重点加强智能指针+多线程" ④ Gray circle "第一层" label "需要系统复习，建议从头来过". Bottom: "💬 评论区告诉我你到哪层了" in accent blue. Clean, bold typography.
// 中文注释：竖向四圆，每档有具体建议，底部CTA
```

### 替代方案
用Python Pillow生成简单分级卡片图，配合中文字体

---

## 配图文件夹

路径：`images/米哈游C++追问链条/`

建议生成顺序：
1. 配图1（封面图）- 最重要，影响打开率
2. 配图2（追问链条示意图）- 核心可视化
3. 配图3（6大考点汇总）- 高截图/收藏价值
4. 配图4（备考优先级）- 高截图/收藏价值
5. 配图5（笔试注意）- 补充
6. 配图6（自测互动）- 可选
