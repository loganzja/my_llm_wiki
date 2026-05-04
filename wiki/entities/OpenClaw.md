---
type: entity
tags: ["ai-agent", "开源项目", "nodejs", "typescript"]
summary: "开源、自托管的 AI Agent 系统，GitHub Stars 28万+，全球第一软件项目"
sources: ["raw/OpenClaw橙皮书_extracted.txt"]
updated: 2026-04-12
---

# OpenClaw

## 基本信息

| 属性 | 内容 |
|------|------|
| **全称** | OpenClaw |
| **曾用名** | ClawdBot → Moltbot → OpenClaw |
| **类型** | 开源 AI Agent 平台 |
| **开发语言** | TypeScript（约 43 万行） |
| **开源协议** | MIT License |
| **吉祥物** | 龙虾 |

## 核心定位

> 一个**开源的「个人 AI 操作系统」**，你可以在自己的服务器上运行它，通过任何即时通讯工具跟它交互，让它帮你处理生活和工作中的各种任务。

### 与 ChatGPT 的核心区别

| 维度 | ChatGPT | OpenClaw |
|------|---------|----------|
| 交互模式 | 你问它答 | 自主执行任务 |
| 运行环境 | 网页/App | 自托管服务器，接入 20+ 消息平台 |
| 可扩展性 | GPTs 商店 | ClawHub 技能市场（13,729 个 Skills） |
| 数据控制 | 数据在 OpenAI | 完全本地，你拥有所有数据 |
| 模型选择 | 仅 GPT 系列 | Claude/GPT/DeepSeek/Gemini/Ollama |
| 开源 | 否 | MIT License，完全开源 |

## 核心数据

截至 2026-03-11：

| 指标 | 数值 |
|------|------|
| GitHub Stars | 280,000+ |
| Forks | 53,232+ |
| 贡献者 | 1,075+ |
| ClawHub Skills | 13,700+ |
| 内置 Skills | 55 个 |
| 支持消息渠道 | 20+ |

## 技术架构

### 三层架构

| 层级 | 职责 |
|------|------|
| **Gateway** | 中央控制平面，维护 WebSocket 服务、管理 Session、调度 Agent |
| **Node** | 设备端执行节点，负责本地操作（摄像头、录屏、系统命令等） |
| **Channel** | 消息渠道接入层，连接 20+ 即时通讯平台 |

### 四层记忆系统

| 层级 | 存储位置 | 生命周期 | 说明 |
|------|----------|----------|------|
| SOUL | SOUL.md | 永久不可变 | Agent 的人格、价值观、核心身份定义 |
| TOOLS | Skills + Extensions | 按需加载 | 当前可用的工具和技能列表 |
| USER | MEMORY.md + 向量数据库 | 持久化 | 关于用户的偏好、决策、历史事实 |
| Session | 内存 + sessions.json | 会话级 | 当前对话的实时上下文 |

## 支持的模型提供商

- [[Anthropic]] - Claude 系列（Agent 任务效果最佳）
- [[OpenAI]] - GPT 系列
- [[Google]] - Gemini 系列
- [[DeepSeek]] - DeepSeek-V3/R1（极致低价）
- [[智谱]] - GLM 系列（国产代码最强）
- [[Kimi]] - Kimi K2.5
- [[Ollama]] - 本地模型（免费）

## 主要版本

| 版本 | 发布时间 | 核心更新 |
|------|----------|----------|
| v2026.3.8 | 2026-03-09 | ACP 身份验证、本地备份工具、12+ 安全补丁 |
| v2026.3.7 | 2026-03-07 | Context Engine 插件化、GPT-5.4 原生支持、分布式频道绑定 |
| v2026.3.2 | 2026-03-03 | 超越 React，登顶 GitHub 第一 |

## 安全事件

| 事件 | 时间 | 影响 |
|------|------|------|
| [[CVE-2026-25253]] | 2026-02 | RCE 漏洞，CVSS 8.8/10 |
| [[ClawHavoc]] | 2026-02 | 供应链攻击，约 20% Skills 恶意 |
| 谷歌封号 | 2026-02 | 大规模封禁 OpenClaw 用户的 Google 账号 |

## 相关实体

- [[Peter Steinberger]] - 创始人
- [[OpenAI]] - Peter 已加入
- [[ClawHub]] - 官方技能市场
- [[Moltbook]] - AI Agent 的社交网络

## 相关概念

- [[AI Agent]]
- [[Skills]]
- [[Fallback链]]

## 来源

- [[sources/OpenClaw橙皮书|OpenClaw 橙皮书]]
