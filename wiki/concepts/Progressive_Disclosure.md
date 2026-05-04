---
type: concept
tags: ["Claude", "Skill", "提示工程", "上下文工程"]
summary: "渐进披露：Skill 用三级加载系统在保留专业能力的同时最小化 token 占用"
sources: ["raw/大模型/The-Complete-Guide-to-Building-Skill-for-Claude.pdf"]
updated: "2026-05-04"
---

# Progressive Disclosure（渐进披露）

## 定义

**Progressive Disclosure**（渐进披露）是 Claude Skill 的核心设计原则：通过**三级**信息加载机制，让 Claude 在合适的时机、加载合适粒度的信息，而不是把所有内容一次塞进上下文。

> [!quote]
> "This metadata...provides just enough information for Claude to know when each skill should be used without loading all of it into context."
> — Anthropic Engineering Blog

## 三级机制

| 级别 | 内容 | 加载时机 | Token 占用 |
|------|------|----------|------------|
| Level 1 | YAML frontmatter（`name` + `description`） | **始终**在系统提示中 | 极小 |
| Level 2 | SKILL.md 正文 | Claude 判断 Skill 与当前任务相关时 | 中等 |
| Level 3 | `references/` 等链接文件 | Claude 在执行中按需打开 | 按需 |

### 含义

- **Level 1（一直驻留）**：极简的元数据，让 Claude 知道"这个 Skill 在干什么、什么时候该用"。
- **Level 2（命中即加载）**：完整指令、流程、示例。一旦激活才进上下文。
- **Level 3（按需打开）**：长文档、API 细节、模板等。Claude 自己导航打开。

## 为什么重要

- **token 经济**：上下文窗口是稀缺资源。一个 vault 里可能有 50+ Skill，全量加载会瞬间占满。
- **能力扩展**：用户可以同时启用大量 Skill，因为只有命中的那几个会真正消耗 token。
- **专业不被稀释**：每个 Skill 拥有完整的"展开版指令"，但只在被需要时展开。

## 实践指引

### 怎么用好渐进披露

1. **frontmatter 极致精炼**
   - `description` 是 Skill 的"广告位"，必须同时写清做什么 + 何时使用 + 触发短语
   - 长指令绝不写在 frontmatter 里
2. **SKILL.md 控制在 5000 词以内**
   - 把 API 详情、长 reference、模板下沉到 `references/`
   - 主文件保留：触发说明、关键步骤、错误处理、引用入口
3. **`references/` 显式链接**
   - 在 SKILL.md 中明确告知 Claude "Before doing X, read `references/y.md`"
   - Claude 才会在合适时机打开这些文件

### 反模式

- ❌ 把所有 API 文档塞进 SKILL.md 主体
- ❌ 在 frontmatter 里写多段指令
- ❌ 启用 50+ 个不必要的 Skill 期待 Claude 自己挑

## 与其它"上下文工程"思路的对比

| 思路 | 核心做法 | 与渐进披露的关系 |
|------|----------|-------------------|
| RAG（[[concepts/RAG]]） | 检索时拉相关文档 | 同样按需加载，但来源是外部知识库 |
| Meta Prompting（[[concepts/Meta_Prompting]]） | 用结构提示替代示例 | 同样追求"以更少 token 表达更多结构" |
| Skill Progressive Disclosure | 三级文件夹按需打开 | 静态打包 + Claude 主动导航 |

## 主要来源

- [[sources/Building_Skills_for_Claude_Guide]] — Chapter 1 Fundamentals

## 关联

- [[concepts/Claude_Skill]]
- [[concepts/MCP]]
- [[concepts/RAG]]
- [[concepts/Meta_Prompting]]

---

*概念页基于 Anthropic 官方《Building Skills for Claude》指南创建*
