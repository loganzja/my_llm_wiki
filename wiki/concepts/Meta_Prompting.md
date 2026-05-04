---
type: concept
tags: ["提示工程", "LLM", "结构化提示", "范畴论", "清华大学"]
summary: "基于范畴论的结构化提示范式，强调语法和结构而非内容细节，可递归应用于提示生成"
sources: ["raw/大模型/meta-prompting-for-ai-systems.pdf"]
updated: "2026-04-12"
---

# Meta Prompting

## 定义

**Meta Prompting (MP)** 是一种提示技术，强调问题的结构和语法方面，通过优先考虑整体格式和模式而非具体的内容细节来与大型语言模型交互。

## 核心思想

> "A Meta Prompt is an example-agnostic structured prompt designed to capture the reasoning structure of a specific category of tasks."

- **关注"如何做"** (程序方面) 而非 **"做什么"** (内容细节)
- 提供问题解决的一般方法框架
- 让LLM根据需要填充任务特定细节

## 理论基础

### 范畴论基础

Meta Prompting基于**范畴论**建立数学基础：

**核心映射**:
```
函子 F: 任务范畴(T) → 提示范畴(P)
```

- **任务范畴 (T)**: 对象是各种任务
- **提示范畴 (P)**: 对象是各种提示
- **函子**: 保持范畴结构的映射

### 与Few-Shot对比

| 特性 | Few-Shot | Meta Prompting |
|------|----------|----------------|
| 示例依赖 | 需要具体示例 | 示例无关 |
| 关注点 | 内容细节 | 结构和语法 |
| 泛化能力 | 受限于示例 | 更好的泛化 |
| Token效率 | 需要大量示例token | 更高效 |
| 推理结构 | 隐式 | 显式结构化 |

## 实际应用

### 数学问题求解

**结构化Meta Prompt (JSON)**:
```json
{
  "Problem": "[question]",
  "Solution": {
    "Step 1": "Begin with 'Let's think step by step.'",
    "Step 2": "Follow with reasoning steps",
    "Step 3": "End with LaTeX-formatted answer"
  },
  "FinalAnswer": "[answer]"
}
```

**结构化Meta Prompt (Markdown)**:
```markdown
Problem: [question]

Solution Structure:
1. Begin with "Let's think step by step."
2. Follow with clear reasoning steps
3. End with LaTeX-formatted answer
4. State "The answer is [final answer]."
```

## 递归Meta Prompting (RMP)

### 定义

**Recursive Meta Prompting (RMP)**: 将Meta Prompting应用于提示任务本身，以递归方式自生成优化提示。

**类比**: 类似编程语言中的**元编程 (Metaprogramming)**

### 能力

- LLM自主生成和优化提示
- 自引用能力
- 模型自主性和适应性提升

## 实验成果

| 基准 | 模型 | 结果 |
|------|------|------|
| MATH | Qwen-72B + MP | 46.3% (超过GPT-4初版) |
| GSM8K | Qwen-72B + MP | 83.5% |
| Game of 24 | GPT-4 + MP | 100% |

**关键突破**: Qwen-72B基础模型使用Meta Prompting（无额外微调）在MATH上超过微调模型。

## 优势

1. **结构化推理**: 显式推理结构，类似System 2思维
2. **示例无关**: 不需要大量示例
3. **Token效率**: 更高效的token使用
4. **递归能力**: 可以自我改进
5. **理论支撑**: 基于范畴论的数学基础

## 与相关工作关系

### Chain-of-Thought (CoT)

- CoT: 引导表达中间推理步骤
- MP: 更进一步，强调结构和语法

### Tree-of-Thought (ToT)

- ToT: 探索多个推理路径
- MP: 关注任务与提示的结构映射

## 局限

1. 需要精心设计Meta Prompt结构
2. 对简单任务可能过度复杂
3. 结构设计的自动化程度待提高

## 相关实体

- [[entities/姚期智]] - 图灵奖得主，论文通讯作者
- [[entities/清华大学IIIS]] - 研究机构

## 相关来源

- [[sources/Meta_Prompting_for_AI_Systems|Meta Prompting for AI Systems]]

---

*概念页基于清华大学Meta Prompting论文创建*
