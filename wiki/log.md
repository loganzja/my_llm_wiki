---
type: log
tags: ["log", "operations"]
summary: "Wiki 操作日志，记录所有 Ingest/Query/Lint 操作"
updated: 2026-05-04
---

# Wiki 操作日志

按时间倒序记录所有对 wiki 的操作。

---

## [2026-05-04] ingest | raw/大模型/The-Complete-Guide-to-Building-Skill-for-Claude.pdf

**操作类型**: Ingest（导入新资料）

**来源**:
- `raw/大模型/The-Complete-Guide-to-Building-Skill-for-Claude.pdf` (Anthropic 官方《Building Skills for Claude》完全指南)

**操作内容**:
1. 使用 pdftotext (poppler) 提取 PDF 文本（约 32 页 / 1124 行）
2. 创建 [[sources/Building_Skills_for_Claude_Guide|Building Skills for Claude — 完全指南]] 来源摘要页
3. 提取并创建概念页：
   - [[concepts/Claude_Skill]] - Claude Skill 文件夹结构、SKILL.md / frontmatter 规范、5 种实现模式
   - [[concepts/Progressive_Disclosure]] - Skill 三级渐进披露机制
   - [[concepts/MCP]] - Model Context Protocol，与 Skill 的"厨房 vs 菜谱"分工
4. 更新实体页：
   - [[entities/Anthropic]] - 增补 MCP 与 Agent Skills 开放标准内容，加入新来源引用
5. 更新 [[wiki/index|内容索引]]：新增 1 个 source、3 个 concept；新增 #Skill #MCP tag

**影响页面**:
- `wiki/sources/Building_Skills_for_Claude_Guide.md` (新建)
- `wiki/concepts/Claude_Skill.md` (新建)
- `wiki/concepts/Progressive_Disclosure.md` (新建)
- `wiki/concepts/MCP.md` (新建)
- `wiki/entities/Anthropic.md` (更新)
- `wiki/index.md` (更新)
- `wiki/log.md` (更新)

**备注**: 与既有 [[entities/Anthropic]]、[[concepts/AI_Agent]]、[[concepts/Meta_Prompting]] 形成互链；在 Progressive_Disclosure 概念中与 [[concepts/RAG]] 做了"按需加载"思路对照。

---

## [2026-04-12] ingest | 3 PDF files (大模型/RAG/AI Agents)

**操作类型**: Ingest（导入新资料）

**来源**:
- `raw/大模型/2402.19473v6.pdf` (RAG for AIGC Survey)
- `raw/大模型/Building Effective AI Agents- Architecture Patterns and Implementation Frameworks.pdf`
- `raw/大模型/meta-prompting-for-ai-systems.pdf`

**操作内容**:
1. 使用 pdfplumber 提取 PDF 文本内容
2. 创建 [[sources/RAG_for_AIGC_Survey|RAG for AIGC综述]] 来源摘要页
3. 创建 [[sources/Building_Effective_AI_Agents_Anthropic|Anthropic AI Agent指南]] 来源摘要页
4. 创建 [[sources/Meta_Prompting_for_AI_Systems|Meta Prompting论文]] 来源摘要页
5. 提取并创建实体页：
   - [[entities/Anthropic]] - AI安全公司，Claude开发者
   - [[entities/北京大学DAIR实验室]] - RAG综述研究机构
   - [[entities/姚期智]] - 图灵奖得主，Meta Prompting论文通讯作者
   - [[entities/Coinbase]] - AI Agent应用案例
6. 提取并创建概念页：
   - [[concepts/RAG]] - 检索增强生成
   - [[concepts/Meta_Prompting]] - 基于范畴论的结构化提示范式
   - [[concepts/AI_Agent]] - 自主推理使用工具的AI系统
   - [[concepts/范畴论]] - Meta Prompting的数学基础
7. 更新 [[wiki/index|内容索引]]

**影响页面**:
- `wiki/sources/RAG_for_AIGC_Survey.md` (新建)
- `wiki/sources/Building_Effective_AI_Agents_Anthropic.md` (新建)
- `wiki/sources/Meta_Prompting_for_AI_Systems.md` (新建)
- `wiki/entities/Anthropic.md` (新建)
- `wiki/entities/北京大学DAIR实验室.md` (新建)
- `wiki/entities/姚期智.md` (新建)
- `wiki/entities/Coinbase.md` (新建)
- `wiki/concepts/RAG.md` (新建)
- `wiki/concepts/Meta_Prompting.md` (新建)
- `wiki/concepts/AI_Agent.md` (新建)
- `wiki/concepts/范畴论.md` (新建)
- `wiki/index.md` (更新)
- `wiki/log.md` (更新)

---

## [2026-04-12] ingest | 3 PDF files (财富增长/身体健康)

**操作类型**: Ingest（导入新资料）

**来源**:
- `raw/财富增长/如何看待2025年的股市、债市和楼市.pdf`
- `raw/财富增长/老王_2026展望.pdf`
- `raw/身体健康/训练宝典.pdf`

**操作内容**:
1. 使用 pdfplumber 提取 PDF 文本内容
2. 创建 [[sources/老王_2025年股市债市楼市展望|老王2025年展望]] 来源摘要页
3. 创建 [[sources/老王_2026年展望与应对|老王2026年展望]] 来源摘要页
4. 创建 [[sources/萧山男性能力提升训练宝典|萧山训练宝典]] 来源摘要页
5. 提取并创建实体页：
   - [[entities/老王]] - 投资分析师，老王私享会主讲人
   - [[entities/萧山]] - 男性能力提升训练指导师
6. 提取并创建概念页：
   - [[concepts/超常规逆周期调节]] - 2025-2026宏观经济政策主基调
   - [[concepts/存款搬家]] - 居民储蓄向权益市场转移
   - [[concepts/资产配置]] - 跨资产类别投资组合构建
   - [[concepts/射精阈值]] - 控制射精的关键指标
   - [[concepts/PC肌]] - 控制勃起和射精的核心肌肉
   - [[concepts/性行为重建]] - 纠正错误反射机制的训练方法
   - [[concepts/心理脱敏]] - 降低心理敏感度的训练方法
7. 更新 [[wiki/index|内容索引]]

**影响页面**:
- `wiki/sources/老王_2025年股市债市楼市展望.md` (新建)
- `wiki/sources/老王_2026年展望与应对.md` (新建)
- `wiki/sources/萧山男性能力提升训练宝典.md` (新建)
- `wiki/entities/老王.md` (新建)
- `wiki/entities/萧山.md` (新建)
- `wiki/concepts/超常规逆周期调节.md` (新建)
- `wiki/concepts/存款搬家.md` (新建)
- `wiki/concepts/资产配置.md` (新建)
- `wiki/concepts/射精阈值.md` (新建)
- `wiki/concepts/PC肌.md` (新建)
- `wiki/concepts/性行为重建.md` (新建)
- `wiki/concepts/心理脱敏.md` (新建)
- `wiki/index.md` (更新)
- `wiki/log.md` (更新)

---

## [2026-04-12] ingest | raw/OpenClaw橙皮书_extracted.txt

**操作类型**: Ingest（导入新资料）

**来源**: `raw/OpenClaw橙皮书_extracted.txt`

**操作内容**:
1. 阅读原始资料，提炼核心要点
2. 创建 [[sources/OpenClaw橙皮书|来源摘要页]]
3. 提取并创建实体页：
   - [[entities/OpenClaw]] - 开源 AI Agent 平台
   - [[entities/Peter Steinberger]] - 创始人
   - [[entities/花叔]] - 橙皮书作者
4. 提取并创建概念页：
   - [[concepts/AI Agent]] - 能自主执行任务的智能体
   - [[concepts/LLM Wiki模式]] - 让 LLM 维护可复利知识层
   - [[concepts/Fallback链]] - 成本优化的模型降级策略
5. 更新 [[wiki/index|内容索引]]

**影响页面**:
- `wiki/sources/OpenClaw橙皮书.md` (新建)
- `wiki/entities/OpenClaw.md` (新建)
- `wiki/entities/Peter Steinberger.md` (新建)
- `wiki/entities/花叔.md` (新建)
- `wiki/concepts/AI Agent.md` (新建)
- `wiki/concepts/LLM Wiki模式.md` (新建)
- `wiki/concepts/Fallback链.md` (新建)
- `wiki/index.md` (更新)
- `wiki/log.md` (更新)

**备注**: 初始化 wiki 知识层，建立基础页面结构和链接关系。

---

*日志格式参考 TheSchema §3 工作流规范*
