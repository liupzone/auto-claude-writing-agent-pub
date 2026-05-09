# 虾皮 Shopee 2025校招面试题整理：Go、Redis、OS/并发 这些题，为什么总被连着问？

> 数据来源：`Campus_recruitment_interview_questions/shopee面试题视频讲解/readme.md`, `Campus_recruitment_interview_questions/虾皮面试题视频讲解/readme.md`  
> 题目数量：6 道  
> 整理时间：2026-04-25

![虾皮 Shopee封面图](../../images/2025校招面试题拆解系列/19-虾皮 Shopee/01-封面图.png)

把 虾皮 Shopee 这份题单摊开看，最明显的特征不是“题多”，而是题目特别集中。目前整理出的 6 道题里，Go 与并发模型、Redis 与缓存、操作系统与并发 这几类出现最频繁。从题目组合看，这家公司更看重基础扎实度加场景化表达，而不是单点记忆。

资料主体来自视频讲解题单，所以这篇文章会重点帮你做“二次整理”：先把题型分桶，再告诉你应该先刷什么、后补什么。

## 题单结构一眼看懂

| 主题 | 题目数 |
| --- | ---: |
| Go 与并发模型 | 2 |
| Redis 与缓存 | 1 |
| 操作系统与并发 | 1 |
| 综合基础与场景题 | 2 |

如果你时间有限，优先把前 3 个主题打透。因为这往往不是“恰好题多”，而是公司在用同一类问题反复确认你的知识是不是成体系。

## 先刷这 12 题

1. [golang零拷贝场景](https://www.bilibili.com/video/BV1ncEezxEge/?spm_id_from=333.1387.upload.video_card.click&vd_source=1680a6fedc2270f3c093e88857407609)｜Go 与并发模型

这题落在“Go 与并发模型”主题里，适合用来搭建这一块的答题骨架。

2. [爬虫反复爬取冷门数据造成热数据在缓存中剔除，从而导致雪崩，如何解决？](https://www.bilibili.com/video/BV1A9EYzcEHE/?spm_id_from=333.1387.upload.video_card.click&vd_source=1680a6fedc2270f3c093e88857407609)｜Redis 与缓存

这题落在“Redis 与缓存”主题里，适合用来搭建这一块的答题骨架。

3. [什么情况下会产生死锁？](https://www.bilibili.com/video/BV1ps55zYES7/?spm_id_from=333.1387.upload.video_card.click&vd_source=1680a6fedc2270f3c093e88857407609)｜操作系统与并发

这题落在“操作系统与并发”主题里，适合用来搭建这一块的答题骨架。

4. [const和constrxpr](https://www.bilibili.com/video/BV1abMHzHEbf/?spm_id_from=333.1387.upload.video_card.click&vd_source=b638fdfb9e01b75cd34cc317156b7a8e)｜综合基础与场景题

这题落在“综合基础与场景题”主题里，适合用来搭建这一块的答题骨架。

5. [select两个channel性能稳定，三个channel时性能会发生抖动，为什么？](https://www.bilibili.com/video/BV1EECwYDE5L/?spm_id_from=333.1387.upload.video_card.click&vd_source=1680a6fedc2270f3c093e88857407609)｜Go 与并发模型

这题落在“Go 与并发模型”主题里，适合用来搭建这一块的答题骨架。

6. [map和unordered_map的区别？红黑树与AVL树的区别？](https://www.bilibili.com/video/BV1QrUDYoEVx/?spm_id_from=333.1387.upload.video_card.click&vd_source=b638fdfb9e01b75cd34cc317156b7a8e)｜综合基础与场景题

这题落在“综合基础与场景题”主题里，适合用来搭建这一块的答题骨架。

## 从题目结构看，虾皮 Shopee到底在筛什么

从题目组合看，这家公司更看重基础扎实度加场景化表达，而不是单点记忆。

更具体一点说，题单里的高频主题说明了三件事：

1. 它不太接受只会背关键词的回答，很多题天然会被继续追问到实现细节、边界条件和业务取舍。
2. 它希望你把基础知识讲成“链路”，而不是一个个孤立概念。比如数据库、缓存、网络、并发这些点，常常会被放到同一个场景里连续追问。
3. 它默认候选人至少做过一轮系统化准备，所以真正拉开差距的往往是表达顺序、取舍意识和复盘深度。

## 文字讲解里能直接借走的答题骨架

- 这家公司当前没有额外的文字讲解材料，建议把视频题单按主题自己做一轮复盘笔记。

这些内容最有价值的地方不是“标准答案”，而是它帮你看到了一个更稳的表达顺序。自己练习时，尽量把回答压缩成“定义一句 + 原理两句 + 场景一句 + 边界一句”。

## 更高效的准备顺序

1. 先按 `Go 与并发模型` 把高频题过一遍，目标不是背答案，而是能用自己的话完整说出原理和边界。
2. 第二轮补 `Redis 与缓存`，把典型追问写成自己的模板答案，尤其是“为什么”“什么时候失效”“怎么取舍”。
3. 第三轮把 `操作系统与并发` 和前两类串起来练，模拟面试时最常见的跨主题跳问。
4. 最后一定要做一次 30 分钟限时复盘：随机抽 6 题，强迫自己在没有稿子的情况下讲完。

## 原始题单附录

- [golang零拷贝场景](https://www.bilibili.com/video/BV1ncEezxEge/?spm_id_from=333.1387.upload.video_card.click&vd_source=1680a6fedc2270f3c093e88857407609)（视频讲解）
- [select两个channel性能稳定，三个channel时性能会发生抖动，为什么？](https://www.bilibili.com/video/BV1EECwYDE5L/?spm_id_from=333.1387.upload.video_card.click&vd_source=1680a6fedc2270f3c093e88857407609)（视频讲解）
- [爬虫反复爬取冷门数据造成热数据在缓存中剔除，从而导致雪崩，如何解决？](https://www.bilibili.com/video/BV1A9EYzcEHE/?spm_id_from=333.1387.upload.video_card.click&vd_source=1680a6fedc2270f3c093e88857407609)（视频讲解）
- [什么情况下会产生死锁？](https://www.bilibili.com/video/BV1ps55zYES7/?spm_id_from=333.1387.upload.video_card.click&vd_source=1680a6fedc2270f3c093e88857407609)（视频讲解）
- [const和constrxpr](https://www.bilibili.com/video/BV1abMHzHEbf/?spm_id_from=333.1387.upload.video_card.click&vd_source=b638fdfb9e01b75cd34cc317156b7a8e)（视频讲解）
- [map和unordered_map的区别？红黑树与AVL树的区别？](https://www.bilibili.com/video/BV1QrUDYoEVx/?spm_id_from=333.1387.upload.video_card.click&vd_source=b638fdfb9e01b75cd34cc317156b7a8e)（视频讲解）
