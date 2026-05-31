> 原始帖子：一个视频讲透 Harmes [[agent]] 面试问题.md

---
## 📋 基本信息
- **原标题**：一个视频讲透 Harmes [[agent]] 面试问题
- **帖子类型**：视频帖子
- **互动数据**：点赞225、收藏353、评论10

## 🎯 核心主题
该视频帖子针对[[llm]]行业面试中高频考察的[[hermes]]（也作Harmes）[[agent]]相关考点，系统讲解其架构设计、记忆模块机制、核心优势，对比其与开源[[agent]]框架[[openclaw]]的差异，同时汇总了常见面试题的标准答案，帮助开发者备战相关技术面试。

## 📌 关键要点
- [[hermes]] [[agent]]是基于[[openclaw]]二次开发的开源AI [[agent]]框架，为2026年春末行业顶流产品，支持[[Linux]]、[[macOS]]、WSL2、Termux运行，数据本地存储无云中转，采用MIT开源协议，可通过ACP协议与[[openclaw]]互相调用。
- [[hermes]]架构比[[openclaw]]更模块化，新增Gateway中间件层支持[[Telegram]]、Discord等多平台通信，同时支持集中式、分布式两种部署模式，分布式架构具备更优的可扩展性与容错性。
- 记忆模块是[[hermes]]的核心创新点，分为静态记忆（含初始配置Bootstrap Files、可调用技能库[[skill]] Library）和动态记忆（含对话历史Session Transcript、快速检索索引Retrieval Index），采用向量数据库+嵌入模型实现高效语义检索。
- [[hermes]]配套记忆动态更新机制：Compaction压缩机制定期清理压缩记忆避免上下文窗口溢出；Reflection反思机制支持[[agent]]定期回顾对话历史、自我修正更新知识，实现长期自主学习。
- 汇总了[[hermes]]相关高频面试题及标准答案，核心考点包括[[hermes]]与[[openclaw]]的差异、[[hermes]]核心优势、上下文窗口限制的解决方案三类。

## 🏷️ 关键词标签
#HermesAgent #AIAgent #[[llm]]面试 #[[openclaw]] #[[agent]]架构 #[[agent]]记忆管理 #[[llm]]应用开发 #人工智能就业 #程序员面试

## 🔗 相关实体
[[hermes]] [[agent]]
[[openclaw]]
OpenRouter
[[Linux]]
[[macOS]]
WSL2
Termux
向量数据库
嵌入模型
[[Telegram]]
Discord

## 💡 关联概念
AI [[agent]]
静态记忆
动态记忆
记忆压缩（Compaction）
记忆反思（Reflection）
集中式架构
分布式架构
上下文窗口限制
语义检索
可扩展性
容错性
---
