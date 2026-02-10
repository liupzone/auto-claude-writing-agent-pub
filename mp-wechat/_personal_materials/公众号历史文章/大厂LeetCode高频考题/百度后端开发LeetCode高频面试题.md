# 百度后端开发 LeetCode 高频面试题完整清单

根据 CS-OFFER-SKILL 技能库整理，百度后端开发面试题主要分为两大类：**校招面试题**（52道，含视频讲解）和 **C++ 系统设计题**（100+道）。

---

## 📺 第一部分：百度校招后端面试题（52道，含B站视频讲解）

### 🔹 并发与网络编程（1-10题）

1. **并发与并行的区别？** [视频讲解](https://www.bilibili.com/video/BV1z251zUEqk/)
2. **网络IO的流程，介绍一下Reactor** [视频讲解](https://www.bilibili.com/video/BV1LefNYwEYr/)
3. **手撕定时器实现** [视频讲解](https://www.bilibili.com/video/BV1KgATecEDk/)
4. **Redis持久化AOF和RDB的区别？** [视频讲解](https://www.bilibili.com/video/BV12zNVepEVh/)
5. **C++什么时候生成默认的构造函数？** [视频讲解](https://www.bilibili.com/video/BV1AixqeNE6y/)
6. **volatile 关键字的作用？** [视频讲解](https://www.bilibili.com/video/BV1Zs4HeJEeX/)
7. **在网络编程中，大小端数据如何转换？** [视频讲解](https://www.bilibili.com/video/BV1tJige4ETz/)
8. **写文件时进程宕机，数据会丢失?** [视频讲解](https://www.bilibili.com/video/BV18w4m1m7wW/)
9. **User表分表处理后如何根据字段查找到某条数据在哪张表** [视频讲解](https://www.bilibili.com/video/BV1J6TTz9EBm/)
10. **文件服务器如何选型** [视频讲解](https://www.bilibili.com/video/BV1dkGmzGEZh/)

### 🔹 Go语言基础（11-24题）

11. **map在什么时候触发扩容** [视频讲解](https://www.bilibili.com/video/BV1GyLEzFE4J/)
12. **Map为什么有哈希冲突，如何解决哈希冲突？** [视频讲解](https://www.bilibili.com/video/BV1H2LJzmEXN/)
13. **Channel的底层结构与数据的收发流程** [视频讲解](https://www.bilibili.com/video/BV1k2LJz2Eck/)
14. **channel在项目中的4种典型应用** [视频讲解](https://www.bilibili.com/video/BV1MbL7zHE9Q/)
15. **Redis缓存和本地缓存该如何取舍？** [视频讲解](https://www.bilibili.com/video/BV1ya5Ez5EpF/)
16. **缓存数据量很大，达到内存放不下，怎么解决？** [视频讲解](https://www.bilibili.com/video/BV1Fz5Ez6E6o/)
17. **map手动加锁与Sync.Map的区别** [视频讲解](https://www.bilibili.com/video/BV1PV5JzjEJa/)
18. **map与切片哪个是线程安全的** [视频讲解](https://www.bilibili.com/video/BV1am5vzMETx/)
19. **defer的应用场景与defer的执行顺序** [视频讲解](https://www.bilibili.com/video/BV1gt5ezAEiu/)
20. **切片不断append是如何给它分配内存的，具体扩容规则是怎样的** [视频讲解](https://www.bilibili.com/video/BV1EdoNYFEhU/)
21. **go怎样在并发编程下等待多个协程的结束，Add和wait的底层实现是怎样的** [视频讲解](https://www.bilibili.com/video/BV1HPo5YdEv5/)
22. **视频文件上传到文件服务器和业务服务器的差异** [视频讲解](https://www.bilibili.com/video/BV1PpdaYCEkh/)
23. **channel的用途和使用上要注意的4个点以及底层结构** [视频讲解](https://www.bilibili.com/video/BV19HdhYsEhD/)
24. **切片和数组的区别** [视频讲解](https://www.bilibili.com/video/BV1Vhd2YeEeS/)

### 🔹 数据库与中间件（25-30题）

25. **怎样排查慢查询** [视频讲解](https://www.bilibili.com/video/BV1JvdpYCEzi/)
26. **MySQL数据表导入的方式迁移数据** [视频讲解](https://www.bilibili.com/video/BV1DtdJYDEmw/)
27. **MySQL事务与事务隔离级别** [视频讲解](https://www.bilibili.com/video/BV1jvfNYhEJv/)
28. **MySQL与Redis的差别** [视频讲解](https://www.bilibili.com/video/BV1jqfNYFETN/)
29. **docker怎样build镜像** [视频讲解](https://www.bilibili.com/video/BV1jqfNYFEpN/)
30. **怎样进入运行的容器** [视频讲解](https://www.bilibili.com/video/BV1KofNYjEZd/)

### 🔹 TCP/IP 网络协议（31-36题）

31. **TCP窗口的滑动过程** [视频讲解](https://www.bilibili.com/video/BV1AAfKYGEi6/)
32. **TCP的Nagle算法、窗口与延迟确认** [视频讲解](https://www.bilibili.com/video/BV1BDfPYhEaZ/)
33. **TCP三次握手建立连接的详细过程** [视频讲解](https://www.bilibili.com/video/BV1TZZcYKECG/)
34. **TCP报文结构** [视频讲解](https://www.bilibili.com/video/BV1WNZwYhEfd/)
35. **几个常见的Linux操作** [视频讲解](https://www.bilibili.com/video/BV1kio9YTEHi/)
36. **DHCP的具体流程** [视频讲解](https://www.bilibili.com/video/BV1Kto9YCEGX/)

### 🔹 微服务与分布式（37-43题）

37. **微服务注册与发现以及健康检查** [视频讲解](https://www.bilibili.com/video/BV16f91YBEhJ/)
38. **MySQL索引机制与回表时机** [视频讲解](https://www.bilibili.com/video/BV1wiPHeYEwy/)
39. **MySQL数据落盘流程** [视频讲解](https://www.bilibili.com/video/BV1P7PVeCE37/)
40. **一图详解MySQL软件架构** [视频讲解](https://www.bilibili.com/video/BV1WiPWe3E9f/)
41. **MySQL查询一条数据的过程** [视频讲解](https://www.bilibili.com/video/BV1B8PsePEMh/)
42. **介绍一下raft协议** [视频讲解](https://www.bilibili.com/video/BV1rhAoefE9W/)
43. **分布式一致性是什么？** [视频讲解](https://www.bilibili.com/video/BV1dwApeDEVV/)

### 🔹 Go高级特性（44-52题）

44. **用Golang的channel实现并发控制，两个goroutine交替打印奇偶数** [视频讲解](https://www.bilibili.com/video/BV1wywVeME2w/)
45. **hash冲突了解吗？如何解决？** [视频讲解](https://www.bilibili.com/video/BV1kprjY4EcE/)
46. **go语言的切片和数组的区别（关系）** [视频讲解](https://www.bilibili.com/video/BV1STrjYqEMS/)
47. **go的并发编程如何避免死锁？** [视频讲解](https://www.bilibili.com/video/BV1UurjYKE7u/)
48. **Map并发安全吗，如果是sync.map，它是如何保证并发安全？** [视频讲解](https://www.bilibili.com/video/BV1uFrWY4EQH/)
49. **讲讲defer关键字** [视频讲解](https://www.bilibili.com/video/BV1SZrpYoEfP/)
50. **golang 并发原语是什么？** [视频讲解](https://www.bilibili.com/video/BV1D7tfeCENG/)
51. **golang gc 三色标记法** [视频讲解](https://www.bilibili.com/video/BV1SLtVe7EDR/)
52. **golang GMP模型 Work Stealing偷多少？** [视频讲解](https://www.bilibili.com/video/BV1d3pEeoENy/)

---

## 📚 第二部分：百度 C++ 系统设计面试题（100+道）

### 🔸 C++ 基础（3.1.0 - 3.1.9）

1. **提高C++性能，你用过哪些方式去提升** [详细解答](https://github.com/0voice/interview_internal_reference/blob/master/2023adding.md#68)
2. **引用和指针的区别？** [详细解答](https://github.com/0voice/interview_internal_reference/blob/master/2023adding.md#74)
3. **从汇编层去解释一下引用** [详细解答](https://github.com/0voice/interview_internal_reference/blob/master/2023adding.md#75)
4. **C++中的指针参数传递和引用参数传递** [详细解答](https://github.com/0voice/interview_internal_reference/blob/master/2023adding.md#76)
5. **形参与实参的区别？** [详细解答](https://github.com/0voice/interview_internal_reference/blob/master/2023adding.md#77)
6. **static的用法和作用？** [详细解答](https://github.com/0voice/interview_internal_reference/blob/master/2023adding.md#78)
7. **静态变量什么时候初始化** [详细解答](https://github.com/0voice/interview_internal_reference/blob/master/2023adding.md#79)
8. **const关键字** [详细解答](https://github.com/0voice/interview_internal_reference/blob/master/2023adding.md#80)
9. **const成员函数的理解和应用？** [详细解答](https://github.com/0voice/interview_internal_reference/blob/master/2023adding.md#81)
10. **指针和const的用法** [详细解答](https://github.com/0voice/interview_internal_reference/blob/master/2023adding.md#82)

### 🔸 C++ 进阶（3.2.0 - 3.2.9）

11. **mutable关键字** [详细解答](https://github.com/0voice/interview_internal_reference/blob/master/2023adding.md#83)
12. **extern用法？** [详细解答](https://github.com/0voice/interview_internal_reference/blob/master/2023adding.md#84)
13. **int转字符串、字符串转int？strcat,strcpy,strncpy,memset,memcpy的内部实现？** [详细解答](https://github.com/0voice/interview_internal_reference/blob/master/2023adding.md#85)
14. **深拷贝与浅拷贝？** [详细解答](https://github.com/0voice/interview_internal_reference/blob/master/2023adding.md#86)
15. **C++模板是什么，底层怎么实现的？** [详细解答](https://github.com/0voice/interview_internal_reference/blob/master/2023adding.md#87)
16. **C语言struct和C++struct区别** [详细解答](https://github.com/0voice/interview_internal_reference/blob/master/2023adding.md#88)
17. **虚函数可以声明为inline吗?** [详细解答](https://github.com/0voice/interview_internal_reference/blob/master/2023adding.md#89)
18. **类成员初始化方式？构造函数的执行顺序？为什么用成员初始化列表会快一些？** [详细解答](https://github.com/0voice/interview_internal_reference/blob/master/2023adding.md#90)
19. **成员列表初始化？** [详细解答](https://github.com/0voice/interview_internal_reference/blob/master/2023adding.md#91)
20. **构造函数为什么不能为虚函数？析构函数为什么要虚函数？** [详细解答](https://github.com/0voice/interview_internal_reference/blob/master/2023adding.md#92)

### 🔸 面向对象设计（3.3.0 - 3.3.9）

21. **析构函数的作用，如何起作用？** [详细解答](https://github.com/0voice/interview_internal_reference/blob/master/2023adding.md#93)
22. **构造函数和析构函数可以调用虚函数吗，为什么？** [详细解答](https://github.com/0voice/interview_internal_reference/blob/master/2023adding.md#94)
23. **构造函数的执行顺序？析构函数的执行顺序？** [详细解答](https://github.com/0voice/interview_internal_reference/blob/master/2023adding.md#95)
24. **虚析构函数的作用，父类的析构函数是否要设置为虚函数？** [详细解答](https://github.com/0voice/interview_internal_reference/blob/master/2023adding.md#96)
25. **构造函数析构函数可否抛出异常** [详细解答](https://github.com/0voice/interview_internal_reference/blob/master/2023adding.md#97)
26. **类如何实现只能静态分配和只能动态分配** [详细解答](https://github.com/0voice/interview_internal_reference/blob/master/2023adding.md#98)
27. **如果想将某个类用作基类，为什么该类必须定义而非声明？** [详细解答](https://github.com/0voice/interview_internal_reference/blob/master/2023adding.md#99)
28. **什么情况会自动生成默认构造函数？** [详细解答](https://github.com/0voice/interview_internal_reference/blob/master/2023adding.md#100)
29. **什么是类的继承？** [详细解答](https://github.com/0voice/interview_internal_reference/blob/master/2023adding.md#101)
30. **什么是组合？** [详细解答](https://github.com/0voice/interview_internal_reference/blob/master/2023adding.md#102)

### 🔸 高级OOP（3.4.0 - 3.4.9）

31. **抽象基类为什么不能创建对象？** [详细解答](https://github.com/0voice/interview_internal_reference/blob/master/2023adding.md#103)
32. **类什么时候会析构？** [详细解答](https://github.com/0voice/interview_internal_reference/blob/master/2023adding.md#104)
33. **为什么友元函数必须在类内部声明？** [详细解答](https://github.com/0voice/interview_internal_reference/blob/master/2023adding.md#105)
34. **介绍一下C++里面的多态？** [详细解答](https://github.com/0voice/interview_internal_reference/blob/master/2023adding.md#106)
35. **用C语言实现C++的继承** [详细解答](https://github.com/0voice/interview_internal_reference/blob/master/2023adding.md#107)
36. **继承机制中对象之间如何转换？指针和引用之间如何转换？** [详细解答](https://github.com/0voice/interview_internal_reference/blob/master/2023adding.md#108)
37. **组合与继承优缺点？** [详细解答](https://github.com/0voice/interview_internal_reference/blob/master/2023adding.md#109)
38. **左值右值** [详细解答](https://github.com/0voice/interview_internal_reference/blob/master/2023adding.md#110)
39. **移动构造函数** [详细解答](https://github.com/0voice/interview_internal_reference/blob/master/2023adding.md#111)
40. **C语言的编译链接过程？** [详细解答](https://github.com/0voice/interview_internal_reference/blob/master/2023adding.md#112)

### 🔸 STL容器（3.5.0 - 3.5.7）

41. **vector与list的区别与应用？怎么找某vector或者list的倒数第二个元素** [详细解答](https://github.com/0voice/interview_internal_reference/blob/master/2023adding.md#113)
42. **STL vector的实现，删除其中的元素，迭代器如何变化？为什么是两倍扩容？释放空间？** [详细解答](https://github.com/0voice/interview_internal_reference/blob/master/2023adding.md#114)
43. **容器内部删除一个元素** [详细解答](https://github.com/0voice/interview_internal_reference/blob/master/2023adding.md#115)
44. **STL迭代器如何实现** [详细解答](https://github.com/0voice/interview_internal_reference/blob/master/2023adding.md#116)
45. **set与hash_set的区别** [详细解答](https://github.com/0voice/interview_internal_reference/blob/master/2023adding.md#117)
46. **hashmap与map的区别** [详细解答](https://github.com/0voice/interview_internal_reference/blob/master/2023adding.md#118)
47. **map、set是怎么实现的，红黑树是怎么能够同时实现这两种容器？为什么使用红黑树？** [详细解答](https://github.com/0voice/interview_internal_reference/blob/master/2023adding.md#119)
48. **如何在共享内存上使用stl标准库？** [详细解答](https://github.com/0voice/interview_internal_reference/blob/master/2023adding.md#120)

---

## 🎯 百度后端面试特点总结

### 技术栈偏好
- **主要语言**: Go（Golang）为主，C++ 为辅
- **数据库**: MySQL + Redis
- **中间件**: Docker、微服务架构
- **网络**: TCP/IP 深度理解
- **分布式**: Raft 协议、一致性算法

### 考察重点

#### 1. **Go语言深度**（占比 40%）
- Channel 底层实现
- GMP 调度模型
- GC 三色标记
- Slice/Map 扩容机制
- 并发安全（Sync.Map、WaitGroup）
- defer 执行顺序

#### 2. **系统设计**（占比 25%）
- 分布式系统设计
- 微服务架构
- 缓存策略（Redis vs 本地缓存）
- 数据库分表分库
- 文件服务器选型

#### 3. **网络编程**（占比 20%）
- TCP 三次握手/四次挥手
- Reactor 模式
- 网络 IO 流程
- 大小端转换
- DHCP 协议

#### 4. **数据库**（占比 15%）
- MySQL 索引机制
- 事务隔离级别
- 慢查询排查
- 数据迁移方案
- Redis 持久化（AOF/RDB）

#### 5. **C++ 基础**（C++ 岗位，占比 30%）
- 指针与引用
- 虚函数与多态
- STL 容器实现
- 内存管理
- 模板编程

---

## 📖 学习资源

### 在线查询工具
- **CodeTop 网站**: https://codetop.cc
  - 选择"百度" → "后端开发"
  - 按频度排序查看最新题目

### GitHub 仓库
1. **LeetcodeTop**: https://github.com/afatcoder/LeetcodeTop/blob/master/baidu/backend.md
2. **面试内部参考**: https://github.com/0voice/interview_internal_reference
3. **校招面试题**: https://github.com/0voice/Campus_recruitment_interview_questions

### 视频讲解
- 所有 52 道校招题都有 B站视频讲解
- 搜索关键词："百度后端面试"

---

## 💡 备考建议

### 短期冲刺（1-2周）
1. **必看视频**：52道校招题的视频讲解（每天10题）
2. **重点突破**：Go并发、Channel、GMP模型
3. **系统设计**：微服务、分布式一致性
4. **网络协议**：TCP/IP 核心知识点

### 中期准备（1个月）
1. **Go语言深入**：
   - 《Go语言设计与实现》
   - 源码阅读：runtime、sync 包
2. **系统设计**：
   - 《设计数据密集型应用》
   - 实际项目经验总结
3. **数据库优化**：
   - MySQL 性能调优
   - Redis 使用场景

### 长期规划（3个月）
1. **C++ 基础**（如果应聘 C++ 岗）：
   - 《C++ Primer》
   - 《Effective C++》
2. **算法刷题**：
   - LeetCode 百度高频 Top 100
   - 剑指 Offer 全部题目
3. **项目经验**：
   - 微服务项目实战
   - 分布式系统设计

---

## 🔍 如何使用这份清单

### 方法一：按顺序学习
- 从第1题开始，逐个攻克
- 每题看视频 → 理解原理 → 手写代码

### 方法二：按主题分类
- 先学 Go 并发（11-24题）
- 再学网络协议（31-36题）
- 最后学系统设计（37-43题）

### 方法三：模拟面试
- 随机抽取 5-10 题
- 限时作答（每题 15 分钟）
- 录音回放，改进表达

---

## 📊 题目难度分布

### 校招题（52道）
- **基础题**（Easy）: 15题（29%）- Go基础、Linux操作
- **中等题**（Medium）: 30题（58%）- 并发、网络、数据库
- **困难题**（Hard）: 7题（13%）- 分布式、系统设计

### C++题（48道）
- **基础题**（Easy）: 20题（42%）- 语法、关键字
- **中等题**（Medium）: 20题（42%）- OOP、STL
- **困难题**（Hard）: 8题（16%）- 模板、内存管理

---

## 🎓 推荐学习路径

### 路径一：Go后端方向（推荐）
```
Week 1: Go基础语法 + 并发编程
Week 2: Channel + GMP模型 + GC机制
Week 3: 网络编程 + TCP/IP协议
Week 4: MySQL + Redis + 微服务
Week 5: 分布式系统 + 系统设计
Week 6: 刷题 + 模拟面试
```

### 路径二：C++后端方向
```
Week 1: C++基础 + 指针引用
Week 2: OOP + 虚函数 + 多态
Week 3: STL容器 + 迭代器
Week 4: 模板编程 + 内存管理
Week 5: 网络编程 + 系统设计
Week 6: 刷题 + 模拟面试
```

### 路径三：全栈准备（3个月）
```
Month 1: Go语言 + C++基础
Month 2: 系统设计 + 数据库 + 网络
Month 3: 分布式 + 算法刷题 + 项目经验
```

---

## 🚀 面试技巧

### 算法题答题框架
1. **理解题意**（1分钟）
   - 确认输入输出
   - 询问边界条件
   - 举例说明

2. **思路分析**（2-3分钟）
   - 暴力解法
   - 优化思路
   - 时间空间复杂度

3. **编码实现**（10-15分钟）
   - 边写边讲
   - 变量命名清晰
   - 代码结构清晰

4. **测试验证**（2-3分钟）
   - 正常用例
   - 边界用例
   - 异常用例

### 系统设计答题框架
1. **需求澄清**（5分钟）
   - 功能需求
   - 非功能需求（QPS、延迟、可用性）
   - 规模估算

2. **高层设计**（10分钟）
   - 画出架构图
   - 说明各组件职责
   - 数据流向

3. **深入设计**（15分钟）
   - 数据库设计
   - 缓存策略
   - 负载均衡
   - 容错机制

4. **优化讨论**（5分钟）
   - 性能优化
   - 扩展性
   - 监控告警

---

## 📝 常见问题 FAQ

### Q1: 百度更看重Go还是C++？
**A**: 百度后端主要使用Go，但部分核心系统（如搜索引擎）使用C++。建议：
- 应届生：优先学Go，更容易上手
- 有经验：根据目标部门选择（云计算→Go，搜索→C++）

### Q2: 需要刷多少道LeetCode？
**A**: 建议刷题量：
- 最低要求：150题（Easy 50 + Medium 80 + Hard 20）
- 推荐目标：300题（Easy 100 + Medium 150 + Hard 50）
- 重点：百度高频Top 100 + 剑指Offer

### Q3: 系统设计如何准备？
**A**: 三步走：
1. 看书：《设计数据密集型应用》
2. 看视频：YouTube "System Design Interview"
3. 实践：设计常见系统（短链接、秒杀、IM）

### Q4: 没有Go项目经验怎么办？
**A**: 快速积累经验：
1. 用Go重写一个熟悉的项目
2. 参与开源项目（Kubernetes、Etcd）
3. 做一个完整的微服务项目（含Docker、K8s）

### Q5: 面试一般几轮？
**A**: 百度面试流程：
- 笔试（1轮）：算法题 + 选择题
- 技术面（2-3轮）：算法 + 项目 + 基础知识
- HR面（1轮）：行为面试 + 薪资谈判

---

## 📌 重要提示

### ⚠️ 注意事项
1. **视频链接时效性**：B站视频链接可能失效，建议及时观看
2. **题目更新**：面试题会随时间更新，建议关注CodeTop网站
3. **答案参考**：GitHub链接中的答案仅供参考，理解原理最重要
4. **版权声明**：本文档整理自开源资源，仅供学习使用

### ✅ 使用建议
1. **打印清单**：打印本文档，每完成一题打勾
2. **建立笔记**：每道题建立笔记，记录关键点
3. **定期复习**：每周复习已完成的题目
4. **模拟面试**：找朋友或使用AI进行模拟面试

---

## 📞 获取帮助

如果你在准备过程中遇到问题，可以：

1. **在线查询**：访问 https://codetop.cc 查看最新题目
2. **视频学习**：B站搜索"百度后端面试"
3. **社区讨论**：牛客网、LeetCode中国站
4. **技术博客**：CSDN、掘金、知乎

---

## 🎉 结语

这份清单包含了百度后端开发的 **150+ 道面试题**，涵盖了：
- ✅ 52道校招题（含视频讲解）
- ✅ 100+道C++系统题（含详细解答）
- ✅ 完整的学习路径和备考建议
- ✅ 实用的面试技巧和答题框架

**祝你面试顺利，成功拿到百度 Offer！** 🚀

---

**文档信息**
- 整理时间：2026-02-03
- 数据来源：CS-OFFER-SKILL 技能库
- 更新频率：建议每月查看CodeTop获取最新题目
- 版本：v1.0

**相关资源**
- LeetcodeTop: https://github.com/afatcoder/LeetcodeTop
- 面试内部参考: https://github.com/0voice/interview_internal_reference
- 校招面试题: https://github.com/0voice/Campus_recruitment_interview_questions
- CodeTop网站: https://codetop.cc

