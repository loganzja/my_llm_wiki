---
type: source
tags: ["Claude", "Skill", "Anthropic", "AI_Agents", "MCP", "提示工程"]
summary: "Anthropic 官方《构建 Claude Skill 完全指南》：覆盖 Skill 的基础概念、设计原则、测试与分发的端到端方法论"
sources: ["raw/大模型/The-Complete-Guide-to-Building-Skill-for-Claude.pdf"]
updated: "2026-05-04"
---

# Building Skills for Claude — 完全指南

## 来源信息

- **标题**：The Complete Guide to Building Skills for Claude
- **作者/发布方**：Anthropic 官方
- **版式**：6 章 + 3 个 Reference 附录，共约 32 页
- **原始文件**：[[raw/大模型/The-Complete-Guide-to-Building-Skill-for-Claude.pdf]]

> [!info] 一句话定位
> 教 Claude 一次，每次都受益。Skill 是一组打包成文件夹的指令，把可重复工作流、领域知识、最佳实践沉淀为 Claude 能自动加载的能力。

---

## 核心要点（5 条速记）

1. **Skill = 一个文件夹**：必须包含 `SKILL.md`（YAML frontmatter + Markdown 正文），可选 `scripts/`、`references/`、`assets/`。
2. **三级渐进披露 (Progressive Disclosure)**：frontmatter 永远在系统提示中 → 命中时加载 SKILL.md 正文 → 按需打开链接文件。最大化能力，最小化 token。
3. **`description` 字段是关键**：必须同时写清「做什么 + 何时使用 + 触发短语」。这一字段决定 Skill 是否被自动激活。
4. **Skill 与 MCP 互补**：MCP 提供"专业厨房"（连接器/工具访问），Skill 提供"菜谱"（如何用好这些工具的工作流）。
5. **5 种常见模式**：顺序工作流编排、多 MCP 协调、迭代精修、上下文感知工具选择、领域特定智能。

---

## 章节脉络

### Chapter 1 · Fundamentals（基础）

- **Skill 文件夹结构**：`SKILL.md`（必需）+ `scripts/` + `references/` + `assets/`
- **三大设计原则**：
  - **Progressive Disclosure**（渐进披露）— 见 [[concepts/Progressive_Disclosure]]
  - **Composability**（可组合）— 多个 Skill 同时加载也不冲突
  - **Portability**（可移植）— Claude.ai / Claude Code / API 行为一致
- **Skill + MCP 模型**：MCP = 连接器（Claude 能做什么），Skill = 知识层（Claude 应如何做）

### Chapter 2 · Planning and Design（规划与设计）

- **从用例出发**：开工前确定 2-3 个具体用例，明确触发词、步骤、产出
- **三类常见用例分类**：
  1. **Document & Asset Creation** — 文档/PPT/前端设计等高质量产出（如 frontend-design、docx、pptx）
  2. **Workflow Automation** — 多步骤标准化流程（如 skill-creator）
  3. **MCP Enhancement** — 在 MCP 之上叠加工作流指引（如 sentry-code-review）
- **成功指标**：
  - 量化：触发率 ≥ 90%，完成所需 tool calls 下降，API 失败率 0
  - 定性：用户无需追问下一步、多次执行结果一致

### Chapter 3 · Technical Requirements（技术要求）

- **目录命名**：`kebab-case`（不允许空格、下划线、大写）
- **`SKILL.md`** 必须是这一精确大小写
- **不要在 Skill 内放 `README.md`**（仓库级 README 仅给人看）
- **YAML frontmatter 关键字段**：

```yaml
---
name: your-skill-name              # kebab-case
description: 做什么 + 何时使用 + 触发短语 (≤ 1024 字符)
license: MIT                        # 可选
compatibility: ...                  # 可选，1-500 字符
metadata:                           # 可选，自定义 KV
  author: ...
  version: 1.0.0
  mcp-server: ...
allowed-tools: "Bash(python:*) WebFetch"  # 可选，限制工具
---
```

- **安全限制**：frontmatter 不允许 XML `< >`（防注入）；不允许 `claude` / `anthropic` 前缀的 Skill 名

### Chapter 4 · 写作建议

- 描述（description）写法对照：
  - ✅ 具体、可操作、含触发短语 + 价值主张
  - ❌ 太宽泛（"Helps with projects"）、技术堆砌、缺触发词
- SKILL.md 内容结构推荐：Instructions → Step-by-step → Examples → Troubleshooting
- 错误处理示例必备；引用 `references/` 子文档；保持 SKILL.md 在 5000 词以内

### Chapter 5 · Testing and Iteration（测试与迭代）

- **三类测试**：
  1. **Triggering tests** — 该触发的触发，不该触发的不触发
  2. **Functional tests** — 输出正确、API 调用成功、错误处理生效
  3. **Performance comparison** — 与无 Skill baseline 对比 token、tool calls、错误率
- **迭代信号**：
  - 触发不足 → 描述加细节、加关键词
  - 触发过度 → 加负向触发、缩范围
  - 指令未被遵守 → 缩短/前置/换更明确的措辞，必要时改为脚本

### Chapter 6 · Distribution and Sharing（分发）

- 当前（2026 年 1 月）个人安装路径：下载文件夹 → 打包 → Claude.ai Settings > Capabilities > Skills 上传，或放入 Claude Code skills 目录
- **组织级**：管理员可全 workspace 分发（2025 年 12 月 18 日上线）
- **API 路径**：`/v1/skills` + Messages API `container.skills` 参数；需要 Code Execution Tool beta
- **开放标准**：Anthropic 已把 Agent Skills 发布为开放标准，类似 MCP，跨平台可移植

### Chapter 5 · Patterns（5 种范式）

| 编号 | 模式 | 适用场景 |
|------|------|----------|
| 1 | Sequential Workflow Orchestration | 多步骤需固定顺序 |
| 2 | Multi-MCP Coordination | 跨多个服务的工作流 |
| 3 | Iterative Refinement | 输出质量靠多次迭代提升 |
| 4 | Context-aware Tool Selection | 同一目标、按场景选工具 |
| 5 | Domain-specific Intelligence | 在工具之上叠加领域专长（合规、风控等） |

### Troubleshooting 常见问题速查

- **上传失败 "Could not find SKILL.md"** → 文件名大小写不对
- **Invalid frontmatter** → 缺 `---` 分隔符 / 引号未闭合 / 名字不是 kebab-case
- **不触发** → 描述太宽泛或缺触发短语，可问 Claude "When would you use the [skill name] skill?" 调试
- **过度触发** → 加 "Do NOT use for ..." 负向触发
- **指令不被遵守** → 把关键校验改为脚本（确定性 > 自然语言解释）
- **大上下文降速** → SKILL.md 控制在 5000 词内，详情下沉到 `references/`

---

## 关键引文

> "This metadata...provides just enough information for Claude to know when each skill should be used without loading all of it into context."
> — Anthropic Engineering Blog（关于 frontmatter 的渐进披露）

> "MCP provides the professional kitchen: access to tools, ingredients, and equipment. Skills provide the recipes: step-by-step instructions on how to create something valuable."

> "The most effective skill creators iterate on a single challenging task until Claude succeeds, then extract the winning approach into a skill."

---

## 关联实体 / 概念

- 实体：[[entities/Anthropic]]
- 概念：
  - [[concepts/Claude_Skill]] — Skill 是什么、目录结构、SKILL.md 规范
  - [[concepts/Progressive_Disclosure]] — 三级渐进披露
  - [[concepts/MCP]] — Model Context Protocol（厨房 vs 菜谱比喻）
  - [[concepts/AI_Agent]] — AI Agent 是 Skill 的应用上下文
  - [[concepts/Meta_Prompting]] — Skill 与 Meta Prompting 都是把"如何使用 LLM"的知识结构化

## 资源链接（来自 Reference 附录）

- 官方：Best Practices Guide / Skills Documentation / API Reference / MCP Documentation
- 仓库：`anthropics/skills`（含示例 Skill）
- 工具：`skill-creator` Skill — 用自然语言生成新 Skill 框架，亦可做 review

---

*摘要页基于 PDF 全文（约 32 页）提炼，2026-05-04 创建*
