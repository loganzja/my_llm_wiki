# Claude Code CLI 完整命令参考手册

> 数据来源：[官方文档 code.claude.com/docs](https://code.claude.com/docs/en/cli-reference)  
> 更新日期：2026年5月  
> 适用版本：Claude Code v2.1+

---

## 目录

1. [安装方式](https://claude.ai/chat/b644e1e9-d64b-4a7d-b968-c05f9b3b41d8#%E5%AE%89%E8%A3%85%E6%96%B9%E5%BC%8F)
2. [CLI 基础命令](https://claude.ai/chat/b644e1e9-d64b-4a7d-b968-c05f9b3b41d8#cli-%E5%9F%BA%E7%A1%80%E5%91%BD%E4%BB%A4)
3. [CLI 启动参数（Flags）](https://claude.ai/chat/b644e1e9-d64b-4a7d-b968-c05f9b3b41d8#cli-%E5%90%AF%E5%8A%A8%E5%8F%82%E6%95%B0flags)
4. [会话内斜杠命令（Slash Commands）](https://claude.ai/chat/b644e1e9-d64b-4a7d-b968-c05f9b3b41d8#%E4%BC%9A%E8%AF%9D%E5%86%85%E6%96%9C%E6%9D%A0%E5%91%BD%E4%BB%A4slash-commands)
5. [键盘快捷键](https://claude.ai/chat/b644e1e9-d64b-4a7d-b968-c05f9b3b41d8#%E9%94%AE%E7%9B%98%E5%BF%AB%E6%8D%B7%E9%94%AE)
6. [权限模式](https://claude.ai/chat/b644e1e9-d64b-4a7d-b968-c05f9b3b41d8#%E6%9D%83%E9%99%90%E6%A8%A1%E5%BC%8F)
7. [常用环境变量](https://claude.ai/chat/b644e1e9-d64b-4a7d-b968-c05f9b3b41d8#%E5%B8%B8%E7%94%A8%E7%8E%AF%E5%A2%83%E5%8F%98%E9%87%8F)
8. [模型选择指南](https://claude.ai/chat/b644e1e9-d64b-4a7d-b968-c05f9b3b41d8#%E6%A8%A1%E5%9E%8B%E9%80%89%E6%8B%A9%E6%8C%87%E5%8D%97)

---

## 安装方式

```bash
# 官方推荐：原生二进制（macOS / Linux / WSL）
curl -fsSL https://claude.ai/install.sh | bash

# Homebrew（macOS）
brew install --cask claude-code

# NPM（已废弃，建议迁移）
npm install -g @anthropic-ai/claude-code

# 验证安装
claude --version

# 更新到最新版本
claude update

# 安装指定版本
claude install stable
claude install 2.1.118
```

---

## CLI 基础命令

在终端中直接运行的顶层命令：

|命令|说明|示例|
|---|---|---|
|`claude`|启动交互式会话|`claude`|
|`claude "查询内容"`|携带初始提示启动会话|`claude "解释这个项目"`|
|`claude -p "查询内容"`|非交互模式，执行后退出|`claude -p "解释这个函数"`|
|`cat file \| claude -p "查询"`|处理管道输入内容|`cat logs.txt \| claude -p "解释日志"`|
|`claude -c`|继续当前目录最近的会话|`claude -c`|
|`claude -c -p "查询"`|以非交互模式继续会话|`claude -c -p "检查类型错误"`|
|`claude -r "<session>" "查询"`|按 ID 或名称恢复特定会话|`claude -r "auth-refactor" "完成这个 PR"`|
|`claude update`|更新到最新版本|`claude update`|
|`claude install [version]`|安装或重装原生二进制|`claude install stable`|

### 认证管理

|命令|说明|
|---|---|
|`claude auth login`|登录 Anthropic 账号，支持 `--email`、`--sso`、`--console` 参数|
|`claude auth logout`|退出登录|
|`claude auth status`|查看认证状态（JSON格式），`--text` 参数输出可读文本|

### 其他管理命令

|命令|说明|示例|
|---|---|---|
|`claude agents`|列出所有配置的子代理|`claude agents`|
|`claude auto-mode defaults`|打印内置自动模式分类规则（JSON）|`claude auto-mode defaults > rules.json`|
|`claude mcp`|配置 MCP 服务器|—|
|`claude plugin`|管理 Claude Code 插件（别名 `claude plugins`）|`claude plugin install code-review@claude-plugins-official`|
|`claude project purge [path]`|删除项目本地 Claude Code 状态数据|`claude project purge ~/work/repo --dry-run`|
|`claude remote-control`|启动远程控制服务器|`claude remote-control --name "My Project"`|
|`claude setup-token`|为 CI/脚本生成长期 OAuth Token|`claude setup-token`|
|`claude ultrareview [target]`|非交互式运行代码审查|`claude ultrareview 1234 --json`|

> 💡 **拼写容错**：输错子命令时 Claude Code 会提示最接近的正确命令。例如 `claude udpate` 会提示 `Did you mean claude update?`

---

## CLI 启动参数（Flags）

启动时通过命令行传入的参数（`claude --help` 不会列出所有参数，不在列表中不代表不存在）：

### 常用参数

|参数|说明|示例|
|---|---|---|
|`--add-dir`|添加额外工作目录（读写权限）|`claude --add-dir ../apps ../lib`|
|`--agent`|指定当前会话使用的 Agent|`claude --agent my-custom-agent`|
|`--continue`, `-c`|加载当前目录最近的会话|`claude --continue`|
|`--debug`|启用调试模式，支持分类过滤|`claude --debug "api,mcp"`|
|`--debug-file <path>`|将调试日志写入指定文件|`claude --debug-file /tmp/debug.log`|
|`--effort`|设置当前会话的推理努力等级（low/medium/high/xhigh/max）|`claude --effort high`|
|`--model`|指定使用的模型|`claude --model opus`|
|`--verbose`|显示工具调用详情|`claude --verbose`|

### 权限控制参数

|参数|说明|
|---|---|
|`--permission-mode`|设置权限模式（见权限模式章节）|
|`--allowedTools`|指定无需确认即可执行的工具|
|`--disallowedTools`|指定禁止使用的工具|
|`--dangerously-skip-permissions`|跳过所有权限确认（等同于 bypassPermissions 模式）|
|`--allow-dangerously-skip-permissions`|将 bypassPermissions 添加到模式循环，但不以此模式启动|

### 系统提示参数

|参数|说明|
|---|---|
|`--system-prompt`|替换默认系统提示（与 --system-prompt-file 互斥）|
|`--system-prompt-file`|从文件加载替换系统提示|
|`--append-system-prompt`|追加内容到默认系统提示末尾|
|`--append-system-prompt-file`|从文件加载追加内容|

### 非交互模式参数

|参数|说明|示例|
|---|---|---|
|`-p`, `--print`|非交互式执行查询，输出结果后退出|`claude -p "生成PR描述"`|
|`--output-format`|输出格式（text/json/stream-json）|`--output-format json`|
|`--max-turns`|限制最大对话轮数|`--max-turns 5`|
|`--no-confirm`|跳过权限确认（适合 CI 环境）|`claude --no-confirm`|
|`--fallback-model`|主模型过载时自动切换备用模型|`--fallback-model sonnet`|

### 其他参数

|参数|说明|
|---|---|
|`--bare`|精简模式：跳过自动发现 hooks/skills/plugins/MCP，启动更快|
|`--chrome`|启用 Chrome 浏览器集成|
|`--ide`|自动连接可用的 IDE|
|`--from-pr`|恢复与特定 PR 关联的会话|
|`--fork-session`|恢复会话时创建新 session ID|
|`--init`|会话前运行 Setup hooks（仅 print 模式）|
|`--init-only`|运行 Setup 和 SessionStart hooks 后退出|

---

## 会话内斜杠命令（Slash Commands）

在交互式 Claude Code 会话中，输入 `/` 开头的命令。输入 `/` 后继续输入字母可过滤命令列表。

标注 **[Skill]** 的命令是内置技能（Bundled Skill），行为由 Claude 根据提示执行。

### 上下文与会话管理

|命令|说明|
|---|---|
|`/clear`|清除会话历史，释放上下文（别名：`/reset`、`/new`）|
|`/compact [instructions]`|压缩会话内容，可指定保留要点（上下文超 80% 时使用）|
|`/context`|可视化当前上下文使用情况，显示优化建议|
|`/export [filename]`|导出当前对话为纯文本|
|`/resume [session]`|按 ID 或名称恢复会话，或打开会话选择器（别名：`/continue`）|
|`/branch [name]`|在当前节点创建会话分支（别名：`/fork`）|
|`/rename [name]`|重命名当前会话|
|`/rewind`|回退对话和/或代码到某个节点（别名：`/checkpoint`）|

### 模型与推理配置

|命令|说明|
|---|---|
|`/model [model]`|切换 AI 模型（支持左右方向键调整 effort 等级）|
|`/effort [low\|medium\|high\|max\|auto]`|设置模型推理努力等级|
|`/fast [on\|off]`|切换快速模式（Opus 4.6，速度约 2.5x，成本约 6x）|

### 权限与安全

|命令|说明|
|---|---|
|`/permissions`|管理工具权限规则（别名：`/allowed-tools`）|
|`/plan [description]`|进入 Plan 模式（只读规划，不执行代码修改）|
|`/sandbox`|切换沙箱模式（需平台支持）|
|`/security-review`|分析当前分支变更的安全漏洞|

### 代码与开发工具

|命令|说明|
|---|---|
|`/init`|初始化项目，生成 CLAUDE.md 指南文件|
|`/diff`|打开交互式差异查看器，显示未提交变更|
|`/copy [N]`|复制最后一条回复到剪贴板（`/copy 2` 复制倒数第二条）|
|`/autofix-pr [prompt]`|启动 Web 会话监控当前 PR，自动修复 CI 失败和 Review 意见|
|`/install-github-app`|为仓库配置 Claude GitHub Actions 集成|
|`/install-slack-app`|安装 Claude Slack 应用|

### 子代理与任务编排

|命令|说明|
|---|---|
|`/agents`|管理 Agent 配置|
|`/batch <instruction>`|**[Skill]** 并行执行大规模代码库变更（自动分解为 5-30 个独立任务）|
|`/loop [interval] [prompt]`|**[Skill]** 按计划重复执行任务（别名：`/proactive`）|
|`/schedule [description]`|创建/管理定时任务（Routines）|

### 系统设置

|命令|说明|
|---|---|
|`/config`|打开设置界面（主题、模型、输出样式等）（别名：`/settings`）|
|`/memory`|编辑 CLAUDE.md 记忆文件，管理自动记忆|
|`/hooks`|查看 hook 配置|
|`/mcp`|管理 MCP 服务器连接和认证|
|`/plugin`|管理 Claude Code 插件|
|`/keybindings`|打开或创建快捷键配置文件|
|`/color [color\|default]`|设置当前会话提示栏颜色（red/blue/green/yellow/purple/orange/pink/cyan）|

### 诊断与帮助

|命令|说明|
|---|---|
|`/help`|显示帮助和可用命令|
|`/doctor`|诊断并验证 Claude Code 安装和设置，按 `f` 自动修复|
|`/debug [description]`|**[Skill]** 启用调试日志并排查问题|
|`/cost`|显示 Token 使用统计|
|`/status`|查看当前会话状态（模型、账号等）|
|`/insights`|生成 Claude Code 会话分析报告|
|`/release-notes`|查看版本更新日志|
|`/feedback [report]`|提交反馈（别名：`/bug`）|

### 账号与订阅

|命令|说明|
|---|---|
|`/login`|登录 Anthropic 账号|
|`/logout`|退出登录|
|`/upgrade`|升级订阅（仅 Pro/Max 计划可见）|
|`/extra-usage`|配置超出限额后的额外用量|
|`/privacy-settings`|查看和更新隐私设置（仅 Pro/Max 订阅者）|
|`/passes`|分享免费体验给朋友（满足条件账号可见）|

### 特殊功能

| 命令                | 说明                                                   |
| ----------------- | ---------------------------------------------------- |
| `/btw <question>` | 提问侧边问题，不计入主对话上下文                                     |
| `/remote-control` | 使当前会话可被 claude.ai 远程控制（别名：`/rc`）                     |
| `/remote-env`     | 配置 Web 会话的默认远程环境                                     |
| `/desktop`        | 在 Claude Code 桌面应用中继续当前会话（别名：`/app`，仅 macOS/Windows） |
| `/mobile`         | 显示 QR 码下载 Claude 移动端（别名：`/ios`、`/android`）           |
| `/powerup`        | 通过互动课程发现 Claude Code 功能                              |
| `/chrome`         | 配置 Claude in Chrome 设置                               |
| `/ide`            | 管理 IDE 集成                                            |

### 内置技能（Bundled Skills）

|命令|说明|
|---|---|
|`/batch <instruction>`|大规模并行代码变更|
|`/loop [interval] [prompt]`|定时循环任务|
|`/debug [description]`|调试分析|
|`/claude-api`|加载 Claude API 参考资料|

---

## 键盘快捷键

|快捷键|功能|
|---|---|
|`Esc`|中断当前响应|
|`Esc` + `Esc`（双击）|打开回退菜单（可选择回退代码或对话）|
|`Shift` + `Tab`|循环切换权限模式（default → plan → auto → bypassPermissions）|
|`Ctrl` + `C`|退出程序|
|`↑` / `↓`|浏览历史输入|
|`Tab`|自动补全（文件路径、命令）|

---

## 权限模式

通过 `--permission-mode` 启动参数或 `Shift+Tab` 在会话中切换：

|模式|说明|适用场景|
|---|---|---|
|`default`|默认模式，危险操作前询问确认|日常交互使用|
|`plan`|只读规划模式，不执行任何代码修改|复杂任务前的规划分析|
|`auto`|自动模式，根据规则自动判断是否需要确认|半自动化工作流|
|`acceptEdits`|自动接受文件编辑，但 Bash 命令仍需确认|代码生成任务|
|`bypassPermissions`|跳过所有权限确认 ⚠️|沙箱 CI 环境，需谨慎|

---

## 常用环境变量

在 Shell 中 `export` 或写入 `~/.claude/settings.json` 的 `env` 字段：

|变量|说明|
|---|---|
|`ANTHROPIC_API_KEY`|Anthropic API 密钥|
|`ANTHROPIC_BASE_URL`|自定义 API 地址（用于代理或第三方服务）|
|`ANTHROPIC_AUTH_TOKEN`|OAuth Token（替代 API Key）|
|`ANTHROPIC_MODEL`|默认模型|
|`ANTHROPIC_DEFAULT_OPUS_MODEL`|指定 Opus 模型版本|
|`ANTHROPIC_DEFAULT_SONNET_MODEL`|指定 Sonnet 模型版本|
|`ANTHROPIC_DEFAULT_HAIKU_MODEL`|指定 Haiku 模型版本|
|`CLAUDE_CODE_EFFORT_LEVEL`|默认 effort 等级|
|`CLAUDE_CODE_USE_BEDROCK`|启用 Amazon Bedrock（设为 `1`）|
|`CLAUDE_CODE_USE_VERTEX`|启用 Google Vertex AI（设为 `1`）|
|`DISABLE_AUTOUPDATER`|禁用自动更新（设为 `1`）|
|`CLAUDE_CODE_SIMPLE`|精简模式标识（由 `--bare` 自动设置）|
|`CLAUDE_CODE_DISABLE_1M_CONTEXT`|禁用 1M Token 上下文（设为 `1`）|
|`CLAUDE_CODE_DEBUG_LOGS_DIR`|调试日志保存目录|

---

## 模型选择指南

|场景|推荐模型|说明|
|---|---|---|
|简单探索、快速问答|`haiku`|速度快，成本低|
|日常编码（80% 场景）|`sonnet`|性价比最高|
|复杂架构、深度调试、多文件重构|`opus`|能力最强，成本最高|
|复杂规划 + 经济执行|`opus` 规划 + `sonnet` 执行|通过 `/batch` 或子代理实现|

### 模型切换命令

```bash
# 启动时指定
claude --model opus
claude --model sonnet
claude --model haiku

# 会话内切换
/model opus
/model sonnet
/model haiku

# 设置 effort 等级（Opus 4.7 支持 xhigh）
/effort xhigh
claude --effort high
```

---

## 实用 Pipe 技巧（适合软件工程师）

```bash
# 分析日志
cat error.log | claude -p "找出错误原因"

# 代码审查
git diff main | claude -p "审查这些变更，重点关注安全问题"

# 生成 PR 描述
claude --print "为当前 git diff 生成 PR 描述" | gh pr create --body-file -

# 批量文件处理
find . -name "*.ts" | xargs cat | claude -p "找出所有 TODO 并按优先级排序"

# CI 中使用（非交互模式）
claude -p "运行代码审查" --output-format json --max-turns 3 --permission-mode bypassPermissions
```

---

## CLAUDE.md 快速模板

```markdown
# 项目说明
[简要描述项目功能]

## 技术栈
- 语言：TypeScript / Python / ...
- 框架：React / FastAPI / ...
- 测试：Jest / pytest / ...

## 常用命令
- 启动开发：`npm run dev`
- 运行测试：`npm test`
- 构建：`npm run build`

## 代码规范
- 使用 ESLint + Prettier
- 函数注释用 JSDoc 格式
- 禁止 any 类型

## 注意事项
- 不要修改 `src/config/legacy/` 下的文件
- API 密钥存放在 `.env.local`，禁止提交
```

---

_官方文档：https://code.claude.com/docs_  
_命令实时更新，建议会话内输入 `/help` 查看最新列表_