---
type: concept
tags: ["MCP", "Claude", "AI_Agents", "Anthropic", "open-standard"]
summary: "MCP（Model Context Protocol）是 Anthropic 主导的开放协议，让 Claude 等 AI 标准化连接外部服务和工具"
sources: ["raw/大模型/The-Complete-Guide-to-Building-Skill-for-Claude.pdf"]
updated: "2026-05-04"
---

# MCP（Model Context Protocol）

## 定义

**MCP**（Model Context Protocol，模型上下文协议）是 Anthropic 推出并已成为开放标准的协议，用来把 LLM 与外部数据源、工具、服务标准化对接。它解决"AI 怎么访问真实世界"的问题——让 Claude 能调用 Notion、Linear、Asana、Sentry、Figma 等的能力，而不是只在自己的对话框里思考。

## 厨房与菜谱：MCP 与 Skill 的分工

> "MCP provides the professional kitchen: access to tools, ingredients, and equipment.
> Skills provide the recipes: step-by-step instructions on how to create something valuable."
> — Anthropic《Building Skills for Claude》

| 维度 | MCP | Skill |
|------|-----|-------|
| 比喻 | 专业厨房（工具、原料） | 菜谱（如何做菜） |
| 角色 | 连接性 (Connectivity) | 知识层 (Knowledge) |
| 提供 | 实时数据访问、工具调用 | 工作流编排、最佳实践 |
| 回答的问题 | Claude **能**做什么 | Claude **应**怎么做 |
| 例子 | Notion MCP 提供页面读写 API | Notion 项目初始化 Skill 编排建库流程 |

## 为什么二者结合很重要

### 没有 Skill 的 MCP

- 用户连上 MCP，但不知道下一步该让 AI 做什么
- 每次对话从零开始，结果不一致
- 用户把工作流问题归咎于 MCP 连接器

### MCP + Skill

- 用户说"做 X"，Skill 自动激活并调用合适的 MCP 工具
- 工作流可重复、最佳实践内嵌
- 学习曲线显著降低

## 在 Skill 中使用 MCP 的 5 种范式

详见 [[concepts/Claude_Skill]]：

1. **Sequential workflow orchestration** — 顺序串多个 MCP 调用
2. **Multi-MCP coordination** — Figma + Drive + Linear + Slack 跨服务协作
3. **Iterative refinement** — 多轮调用直到产出达标
4. **Context-aware tool selection** — 同样的目标按上下文挑选 MCP
5. **Domain-specific intelligence** — 在 MCP 调用之前/之后嵌入合规、风控等领域逻辑

## 与 Skill 一起做"问题优先 vs 工具优先"的设计

| 入口 | 描述 | 适合策略 |
|------|------|----------|
| **Problem-first** | 用户描述结果（"建一个项目工作区"），Skill 自动编排正确的 MCP 调用 | Skill 主导编排 |
| **Tool-first** | 用户已经接好 MCP（"我有 Notion MCP"），Skill 教 Claude 最佳用法 | Skill 提供专业知识 |

## 在 API 中使用 Skill + MCP

- `/v1/skills` 端点用于列举与管理 Skill
- Messages API 通过 `container.skills` 参数挂载 Skill
- 需要 **Code Execution Tool beta** 提供安全沙箱
- 与 Claude Agent SDK 协同，可在自定义 Agent 中调用

## 开放标准化进展

- 已发布为开放标准，类似协议层
- 与生态伙伴合作推进，跨工具/平台可移植
- Anthropic 在 2025 年 12 月 18 日上线了 workspace 级 Skill 分发

## 主要来源

- [[sources/Building_Skills_for_Claude_Guide]] — Chapter 1 / Chapter 5

## 关联

- [[entities/Anthropic]]
- [[concepts/Claude_Skill]]
- [[concepts/Progressive_Disclosure]]
- [[concepts/AI_Agent]]
- [[concepts/AI Agent]]

---

*概念页基于 Anthropic 官方《Building Skills for Claude》指南创建*
