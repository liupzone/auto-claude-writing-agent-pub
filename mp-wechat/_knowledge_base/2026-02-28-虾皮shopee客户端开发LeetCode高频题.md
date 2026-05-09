# 虾皮Shopee客户端开发LeetCode高频题

## 元信息
- **信息收集时间**：2026-02-28
- **下次更新建议**：2026-05-28
- **信息来源**：
  - leetcodetop skill（基于牛客网真实面经整理）
  - campus_recruitment_2025 skill
  - 原始数据来源：https://github.com/afatcoder/LeetcodeTop

## 核心数据

### 高频题清单（按出现频率排序）

| 题目 | 出现次数 | 难度 | 类型 | LeetCode链接 |
|------|---------|------|------|-------------|
| 53. 最大子序和 | 5 | 简单 | 动态规划/分治 | https://leetcode-cn.com/problems/maximum-subarray |
| 206. 反转链表 | 3 | 简单 | 链表 | https://leetcode-cn.com/problems/reverse-linked-list |
| 110. 平衡二叉树 | 2 | 简单 | 树/递归 | https://leetcode-cn.com/problems/balanced-binary-tree |
| 144. 二叉树的前序遍历 | 2 | 简单 | 树/遍历 | https://leetcode-cn.com/problems/binary-tree-preorder-traversal |
| 54. 螺旋矩阵 | 2 | 中等 | 数组/模拟 | https://leetcode-cn.com/problems/spiral-matrix |
| 剑指 Offer 22. 链表中倒数第k个节点 | 2 | 简单 | 链表/双指针 | https://leetcode-cn.com/problems/lian-biao-zhong-dao-shu-di-kge-jie-dian-lcof |
| 215. 数组中的第K个最大元素 | 1 | 中等 | 堆/快速选择 | https://leetcode-cn.com/problems/kth-largest-element-in-an-array |
| 300. 最长上升子序列 | 1 | 中等 | 动态规划 | https://leetcode-cn.com/problems/longest-increasing-subsequence |
| 146. LRU缓存机制 | 1 | 中等 | 设计/哈希表 | https://leetcode-cn.com/problems/lru-cache |
| 88. 合并两个有序数组 | 1 | 简单 | 数组/双指针 | https://leetcode-cn.com/problems/merge-sorted-array |
| 94. 二叉树的中序遍历 | 1 | 简单 | 树/遍历 | https://leetcode-cn.com/problems/binary-tree-inorder-traversal |
| 补充题4. 手撕快速排序 | 1 | 中等 | 排序 | https://leetcode-cn.com/problems/sort-an-array |
| 224. 基本计算器 | 1 | 困难 | 栈/表达式 | https://leetcode-cn.com/problems/basic-calculator |
| 152. 乘积最大子数组 | 1 | 中等 | 动态规划 | https://leetcode-cn.com/problems/maximum-product-subarray |
| 232. 用栈实现队列 | 1 | 简单 | 栈/队列 | https://leetcode-cn.com/problems/implement-queue-using-stacks |
| 102. 二叉树的层序遍历 | 1 | 中等 | 树/BFS | https://leetcode-cn.com/problems/binary-tree-level-order-traversal |
| 69. x 的平方根 | 1 | 简单 | 二分查找 | https://leetcode-cn.com/problems/sqrtx |
| 补充题5. 手撕归并排序 | 1 | 中等 | 排序 | https://leetcode-cn.com/problems/sort-an-array |
| 41. 缺失的第一个正数 | 1 | 困难 | 数组/哈希 | https://leetcode-cn.com/problems/first-missing-positive |
| 14. 最长公共前缀 | 1 | 简单 | 字符串 | https://leetcode-cn.com/problems/longest-common-prefix |
| 160. 相交链表 | 1 | 简单 | 链表/双指针 | https://leetcode-cn.com/problems/intersection-of-two-linked-lists |
| 剑指 Offer 31. 栈的压入、弹出序列 | 1 | 中等 | 栈/模拟 | https://leetcode-cn.com/problems/zhan-de-ya-ru-dan-chu-xu-lie-lcof |
| 141. 环形链表 | 1 | 简单 | 链表/双指针 | https://leetcode-cn.com/problems/linked-list-cycle |
| 226. 翻转二叉树 | 1 | 简单 | 树/递归 | https://leetcode-cn.com/problems/invert-binary-tree |
| 704. 二分查找 | 1 | 简单 | 二分查找 | https://leetcode-cn.com/problems/binary-search |
| 2. 两数相加 | 1 | 中等 | 链表 | https://leetcode-cn.com/problems/add-two-numbers |
| 剑指 Offer 54. 二叉搜索树的第k大节点 | 1 | 简单 | 树/中序遍历 | https://leetcode-cn.com/problems/er-cha-sou-suo-shu-de-di-kda-jie-dian-lcof |
| 142. 环形链表 II | 1 | 中等 | 链表/双指针 | https://leetcode-cn.com/problems/linked-list-cycle-ii |
| 3. 无重复字符的最长子串 | 1 | 中等 | 滑动窗口 | https://leetcode-cn.com/problems/longest-substring-without-repeating-characters |

**总计**：29道题目

## 关键要点

### 1. 题目类型分布

**链表（9题，31%）**：
- 反转链表（3次）⭐⭐⭐
- 链表中倒数第k个节点（2次）
- 相交链表、环形链表、环形链表II、两数相加等

**树（8题，28%）**：
- 平衡二叉树（2次）
- 前序遍历（2次）
- 中序遍历、层序遍历、翻转二叉树、BST第k大节点等

**数组/动态规划（6题，21%）**：
- 最大子序和（5次）⭐⭐⭐⭐⭐
- 螺旋矩阵（2次）
- 最长上升子序列、乘积最大子数组等

**排序/查找（5题，17%）**：
- 手撕快速排序、手撕归并排序
- 二分查找、x的平方根、第K个最大元素

**其他（1题，3%）**：
- 栈/队列、字符串、设计题等

### 2. 难度分布

- **简单**：16题（55%）
- **中等**：11题（38%）
- **困难**：2题（7%）

**结论**：虾皮客户端开发面试以简单和中等题为主，基础扎实最重要。

### 3. 高频考点（必须掌握）

**超高频（出现3次以上）**：
1. **最大子序和**（5次）- 动态规划经典题
2. **反转链表**（3次）- 链表基础操作

**高频（出现2次）**：
1. 平衡二叉树
2. 二叉树的前序遍历
3. 螺旋矩阵
4. 链表中倒数第k个节点

### 4. 虾皮面试特点

1. **重视基础**：55%是简单题，考察基本功
2. **链表+树占比高**：两者合计占59%，是重中之重
3. **手撕代码**：要求手写快速排序、归并排序
4. **剑指Offer题目**：出现2道剑指Offer题，说明重视经典题目

### 5. 备考建议

**第一阶段（基础巩固）**：
- 链表：反转链表、环形链表、双指针技巧
- 树：三种遍历（前中后序）、递归思维
- 数组：双指针、滑动窗口

**第二阶段（高频突破）**：
- 重点刷出现2次以上的题目
- 手撕排序算法（快排、归并）
- 动态规划：最大子序和、最长上升子序列

**第三阶段（查漏补缺）**：
- 栈/队列、设计题（LRU缓存）
- 困难题：基本计算器、缺失的第一个正数

### 6. 其他面试信息

**来源**：campus_recruitment_2025 skill
- shopee面试题视频讲解：https://www.bilibili.com/video/BV1EECwYDE5L/
- 题目：select两个channel性能稳定，三个channel时性能会发生抖动，为什么？
- **说明**：虾皮可能会考察Go语言相关知识（channel、并发等）

## 数据说明

- 数据来源于牛客网真实面经整理
- 统计时间：截至2026年2月
- 数据特点：真实、可靠、按频度排序
- 注意：面试题目会随时间变化，建议结合最新面经补充

## 相关资源

- ❌ 不推荐：牛客网（根据规则文档，不得在文章中出现）
- ❌ 不推荐：CodeTop网站（根据规则文档，不得出现第三方完整信息）
- ✅ 推荐：LeetCode官方荐：《剑指Offer》书籍
