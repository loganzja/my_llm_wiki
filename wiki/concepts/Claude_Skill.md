---
type: concept
tags: ["Claude", "Skill", "Anthropic", "AI_Agents", "提示工程"]
summary: "Claude Skill 是把指令、脚本和资源打包成文件夹的可复用能力单元，通过 YAML 描述决定何时被自动加载"
sources: ["raw/大模型/The-Complete-Guide-to-Building-Skill-for-Claude.pdf"]
updated: "2026-05-04"
---

# Claude Skill

## 定义

**Skill** 是 Anthropic 为 Claude 定义的一种可复用能力封装：把一组指令、脚本、参考文档、模板打包成一个文件夹，通过 `SKILL.md` 的 YAML frontmatter 告知 Claude 何时该加载它。本质上是把"教 Claude 一次"的过程标准化、可移植、可分发。

> [!info] 一句话
> Skill = 可复用的工作流知识包，让 Claude 自动套用最佳实践，而不是每次重新解释。

## 文件夹结构

```
your-skill-name/
├── SKILL.md            # 必需：主指令文件（YAML frontmatter + Markdown）
├── scripts/            # 可选：可执行代码（Python/Bash 等）
├── references/         # 可选：补充文档，按需加载
└── assets/             # 可选：模板、字体、图标等产出资产
```

### 命名规则（强约束）

- 文件夹：`kebab-case`（不允许空格 / 下划线 / 大写）
- 主文件名必须是精确的 `SKILL.md`（区分大小写）
- Skill 名不允许以 `claude` 或 `anthropic` 开头（保留前缀）
- Skill 文件夹内不要放 `README.md`（仓库级 README 例外）

## YAML Frontmatter

最小可用：

```yaml
---
name: your-skill-name
description: 做什么 + 何时使用 + 触发短语
---
```

完整字段：

| 字段 | 必需 | 说明 |
|------|------|------|
| `name` | ✅ | kebab-case，与文件夹同名 |
| `description` | ✅ | ≤ 1024 字符，**必须**包含 [What] + [When] + 触发短语 |
| `license` | ❌ | 开源时使用，常见 MIT / Apache-2.0 |
| `compatibility` | ❌ | 1-500 字符，环境/依赖说明 |
| `metadata` | ❌ | 自定义 KV：author、version、mcp-server、tags 等 |
| `allowed-tools` | ❌ | 限制工具访问，如 `"Bash(python:*) WebFetch"` |

**安全限制**：frontmatter 内禁止出现 XML `< >`（防 prompt 注入）。

## description 字段：决定生死

由于 frontmatter 是渐进披露第一级（始终在系统提示中），`description` 直接决定 Skill 是否会被自动激活。

✅ 好例子：
```
description: Analyzes Figma design files and generates developer
handoff documentation. Use when user uploads .fig files, asks
for "design specs", "component documentation", or "design-to-code
handoff".
```

❌ 坏例子：
- "Helps with projects."（太宽泛）
- "Creates sophisticated multi-page documentation systems."（缺触发短语）
- "Implements the Project entity model..."（技术语言，无用户视角）

## 三大设计原则

1. **Progressive Disclosure** — 详见 [[concepts/Progressive_Disclosure]]
2. **Composability** — 多 Skill 同时加载不冲突
3. **Portability** — Claude.ai / Claude Code / API 行为一致

## 三类常见用例

| 类别 | 用途 | 代表 Skill |
|------|------|-----------|
| Document & Asset Creation | 高质量文档/PPT/前端产出 | frontend-design、docx、pptx、xlsx |
| Workflow Automation | 多步骤标准化流程 | skill-creator |
| MCP Enhancement | MCP 之上叠加工作流知识 | sentry-code-review |

## 5 种实现模式

1. **Sequential Workflow Orchestration** — 严格顺序的多步骤
2. **Multi-MCP Coordination** — 跨服务编排
3. **Iterative Refinement** — 多轮迭代提升输出质量
4. **Context-aware Tool Selection** — 同目标按上下文选工具
5. **Domain-specific Intelligence** — 嵌入领域专长（合规、风控等）

## 与 MCP 的关系

> MCP 提供"专业厨房"——工具、原料、设备。
> Skill 提供"菜谱"——一步步如何创造价值。

| 维度 | MCP | Skill |
|------|-----|-------|
| 角色 | 连接性 | 知识层 |
| 回答的问题 | Claude 能做什么 | Claude 应如何做 |
| 提供 | 实时数据访问、工具调用 | 工作流、最佳实践 |

详见 [[concepts/MCP]]。

## 测试三件套

1. **Triggering tests** — 该触发的触发，不该触发的不触发
2. **Functional tests** — 输出正确、API 成功、错误处理生效
3. **Performance comparison** — 对比无 Skill baseline 的 token / tool calls / 错误率

## 迭代信号

| 现象 | 处理 |
|------|------|
| 触发不足 | 描述加细节与触发短语 |
| 过度触发 | 加 `Do NOT use for ...` 负向触发 |
| 指令未被遵守 | 缩短/前置关键指令；改用脚本做确定性校验 |
| 上下文过大变慢 | SKILL.md 压到 5000 词内，详情下沉到 `references/` |

## 在本知识库中的应用

- 本仓库本身就是一个"由 LLM 维护可复利知识层"的实例（参见 [[concepts/LLM Wiki模式]]）
- 系统已在用 skill-creator、obsidian-cli、pdf 等多个 Skill 维护 vault

## 主要来源

- [[sources/Building_Skills_for_Claude_Guide]]

## 关联

- [[entities/Anthropic]]
- [[concepts/Progressive_Disclosure]]
- [[concepts/MCP]]
- [[concepts/AI_Agent]]
- [[concepts/Meta_Prompting]]

---

*概念页基于 Anthropic 官方《Building Skills for Claude》指南创建*
