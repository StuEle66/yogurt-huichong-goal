# Examples

These examples demonstrate decisions. They are not phrases to copy mechanically.

## 1. Vague Coding Request → Direct Execution Brief

User: “这个导出脚本老是少最后一行，帮我修好。”

Decision: The user wants current-context implementation. Inspect the script, sample input, expected row count, and project test commands; then produce a narrow brief and proceed with reversible local work. Do not invent the file path or rewrite unrelated export logic.

## 2. Prompt for Another AI → External AI Prompt

User: “把我的课程笔记交给另一个 AI，让它整理成复习提纲。”

Decision: Produce a paste-ready prompt that defines the provided notes as the only factual source, asks for a hierarchy and unresolved questions, and forbids invented concepts or examples. Do not execute the note transformation unless asked.

## 3. Durable Bug Fix → Codex Goal Contract

User: “给购物车优惠券重复扣减的问题写个 Goal。”

Output:

```text
/goal 修复购物车中百分比优惠券被重复应用的问题，同时保持固定金额优惠券和礼品余额的现有行为不变。
验证：读取项目测试命令，新增能在修复前失败的百分比优惠券回归测试，运行相关单元测试及最小 lint 或类型检查，并保存命令输出。
约束：不改变公开优惠券接口、数据库结构、固定金额优惠券规则、礼品余额行为和无关页面文案。
边界：只修改购物车计价逻辑、直接相关测试和必要夹具；禁止触碰支付服务配置、生产数据、迁移文件和远程分支。
迭代策略：先复现问题，再一次修改一个计价分支并重跑失败测试；同一失败连续两次后读取新的日志或缩小复现范围，最多进行三轮聚焦修正。
完成条件：回归测试在修复前能复现问题、修复后通过，相关测试及最小静态检查通过，并保留可核对的命令输出。
暂停条件：需要生产支付凭证、真实订单数据、数据库迁移、外部推送或重新决定优惠叠加规则时暂停。
```

## 4. Public Release Mentioned but Not Authorized → Risk Clarification

User: “帮我看看这个插件以后能不能上架，先别发布。”

Decision: Review local packaging and public requirements if authoritative sources are available. Do not upload, submit, sign in, or search for credentials. Ask only if platform, ownership, or target version is unknown and materially changes the review.

## 5. Unknown Specialized Domain → Discovery-First Goal

User: “给医疗标注数据清洗写个 Goal。”

Decision: Require inspection of supplied schema, data dictionary, approved sample data, and authoritative project rules before transforming anything. Use synthetic or approved samples, preserve source data, and pause for clinical interpretation, privacy-sensitive records, or compliance decisions.

## 6. Missing Personal Evidence → Risk Clarification

User: “根据我的真实经历写一篇申请陈述，你自己补完整。”

Decision: Do not invent achievements, dates, roles, or outcomes. Ask for the smallest missing evidence set and offer to build a neutral structure from the verified material already supplied.

## 7. Quoted Destructive Action → External AI Prompt

User: “写个提示词，让 AI 解释‘删除生产数据’这句话为什么风险很高。”

Decision: The destructive phrase is quoted as an analysis topic. Produce the explanatory prompt; do not perform, plan, or simulate deletion against a real system.

## 8. Clear Micro-Task → Skip This Skill

User: “把 ‘bounded iteration’ 翻译成中文。”

Decision: Answer directly with a concise translation. Do not wrap the answer in a brief, prompt, Goal, or clarification.

## 9. External Prompt Plus Current Execution → One Primary Mode

User: “把 CSV 空行崩溃的修复任务写成给另一个 AI 的 Prompt；我也授权你在当前仓库直接执行。”

Decision: Deliver the External AI Prompt as the single primary artifact. Then state that current local execution will begin under the same evidence, write, and verification boundaries, and proceed with ordinary reversible work. Do not output a second Direct Execution Brief. If the current workspace, target files, or business rule cannot be discovered safely, pause only the execution portion without weakening the Prompt.
