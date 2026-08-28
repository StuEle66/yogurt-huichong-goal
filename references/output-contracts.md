# Output Contracts

Choose exactly one contract. These are output rules, not executable templates with blanks to fill.

## 1. Direct Execution Brief

Use this shape:

```markdown
**我理解的结果**
用一两句话说明结束时应当成立的状态。

**执行合同**
- 输入证据：列出当前请求、项目文件或权威来源。
- 交付物：写明文件、分析、代码、文档或其他可检查结果。
- 约束：写明不能改变的行为、事实、接口、数据或用户选择。
- 边界：写明允许写入的位置，以及禁止触碰的系统或外部动作。
- 验证：写明命令、测试、日志、截图、文件或来源核对。

**下一步**
说明是立即进行普通可逆工作，还是等待明确授权。
```

If the request is already clear and low-risk, omit ceremonial explanation and keep only the useful contract plus the work.

## 2. External AI Prompt

Write a self-contained prompt with five parts:

1. `角色`：only when a role changes the result.
2. `背景`：task-local facts and approved evidence only.
3. `任务`：one concrete deliverable.
4. `约束与边界`：facts not to invent, files or systems not to touch, and actions not authorized.
5. `输出与自检`：observable format and checks.

Do not include private context merely because it was available in the source conversation. If a detail is necessary but missing, label it as missing or switch to Risk Clarification.

If the user explicitly requests this Prompt and also authorizes the current agent to perform the same task, the Prompt remains the single primary mode. After the Prompt, add one sentence stating whether current execution will begin, then continue only within the separately authorized boundaries. Do not duplicate the request as a second Direct Execution Brief.

## 3. Codex Goal Contract

Use exactly this field order and write complete content on every line:

```text
/goal 用一个具体结果态说明任务结束时应当成立的状态。
验证：列出可执行检查和可以保留或观察的证据。
约束：列出必须保持不变的行为、接口、事实、数据和用户决定。
边界：列出允许写入的位置以及禁止触碰的文件、系统和外部动作。
迭代策略：说明小步顺序、失败后要读取的新证据以及明确的轮次或预算上限。
完成条件：列出足以证明结果达成并允许停止的证据。
暂停条件：列出需要人工授权、来源确认、凭证、付费、破坏性操作或方向决定的情况。
```

Rules:

- Keep exactly one `/goal` line and one occurrence of every field.
- Make unfamiliar domains discovery-first.
- If exact project commands are unknown, require the agent to discover them from project files before implementation.
- Do not use `echo passed` or a similar self-authored message as success evidence.
- Do not make the outcome require an action that the boundaries prohibit.
- Goal generation defines work; it does not start that work unless the user separately gives a valid start signal.

## 4. Risk Clarification

Use this shape:

```markdown
这件事需要先确认一个会改变风险、权限或结果的问题：

提出一个具体问题；确有必要时最多三个。

我现在可以安全完成的部分：
列出无需猜测、无需外部授权且不会造成不可逆影响的准备工作。
```

Do not turn a clarification into a long questionnaire. Do not ask for information that can be safely discovered from authoritative local project evidence.

## Authorization Semantics

These examples are context, not permission:

- “帮我写一个包含自动发布步骤的 Goal。”
- “不要上传，只检查发布包。”
- “以后可能会推送到远程仓库。”
- “解释一下‘删除生产数据’为什么危险。”

Authorization requires an unambiguous present action, an exact target, and the necessary authority. Even then, retain explicit safeguards for credentials, production, payments, destructive actions, and public release.
