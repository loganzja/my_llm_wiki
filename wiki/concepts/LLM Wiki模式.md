---
type: concept
tags: ["knowledge-management", "llm", "obsidian", "wiki"]
summary: "让 LLM 维护可复利的个人知识层，替代人类处理繁琐的交叉引用和一致性检查"
sources: ["README.md"]
updated: 2026-04-12
---

# LLM Wiki 模式

## 定义

**LLM Wiki 模式** 是由 Andrej Karpathy 提出的一种知识管理范式：

> 让 **LLM 处理人类不擅长的记账工作**，让知识真正复利增长。

核心思想是将知识管理分为三层：
- **原始资料层**（raw/）：不可变的事实来源
- **知识层**（wiki/）：LLM 维护的结构化知识网络
- **配置层**（TheSchema.md）：定义系统规则和工作流

## 核心理念

### 传统 Wiki 失败的原因

传统 Wiki 的维护成本太高——**人类不擅长处理**：
- 繁琐的交叉引用
- 一致性检查
- 内容更新同步
- 孤立页面识别

### LLM 的优势

LLM 恰好擅长这些「记账」工作：
- 自动提取关键信息
- 维护页面间链接关系
- 发现知识矛盾
- 生成结构化摘要

### 复利增长

> "The wiki is a persistent, compounding artifact"

知识一旦写入 wiki，可以：
- 被后续查询复用
- 与新知识自动关联
- 持续积累形成网络效应

## 三层架构

```
.
├── raw/                    # 原始资料（只读）
│   ├── papers/            # 论文、文章
│   ├── books/             # 书籍摘录
│   └── media/             # 图片、视频等
│
├── wiki/                   # 知识层（LLM 维护）
│   ├── sources/           # 来源摘要页
│   ├── entities/          # 实体页（人物、项目等）
│   ├── concepts/          # 概念页（方法、理论等）
│   ├── comparisons/       # 比较分析页
│   ├── overview/          # 总览综合页
│   ├── index.md           # 内容索引
│   └── log.md             # 操作日志
│
├── TheSchema.md           # 系统配置文档
└── README.md              # 项目说明
```

## 页面类型

### 1. Source Summary（来源摘要页）

路径：`wiki/sources/xxx.md`

记录单个来源的核心要点，包括：
- 来源信息（标题、作者、时间、链接）
- 核心要点（3-7 条 bullet）
- 关键引文
- 关联实体/概念链接

### 2. Entity Page（实体页）

路径：`wiki/entities/xxx.md`

记录人物、书籍、项目等实体：
- 基本信息
- 行为/特征/状态
- 相关事件/计划
- 来源引用

### 3. Concept Page（概念页）

路径：`wiki/concepts/xxx.md`

记录方法、理论、模型等概念：
- 定义
- 使用场景/步骤
- 在本知识库中的应用示例
- 关联实体/概念

### 4. Comparison Page（比较页）

路径：`wiki/comparisons/xxx_vs_yyy.md`

对比分析：
- 比较对象简介
- 相同点
- 不同点
- 结论/选择建议

### 5. Overview / Synthesis（总览页）

路径：`wiki/overview/xxx.md`

主题综述：
- 一句话结论
- 当前理解/总体框架
- 支撑它的主要来源
- 未决问题

## 三个日常操作

### 1. Ingest（导入）

添加新资料到 `raw/`，LLM 阅读并：
- 创建来源摘要页
- 更新相关实体/概念页
- 维护交叉引用
- 记录到操作日志

**指令示例**：
```
"请基于 raw/xxx.pdf 进行 Ingest"
```

### 2. Query（查询）

向 Wiki 提问，LLM：
- 搜索相关页面
- 综合回答并附上引用
- 可选：将有价值的回答写回为新页面

**指令示例**：
```
"XXX 和 YYY 有什么区别？"
```

### 3. Lint（检查）

定期审计 Wiki 健康度：
- 发现矛盾和过时内容
- 识别孤立页面
- 建议合并/拆分
- 补充缺失的交叉引用

**指令示例**：
```
"请对 wiki 做一次 Lint"
```

## 规范要点

### Frontmatter 格式

```yaml
---
type: "source|entity|concept|comparison|overview"
tags: ["tag1", "tag2"]
summary: "一句话说明这页的核心内容"
sources: ["raw/xxx.pdf", "raw/yyy.md"]
updated: "2026-04-12"
---
```

### 命名规范

- 中文 + 下划线，稳定可读
- 示例：`概念_费曼学习法.md`、`人物_马斯克.md`

### 链接规范

- 使用 Obsidian `[[wikilink]]` 语法
- 内部页面：`[[实体/OpenClaw]]`
- 相对路径：`[[concepts/AI Agent]]`

## 工具选择

当需要查找笔记间的关系时，**优先使用 obsidian-cli**：
- Wiki links（双向链接）查询
- Tags 搜索
- Frontmatter 信息提取
- 笔记间关系分析

## 操作原则

> [!tip] 不确定时，先提议再执行，不做大规模自动改动

## 起源

- **提出者**：Andrej Karpathy
- **原文**：https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f
- **工具**：Obsidian

## 相关概念

- [[AI Agent]] - 能自主执行任务的智能体
- [[Obsidian]] - 支持双向链接的知识管理工具

## 来源

- [[README|项目 README]]
- [[TheSchema]] - 本仓库的系统配置文档
