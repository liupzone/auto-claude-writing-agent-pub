# 腾讯后端开发面经 - 配图 Prompt 方案

---

## 配图1：封面图（必须）

**位置**：文章头图
**用途**：吸引点击，直接传达“一面 3 道算法压 30 分钟，二面全是场景题”的核心冲击感

### 图片描述（中文）
整体采用腾讯系科技蓝配色。左侧是代码编辑器和算法元素，包含房屋、二叉树右视图、三个有序数组的抽象图标；右侧是大标题“腾讯后端面经”，副标题“一面3道算法 30分钟 / 二面全是场景题”。画面干净、专业、有压迫感，但不要花哨，不出现真实腾讯 logo。

### Prompt Version 1（通用版）
```text
A clean tech cover image for a Chinese WeChat article about Tencent backend interview experience. Left side shows a dark code editor with three algorithm hints: house robber icon, binary tree right view icon, and three sorted arrays intersection icon. Right side shows large Chinese title "腾讯后端面经" and subtitle "一面3道算法 30分钟 / 二面全是场景题". Color palette is Tencent-like blue and cyan, professional, sharp, modern, no company logo. 16:9 ratio, 1200x675px.
// 中文注释：腾讯蓝科技感，左侧算法元素，右侧大标题
```

### Prompt Version 2（细节增强版）
```text
Professional tech-themed WeChat cover image, 1200x675px. Background uses gradient from deep navy (#0b1f3a) to bright cyan blue (#0f7cff). Left half: code editor window with syntax-highlighted C++ code and three floating visual cards: card 1 house icon labeled "198", card 2 binary tree icon labeled "199", card 3 three-array intersection icon. A subtle 30-minute countdown clock appears behind them. Right half: bold white Chinese text "腾讯后端面经", below smaller subtitle "一面3道算法 30分钟" and second line "二面全是场景题". Minimal, strong hierarchy, readable on mobile.
// 中文注释：加入30分钟倒计时和3道题卡片，适合公众号封面
```

### Prompt Version 3（风格化版）
```text
High-contrast cinematic tech cover with strong interview pressure mood. Dark blue digital background with subtle grid and glowing code fragments. Three floating algorithm cards on the left connected by a timer ring showing 30 minutes. On the right, large glowing Chinese title "腾讯后端面经" in white-blue light, subtitle below in smaller cyan text. Mood is intense, disciplined, smart, not flashy. Tencent-style corporate technology aesthetic, 16:9 horizontal.
// 中文注释：更强调压强感和“限时面试”氛围
```

### 建议尺寸
- 横版：1200x675（16:9）
- 公众号封面裁切参考：900x383

### 替代方案
如果 AI 生成效果一般，可用深蓝代码背景图叠加标题，再手动加入 3 个算法小图标和一个“30min”计时元素。

---

## 配图2：一面 3 道算法题压强图（核心图）

**位置**：`## 一面：3 道算法题，30 分钟` 章节前后
**用途**：把“一面不是热身，而是真做题”这个点快速可视化，适合截图收藏

### 图片描述（中文）
一张横向信息图，中间是 30 分钟倒计时，左右排布 3 张题目卡片：打家劫舍、二叉树右视图、三个有序数组交集。每张卡片用图标化方式表达，不放大段文字。整体像面试任务看板，突出“短时间、高压、连续切换”。

### Prompt Version 1（通用版）
```text
A clean horizontal infographic showing a 30-minute backend interview algorithm challenge. Center: a large countdown clock labeled "30 min". Around it: three cards for interview problems - House Robber, Binary Tree Right Side View, and Intersection of Three Sorted Arrays. Each card uses a simple icon and a short Chinese label. Style is modern, blue-and-white, professional, easy to read on mobile. 1200x675px.
// 中文注释：一张图讲清楚“三题限时30分钟”
```

### Prompt Version 2（细节增强版）
```text
Professional interview infographic, 1200x675px, white background with blue accents. Center top: bold title "一面：3道算法题，30分钟". Middle: large circular timer in Tencent blue. Bottom row: three equal cards. Card 1: house icons and label "LeetCode 198 打家劫舍". Card 2: layered binary tree with highlighted rightmost nodes and label "LeetCode 199 右视图". Card 3: three horizontal sorted arrays with common elements highlighted and label "三个有序数组交集". Add small pressure tags like "限时" "真做题" "连续切换". Clean infographic style.
// 中文注释：标题+倒计时+三道题卡片，信息清晰
```

### Prompt Version 3（风格化版）
```text
Dark interview dashboard UI showing a 30-minute coding challenge. Central neon timer ring, three floating task panels arranged in a triangular layout, each representing one algorithm problem. Blue and cyan interface, subtle glassmorphism, sharp technical atmosphere, high readability. Chinese text labels on each card. Tencent corporate-tech visual language, widescreen format.
// 中文注释：做成面试看板界面，科技感更强
```

### 建议尺寸
- 横版：1200x675（16:9）
- 方形：1080x1080（如果想做收藏卡）

### 替代方案
可用 Python / PPT / Canva 直接画 3 卡片 + 中间倒计时的结构图，信息表达会更稳定。

---

## 配图3：一面不只考算法，还会追项目底层

**位置**：`## 一面不只考算法，还会追项目底层` 章节
**用途**：把“简历写过 = 可能被一路往下追问”这个逻辑画出来

### 图片描述（中文）
左边是一份简历或项目卡片，右边分叉出 3 条追问路径：webpack 按需导入、编译器词法/语法/语义分析、LLVM IR 结构。整体像“从简历一点，牵出三条深挖线索”的思维导图，突出腾讯一面追问范围宽、追问深。

### Prompt Version 1（通用版）
```text
A clean mind-map style infographic for a backend interview article. Left side shows a resume/project card. Three arrows branch to the right into deeper technical follow-up topics: webpack lazy loading principle, compiler lexical/syntax/semantic analysis, and LLVM IR structure. Chinese labels, blue and gray professional style, white background, simple and clear. 1200x675px.
// 中文注释：简历 -> 3条底层追问路径
```

### Prompt Version 2（细节增强版）
```text
Professional infographic with a resume card on the left labeled "简历上的项目经历". Three thick arrows extend to three topic boxes on the right: Box 1 "webpack 按需导入原理" with package/module icon, Box 2 "词法 / 语法 / 语义分析" with compiler pipeline icon, Box 3 "LLVM IR 是树还是扁平结构" with intermediate representation diagram icon. Small caption under the diagram: "写过 ≠ 讲清楚，腾讯会继续往下挖". Minimalist Tencent-blue theme, highly readable, 1200x675px.
// 中文注释：适合做“简历深挖”概念图
```

### Prompt Version 3（风格化版）
```text
A futuristic knowledge graph visualization on dark navy background. A glowing resume node on the left connects to three bright technical nodes on the right: webpack, compiler analysis, LLVM IR. Thin luminous lines, subtle data flow animation style, clean but intense. Chinese topic labels, high-tech corporate feel, horizontal 16:9 format.
// 中文注释：知识图谱风格，强调追问扩散感
```

### 建议尺寸
- 横版：1200x675（16:9）

### 替代方案
如果 AI 出图不稳定，直接用流程图工具画“简历 -> 技术点 -> 深挖问题”也很合适。

---

## 配图4：二面场景题总览图

**位置**：`## 二面：场景题开始接管整场面试` 章节
**用途**：把二面的问题类型一次性铺开，让读者立刻感受到“像上班，不像背书”

### 图片描述（中文）
一张后端系统总览图，中间是商品表和订单表，周围围绕 5 个问题标签：索引、原子性、Redis 一致性、大表查询、联合查询设计。整体像业务系统架构图，不需要过多细节，但要有“真实业务场景”的感觉。

### Prompt Version 1（通用版）
```text
A backend system overview infographic for interview scenario questions. Center shows two database tables: product table and order table. Around them are five labeled topic bubbles: query design, index strategy, transaction atomicity, Redis consistency, and large table query optimization. Clean system design style, blue and white color palette, Chinese labels, modern and practical. 1200x675px.
// 中文注释：商品表+订单表居中，周围发散5类场景题
```

### Prompt Version 2（细节增强版）
```text
Professional backend interview scenario infographic, 1200x675px. Center: two connected table cards labeled "商品表" and "订单表" with simple columns shown. Top left bubble: "联合查询要考虑什么". Top right bubble: "商品类型字段适合做索引吗". Bottom left bubble: "数据库如何保证原子性". Bottom center bubble: "Redis 一致性怎么做" with cache icon. Bottom right bubble: "大表查询怎么优化". Add a small footer label: "二面更像真实业务讨论". Tencent-style blue tech theme, clean and diagrammatic.
// 中文注释：把二面5道场景题一图打包
```

### Prompt Version 3（风格化版）
```text
Dark blueprint-style backend architecture visual. Two central data tables connected with lines to five glowing technical modules labeled in Chinese: join query, index, atomic transaction, Redis consistency, and large-scale query optimization. Subtle circuit-board background, cyan highlights, precise and professional, horizontal widescreen.
// 中文注释：蓝图风格，系统设计感更强
```

### 建议尺寸
- 横版：1200x675（16:9）
- 方形：1080x1080（适合做卡片版总览）

### 替代方案
如果需要更稳定的中文排版，可用流程图软件手动画 2 张表 + 5 个问题标签。

---

## 配图5：Redis 一致性流程图

**位置**：`### 4）如果把订单表放 Redis 里，如何保证一致性？`
**用途**：把“先更新数据库，再删缓存，必要时延迟双删/异步补偿”的回答结构画清楚

### 图片描述（中文）
流程图风格。左侧是客户端请求，中间是 MySQL（最终数据源），右侧是 Redis（缓存），箭头展示推荐链路：更新数据库 -> 删除缓存 -> 读取时回源重建缓存。旁边再补一个延迟双删/消息补偿的小分支。整体清爽，强调数据流转关系。

### Prompt Version 1（通用版）
```text
A simple flowchart explaining Redis and MySQL consistency in a backend interview. Flow: client request -> update MySQL -> delete Redis cache -> next read rebuilds cache. Add a side branch for delayed double delete or async compensation. Use Chinese labels, clean white background, blue arrows, clear data flow, 1200x675px.
// 中文注释：核心是“先改库，再删缓存”，并补充兜底方案
```

### Prompt Version 2（细节增强版）
```text
Professional consistency flow diagram, 1200x675px. Left: user request icon. Middle-left: MySQL box labeled "最终数据源". Middle-right: Redis box labeled "缓存". Main arrow sequence in bold blue: "写请求" -> "更新数据库" -> "删除缓存". Secondary path in dashed orange line: "失败/并发风险" -> "延迟双删" or "消息补偿". Read path shown below: "读请求" -> "缓存未命中" -> "回源数据库" -> "重建缓存". Chinese labels, highly readable, backend system style.
// 中文注释：主流程和补偿流程都画出来，便于读者记忆
```

### Prompt Version 3（风格化版）
```text
A sleek dark-mode backend data-flow diagram showing source-of-truth architecture. MySQL node glows stronger than Redis node to emphasize authority. Bright cyan arrows for main flow, dashed amber arrows for delayed delete and async compensation. Chinese annotations, subtle grid background, clean enterprise architecture aesthetic.
// 中文注释：突出 MySQL 是最终数据源，Redis 是缓存
```

### 建议尺寸
- 横版：1200x675（16:9）

### 替代方案
这个图最适合手工画，流程很明确，用 draw.io / Excalidraw / PPT 都能快速做出更稳定的效果。

---

## 配图6：大表查询优化清单图

**位置**：`### 5）数据表非常大，查询时要做哪些考虑？`
**用途**：把大表优化思路做成一张高收藏图，方便读者直接保存

### 图片描述（中文）
清单式信息图，分成 6 个卡片：索引是否合理、收缩查询字段、避免深分页、历史数据归档、冷热数据拆分、是否需要分库分表。整体白底蓝边卡片风格，简洁但要有层次。

### Prompt Version 1（通用版）
```text
A checklist-style infographic for large database table query optimization. Six cards with Chinese labels: index design, reduce selected columns, avoid deep pagination, archive old data, split hot and cold data, consider sharding. Clean white background, blue bordered cards, backend engineering style, easy to screenshot and save. 1200x800px.
// 中文注释：6张卡片式清单图，适合收藏
```

### Prompt Version 2（细节增强版）
```text
Professional 2x3 card infographic, 1200x800px. Title at top: "大表查询，至少考虑这 6 件事". Six rounded cards with small icons and subtitles: 1) "索引是否合理" - covering index / composite index, 2) "查询字段能不能收缩" - avoid select *, 3) "是否会出现深分页" - optimize pagination, 4) "历史数据要不要归档" - cold archive, 5) "冷热数据是否拆分" - separate hot and cold paths, 6) "单表是否要分库分表" - scale threshold. Blue-gray color palette, clean Chinese typography.
// 中文注释：标题+六卡片+副标题，公众号很实用
```

### Prompt Version 3（风格化版）
```text
A modern dashboard-style infographic with six optimization modules arranged in a hexagon or neat grid. White and pale blue background, each module has a minimal line icon and bold Chinese label. The overall mood is practical, systematic, and high-value, like a senior backend engineer's checklist. Square or horizontal layout.
// 中文注释：更像后端优化知识卡，而不是普通插图
```

### 建议尺寸
- 横版：1200x800
- 方形：1080x1080

### 替代方案
建议优先手工做卡片图，因为中文文字较多，AI 出图容易出现错字。

---

## 配图7：看完这套题，至少记住 4 件事

**位置**：`## 看完这套题，至少要记住 4 件事`
**用途**：把文章结尾的 4 个核心判断浓缩成一张总结图，提升传播和收藏价值

### 图片描述（中文）
四象限或四卡片总结图，4 个结论分别是：一面先看稳定输出、简历技术点会被追问、二面不认只会背定义的人、真正容易卡住的是题型切换。风格简洁、结论导向、适合结尾强化记忆。

### Prompt Version 1（通用版）
```text
A four-card summary infographic for a Chinese WeChat article. Four key takeaways: 1) first round tests stable algorithm output, 2) everything on your resume may be deeply questioned, 3) second round values real business reasoning over memorized definitions, 4) the hardest part is switching between question types. Chinese labels, blue-white minimalist style, clean and highly readable. 1200x800px.
// 中文注释：结尾总结图，4个关键结论
```

### Prompt Version 2（细节增强版）
```text
Professional summary infographic, 1200x800px. Title: "看完这套题，至少记住 4 件事". Four large rounded cards in a 2x2 grid. Card 1: "一面先看稳定输出" with timer/algorithm icon. Card 2: "简历上的技术点，很可能都会被追问" with resume/magnifier icon. Card 3: "二面不认只会背定义的人" with database/cache icon. Card 4: "真正容易卡住的，是题型切换" with switch arrows icon. White background, Tencent blue accents, concise Chinese text, mobile-friendly typography.
// 中文注释：2x2 四宫格总结，适合结尾做收束
```

### Prompt Version 3（风格化版）
```text
A clean editorial-style infographic with four vertical panels, each panel using a different shade of blue from light cyan to deep navy. Bold Chinese takeaway on each panel, small icon at top, subtle gradient background, polished WeChat article style, serious and sharp, designed for reposting and saving.
// 中文注释：编辑设计风格，更像成熟公众号配图
```

### 建议尺寸
- 横版：1200x800
- 方形：1080x1080

### 替代方案
可直接用 Canva / Figma 做 2x2 总结卡片，文字可控，成图更稳。

---

## 配图文件夹

路径：`images/腾讯后端开发面经/`

建议生成顺序：
1. 配图1（封面图）- 最重要，决定打开率
2. 配图2（一面 3 题 30 分钟）- 最核心的压强图
3. 配图4（二面场景题总览）- 最能体现文章价值
4. 配图5（Redis 一致性流程图）- 最适合做知识图
5. 配图6（大表查询优化清单）- 最适合收藏
6. 配图7（4 个关键结论）- 最适合结尾传播
7. 配图3（项目底层追问图）- 作为补充强化“追问深度”
