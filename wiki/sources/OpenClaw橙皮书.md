---
type: source
tags: ["openclaw", "ai-agent", "开源项目", "花叔"]
summary: "OpenClaw官方文档的中文版，涵盖架构原理、部署方案、渠道接入、Skills系统、模型配置、安全与成本的一站式参考手册"
sources: ["raw/OpenClaw橙皮书_extracted.txt"]
updated: 2026-04-12
---

# OpenClaw 橙皮书

## 来源信息

| 项目 | 内容 |
|------|------|
| **标题** | OpenClaw 橙皮书 (OpenClaw Orange Paper) |
| **作者** | 花叔 |
| **版本** | v1.1.0 |
| **发布时间** | 2026-03-11 |
| **配套资源** | B站「OpenClaw从0到1」视频教程 |

> 信息来源：OpenClaw 官方文档、GitHub 仓库、社区调研

---

## 核心要点

### 1. OpenClaw 是什么

一个**开源、自托管的 AI Agent 系统**，让 AI 从「聊天工具」变成「能自主执行任务的数字员工」。

- **核心区别**：ChatGPT 是「顾问」，OpenClaw 是「员工」
- **数据控制**：完全本地，你拥有所有数据
- **模型选择**：Claude / GPT / DeepSeek / Gemini / Ollama 本地模型
- **开源协议**：MIT License

### 2. 核心数据快照（截至 2026-03-11）

| 指标 | 数据 |
|------|------|
| GitHub Stars | 280,000+（全球软件项目第一，已超越 React） |
| Forks | 53,232+ |
| 贡献者 | 1,075+ |
| ClawHub Skills | 13,700+ |
| 内置 Skills | 55 个 |
| 支持消息渠道 | 20+（WhatsApp/Telegram/Discord/飞书/钉钉等） |

### 3. 发展简史

| 时间 | 事件 |
|------|------|
| 2025-11 | [[Peter Steinberger]] 发布 ClawdBot（周末项目） |
| 2026-01 中旬 | 72 小时内获得 6 万 Stars |
| 2026-01-27 | Anthropic 商标警告，改名 Moltbot |
| 2026-01-30 | 再次改名 [[OpenClaw]]，强调开源属性 |
| 2026-02 初 | [[CVE-2026-25253]] RCE 漏洞、[[ClawHavoc]] 供应链攻击 |
| 2026-02-14 | Peter 宣布加入 OpenAI，项目移交开源基金会 |
| 2026-03-03 | 超越 React，登顶 GitHub 全球第一软件项目 |
| 2026-03-09 | v2026.3.8 安全加固版发布 |

### 4. 技术架构

**三层架构**：Gateway · Node · Channel

| 层级 | 职责 | 关键细节 |
|------|------|----------|
| Gateway | 中央控制平面 | 维护 WebSocket 服务、管理 Session、调度 Agent |
| Node | 设备端执行节点 | camera、screen recording、system.run 等 |
| Channel | 消息渠道接入层 | WhatsApp、Telegram、Discord、飞书、钉钉等 |

**四层记忆系统**：SOUL（不可变内核）→ TOOLS → USER → Session

### 5. 模型提供商对比

| 提供商 | 代表模型 | 输入价格/1M | 推荐场景 |
|--------|----------|-------------|----------|
| Anthropic | Claude Sonnet 4.6 | $3.00 | Agent 任务效果最佳 |
| OpenAI | GPT-5.4 | $2.50 | 通用能力强 |
| Google | Gemini 3 Pro | $2.00 | 多模态、超长上下文 |
| DeepSeek | DeepSeek-V3.2.2 | $0.14 | 极致低价、代码任务 |
| 智谱 | GLM-5 | $0.80 | 国产最强代码能力 |

### 6. 安全警告

- **CVE-2026-25253**：RCE 漏洞（CVSS 8.8/10），务必升级到 v2026.3.2+
- **ClawHavoc**：供应链攻击，约 20% Skills 被确认为恶意
- **30,000+ 未认证暴露实例**：请确保 Gateway 绑定 localhost 并配置认证

### 7. 成本控制建议

| 策略 | 主力模型 | 相对成本 |
|------|----------|----------|
| 全用 Claude Sonnet | Claude Sonnet 4.6 | 100% |
| Sonnet + Haiku Fallback | Sonnet → Haiku | 50-60% |
| 三级 Fallback | Sonnet → Haiku → DeepSeek | 5-20% |
| 纯 DeepSeek | DeepSeek-V3 | 约 5% |
| 本地 Ollama | Qwen3-Coder 等 | 0% |

---

## 关联页面

### 实体页
- [[entities/OpenClaw|OpenClaw]] - 开源 AI Agent 平台
- [[entities/Peter Steinberger|Peter Steinberger]] - 创始人
- [[entities/花叔|花叔]] - 橙皮书作者

### 概念页
- [[concepts/AI Agent|AI Agent]] - 能自主执行任务的智能体
- [[concepts/LLM Wiki模式|LLM Wiki模式]] - 让 LLM 维护可复利知识层
- [[concepts/Fallback链|Fallback链]] - 成本优化的模型降级策略

### 相关来源
- [[README|项目 README]] - 项目整体介绍

---

## 关键引文

> "ChatGPT 是『顾问』，OpenClaw 是『员工』。"

> "这全是 vibe code。Prompt injection 没有被解决。存在绝对风险。" —— Peter Steinberger

> "我的前提是 MCP 是垃圾，不能 scale。你知道什么能 scale？CLI。Unix。" —— Peter Steinberger

> "I'm a builder at heart... What I want is to change the world, not build a large company." —— Peter Steinberger
