---
type: entity
tags: ["AI", "公司", "Claude", "AI_Agents", "安全AI", "Skill", "MCP"]
summary: "AI安全公司，Claude大模型开发者，AI Agent架构模式的领导者，主导 MCP 与 Agent Skills 开放标准"
sources:
  - "raw/大模型/Building Effective AI Agents- Architecture Patterns and Implementation Frameworks.pdf"
  - "raw/大模型/The-Complete-Guide-to-Building-Skill-for-Claude.pdf"
updated: "2026-05-04"
---

# Anthropic

## 基本信息

- **类型**: AI安全研究公司
- **总部**: 美国旧金山
- **核心产品**: Claude系列大语言模型
- **定位**: AI安全与对齐研究

## 核心产品

### Claude模型系列

| 模型 | 定位 | 特点 |
|------|------|------|
| **Claude Opus** | 高端推理 | 复杂分析、多步推理 |
| **Claude Sonnet** | 平衡性能 | 大多数场景最佳选择 |
| **Claude Haiku** | 快速响应 | 高吞吐量、低成本 |

## 技术贡献

### AI Agent架构

Anthropic在AI Agent领域的贡献：

1. **架构模式定义**
   - 单代理模式 (Single Agent)
   - 多代理系统 (Multi-Agent)
   - 混合架构 (Hybrid)

2. **企业实施框架**
   - 从简单到复杂的演进策略
   - 模型选择决策框架
   - 可观测性最佳实践

3. **真实案例研究**
   - Coinbase客服系统
   - Intercom Fin AI Agent
   - Thomson Reuters CoCounsel

### 安全与对齐

- Constitutional AI
- RLHF (人类反馈强化学习)
- AI安全研究

### 开放协议与生态

- **MCP（Model Context Protocol）** — 把 LLM 与外部工具/服务标准化对接的开放协议，已被生态广泛采用。详见 [[concepts/MCP]]
- **Agent Skills** — 把工作流/最佳实践打包为可复用 Skill 的开放标准（2025 年发布，2025 年 12 月 18 日上线 workspace 级分发）。详见 [[concepts/Claude_Skill]]

## 企业应用案例

| 客户 | 应用 | 效果 |
|------|------|------|
| Coinbase | 客服系统 | 99.99%可用性，每小时数千消息 |
| Intercom | Fin AI Agent | 86%解决率 |
| Thomson Reuters | CoCounsel | 效率提升50%+ |
| Tines | 工作流自动化 | 100倍时间价值提升 |

## 主要来源

- [[sources/Building_Effective_AI_Agents_Anthropic|Building Effective AI Agents]]
- [[sources/Building_Skills_for_Claude_Guide|The Complete Guide to Building Skills for Claude]]

## 相关概念

- [[concepts/AI_Agent]] - AI代理
- [[concepts/Claude]] - Claude模型
- [[concepts/Constitutional_AI]] - 宪法AI
- [[concepts/Claude_Skill]] - Claude Skill 能力封装
- [[concepts/Progressive_Disclosure]] - Skill 三级渐进披露
- [[concepts/MCP]] - Model Context Protocol

---

*实体页基于Anthropic官方文档创建*
