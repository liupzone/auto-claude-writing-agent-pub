# 系统设计参考

## 系统设计基础

### 设计原则
1. **可扩展性 (Scalability)**
   - 水平扩展 vs 垂直扩展
   - 无状态设计
   - 数据分片

2. **可用性 (Availability)**
   - 冗余备份
   - 故障转移
   - 健康检查

3. **性能 (Performance)**
   - 缓存策略
   - 异步处理
   - CDN 加速

4. **一致性 (Consistency)**
   - 强一致性
   - 最终一致性
   - 因果一致性

### CAP 定理
- **C (Consistency):** 一致性
- **A (Availability):** 可用性
- **P (Partition Tolerance):** 分区容错性
- **权衡：** 只能同时满足两个

### BASE 理论
- **BA (Basically Available):** 基本可用
- **S (Soft State):** 软状态
- **E (Eventually Consistent):** 最终一致性

## 核心组件

### 负载均衡 (Load Balancer)
**算法：**
- 轮询 (Round Robin)
- 最少连接 (Least Connections)
- IP Hash
- 加权轮询

**层级：**
- L4 负载均衡（传输层）
- L7 负载均衡（应用层）

**工具：**
- Nginx
- HAProxy
- AWS ELB

### 缓存 (Cache)
**策略：**
- Cache-Aside
- Read-Through
- Write-Through
- Write-Behind

**淘汰算法：**
- LRU (Least Recently Used)
- LFU (Least Frequently Used)
- FIFO (First In First Out)

**层级：**
- 浏览器缓存
- CDN 缓存
- 应用缓存
- 数据库缓存

**工具：**
- Redis
- Memcached
- Varnish

### 数据库 (Database)

#### 关系型数据库 (SQL)
**特点：**
- ACID 事务
- 结构化数据
- 复杂查询

**优化：**
- 索引优化
- 查询优化
- 分库分表

**工具：**
- MySQL
- PostgreSQL
- Oracle

#### 非关系型数据库 (NoSQL)
**类型：**
- 键值存储（Redis, DynamoDB）
- 文档存储（MongoDB, CouchDB）
- 列存储（Cassandra, HBase）
- 图数据库（Neo4j）

**选择依据：**
- 数据模型
- 查询模式
- 扩展需求
- 一致性要求

### 消息队列 (Message Queue)
**作用：**
- 异步处理
- 削峰填谷
- 解耦系统
- 可靠传输

**模式：**
- 点对点（Queue）
- 发布订阅（Topic）

**工具：**
- RabbitMQ
- Kafka
- AWS SQS
- Redis Pub/Sub

### 微服务 (Microservices)
**优点：**
- 独立部署
- 技术多样性
- 故障隔离
- 团队自治

**挑战：**
- 服务发现
- 分布式事务
- 数据一致性
- 监控调试

**工具：**
- Docker
- Kubernetes
- Service Mesh (Istio)

## 数据分片 (Sharding)

### 分片策略
1. **范围分片 (Range-based)**
   - 按 ID 范围
   - 简单但可能不均衡

2. **哈希分片 (Hash-based)**
   - 均匀分布
   - 难以范围查询

3. **地理分片 (Geo-based)**
   - 按地理位置
   - 降低延迟

### 一致性哈希
- 解决节点增减问题
- 虚拟节点提高均衡性

## 经典系统设计案例

### 1. 设计 URL 缩短服务
**需求：**
- 长 URL → 短 URL
- 短 URL → 长 URL
- 高可用、低延迟

**设计要点：**
- Base62 编码
- 哈希冲突处理
- 缓存热门 URL
- 数据库分片

**估算：**
- 100M 新 URL/月
- 10B 重定向/月
- 存储：100M * 12月 * 5年 * 500字节 ≈ 3TB

### 2. 设计 Twitter
**需求：**
- 发推文
- 关注用户
- 时间线（Timeline）
- 搜索

**设计要点：**
- Fan-out 策略（推 vs 拉）
- 时间线生成
- 热点数据缓存
- 全文搜索（Elasticsearch）

**数据模型：**
- User 表
- Tweet 表
- Follow 关系表
- Timeline 缓存

### 3. 设计 Instagram
**需求：**
- 上传照片
- 关注用户
- Feed 流
- 点赞评论

**设计要点：**
- 图片存储（S3）
- CDN 加速
- Feed 生成算法
- 推荐系统

### 4. 设计 Uber
**需求：**
- 司机乘客匹配
- 实时位置追踪
- 路径规划
- 计费系统

**设计要点：**
- 地理位置索引（Geohash）
- WebSocket 实时通信
- 地图服务集成
- 分布式锁

### 5. 设计 YouTube
**需求：**
- 视频上传
- 视频播放
- 推荐系统
- 评论弹幕

**设计要点：**
- 视频转码
- CDN 分发
- 自适应码率
- 推荐算法

### 6. 设计聊天系统
**需求：**
- 一对一聊天
- 群聊
- 在线状态
- 消息历史

**设计要点：**
- WebSocket 长连接
- 消息队列
- 消息存储
- 未读消息计数

### 7. 设计搜索引擎
**需求：**
- 网页爬取
- 索引构建
- 查询处理
- 排名算法

**设计要点：**
- 分布式爬虫
- 倒排索引
- PageRank
- 查询优化

## 性能优化

### 数据库优化
1. **索引优化**
   - B-Tree 索引
   - 哈希索引
   - 全文索引

2. **查询优化**
   - 避免 SELECT *
   - 使用 EXPLAIN
   - 批量操作

3. **分库分表**
   - 垂直拆分
   - 水平拆分
   - 读写分离

### 缓存优化
1. **缓存穿透**
   - 布隆过滤器
   - 缓存空值

2. **缓存击穿**
   - 互斥锁
   - 永不过期

3. **缓存雪崩**
   - 过期时间随机化
   - 多级缓存

### API 优化
1. **批量接口**
2. **分页查询**
3. **字段过滤**
4. **压缩传输**

## 监控与运维

### 监控指标
- **系统指标：** CPU、内存、磁盘、网络
- **应用指标：** QPS、延迟、错误率
- **业务指标：** DAU、转化率

### 日志系统
- **ELK Stack：** Elasticsearch + Logstash + Kibana
- **分布式追踪：** Jaeger, Zipkin

### 告警系统
- **阈值告警**
- **异常检测**
- **告警聚合**

## 安全设计

### 认证授权
- **OAuth 2.0**
- **JWT Token**
- **RBAC 权限模型**

### 数据安全
- **加密传输（HTTPS）**
- **加密存储**
- **敏感信息脱敏**

### 防护措施
- **限流（Rate Limiting）**
- **防 DDoS**
- **SQL 注入防护**
- **XSS 防护**

## 面试技巧

### 设计步骤
1. **需求澄清（5分钟）**
   - 功能需求
   - 非功能需求
   - 规模估算

2. **高层设计（10分钟）**
   - 画架构图
   - 确定组件
   - 数据流向

3. **深入设计（15分钟）**
   - 数据库设计
   - API 设计
   - 关键算法

4. **权衡讨论（5分钟）**
   - 瓶颈分析
   - 优化方案
   - 扩展性

### 常见问题
1. **如何处理热点数据？**
   - 多级缓存
   - 限流降级

2. **如何保证数据一致性？**
   - 分布式事务
   - 最终一致性

3. **如何提高系统可用性？**
   - 冗余备份
   - 故障转移
   - 降级熔断

4. **如何优化数据库性能？**
   - 索引优化
   - 读写分离
   - 分库分表

## 推荐资源
- 《Designing Data-Intensive Applications》
- 《System Design Interview》
- Grokking the System Design Interview
- System Design Primer (GitHub)
