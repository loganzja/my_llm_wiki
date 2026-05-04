---
type: concept
tags: ["cost-control", "llm", "optimization", "models"]
summary: "成本优化的核心策略，主模型不可用时自动降级到更便宜的模型"
sources: ["raw/OpenClaw橙皮书_extracted.txt"]
updated: 2026-04-12
---

# Fallback 链

## 定义

**Fallback 链** 是一种成本优化策略：

> 当主模型不可用时，自动降级到更便宜的模型。

在 [[OpenClaw]] 中，这是控制 API 成本的核心机制。

## 原理

```
主模型 (高价) → 备选1 (中价) → 备选2 (低价) → 本地模型 (免费)
     ↓               ↓               ↓              ↓
  复杂任务       一般任务       简单任务       心跳/定时任务
```

当主模型：
- **限速**时 → 自动切换到备选模型
- **不可用时** → 继续降级
- **成本过高** → 主动利用降级控制成本

## 配置示例

### OpenClaw 配置

```json
{
  "agents": {
    "defaults": {
      "model": {
        "primary": "anthropic/claude-sonnet-4-6",
        "fallbacks": [
          "anthropic/claude-haiku-4-5",
          "deepseek/deepseek-chat"
        ]
      }
    }
  }
}
```

### 成本对比

| 策略 | 主力模型 | 输入价格/百万 token | 相对成本 |
|------|----------|---------------------|----------|
| 全用 Claude Sonnet | Claude Sonnet 4.6 | $3.00 | 100%（基准） |
| Sonnet + Haiku Fallback | Sonnet → Haiku | $3.00 / $1.00 | 约 50-60% |
| 三级 Fallback | Sonnet → Haiku → DeepSeek | $3.00 / $1.00 / $0.14 | 约 5-20% |
| 纯 DeepSeek | DeepSeek-V3 | $0.14 | 约 5% |
| 本地 Ollama | Qwen3-Coder 等 | $0 | 0% |

从 Claude Sonnet 切换到「Sonnet → Haiku → DeepSeek」三级 Fallback 链，可以降低 **80-95%** 的 API 成本。

## 推荐方案

### 方案一：极致省钱（月均 < $5）

```json
{
  "primary": "deepseek/deepseek-chat",
  "fallbacks": [
    "zai/glm-4.5-flash"
  ]
}
```

- 主力：DeepSeek-V3.2（$0.14/$0.28）
- 备选：GLM-4.5-Flash（免费）
- 适合：个人开发者、学习探索

### 方案二：国产性价比（月均 $5-15）

```json
{
  "primary": "zai/glm-5",
  "fallbacks": [
    "deepseek/deepseek-chat",
    "zai/glm-4.5-flash"
  ]
}
```

- 主力：GLM-5（$0.80/$2.56）
- 备选：DeepSeek-V3.2（$0.14/$0.28）
- 免费：GLM-4.5-Flash
- 适合：国内用户，追求中文体验和稳定性

### 方案三：国际平衡（月均 $10-30）

```json
{
  "primary": "anthropic/claude-sonnet-4-6",
  "fallbacks": [
    "anthropic/claude-haiku-4-5"
  ]
}
```

- 主力：Claude Sonnet 4.6（$3.00/$15.00）
- 轻量：Claude Haiku 4.5 或 Gemini Flash
- 复杂任务：Claude Opus 4.6（按需升级）
- 适合：追求 Agent 效果最优、预算充足

### 方案四：混合最优（推荐）

```json
{
  "primary": "anthropic/claude-sonnet-4-6",
  "fallbacks": [
    "anthropic/claude-haiku-4-5",
    "deepseek/deepseek-chat"
  ]
}
```

- 复杂任务：Claude Sonnet 4.6
- 日常对话：DeepSeek-V3.2
- 心跳/定时：Gemini Flash 或本地 Ollama
- 适合：大多数用户的最佳选择

## 使用技巧

### 1. 设置预算上限

```json
{
  "agents": {
    "defaults": {
      "budget": {
        "maxTokensPerDay": 500000,
        "maxCostPerDay": 5.00
      }
    }
  }
}
```

### 2. 不同任务走不同模型

- 简单问答 → DeepSeek-V3（$0.14/M）
- 复杂推理 → Claude Sonnet（$3.00/M）
- 心跳/定时 → Gemini Flash 或 Ollama（免费）

### 3. 利用免费模型

| 模型 | 价格 | 适用场景 |
|------|------|----------|
| GLM-4.5-Flash | 免费 | 轻量任务、心跳 |
| ERNIE Speed | 免费 | 轻量任务 |
| Gemini Flash | 免费额度 | 心跳、定时任务 |
| Ollama 本地 | 免费 | 隐私敏感、实验 |

## 注意事项

1. **DeepSeek 高峰期延迟**：建议搭配 Fallback 兜底
2. **免费模型能力有限**：复杂任务仍需主力模型
3. **定期评估成本**：根据实际使用情况调整策略

## 相关概念

- [[AI Agent]] - 使用 Fallback 链控制 Agent 成本
- [[成本控制]] - 更全面的成本优化策略

## 相关实体

- [[OpenClaw]] - 支持 Fallback 链的 AI Agent 平台
- [[DeepSeek]] - 性价比极高的国产模型
- [[智谱]] - 提供免费 Flash 系列的国产模型

## 来源

- [[sources/OpenClaw橙皮书|OpenClaw 橙皮书]] §27
