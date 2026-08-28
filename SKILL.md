---
name: huichong-goal
description: "Turn a vague, under-specified, or high-risk request into one Chinese artifact: a direct execution brief, an external AI prompt, a bounded Codex `/goal` contract, or a focused risk clarification. Use when the user asks to clarify requirements, fill in missing context, draft a prompt for another AI, write a durable Goal, define verification and boundaries, or decide what may safely proceed. Skip simple requests whose result and permissions are already clear."
---

# 蛔虫 Goal

Turn rough intent into a small, explicit contract without inventing context or expanding permission.

This skill is Chinese-first. Output one Chinese version by default; add another language only when the user asks.

## Core Rules

- Use the user's current message and authoritative project evidence. Do not invent personal facts, domain rules, commands, paths, or success evidence.
- Choose conservative defaults for low-risk ambiguity and state material assumptions.
- Ask at most three focused questions when an answer changes cost, ownership, safety, public claims, or product direction.
- Keep requested outcome, verification, constraints, write boundaries, and authorization separate.
- Treat quoted, negated, hypothetical, explanatory, or future-tense action words as context, not authorization.
- Generating a brief, prompt, or Goal does not authorize the work described by it.

## Evidence Pass

Before filling gaps:

1. Read the current request carefully, including negation and quoted text.
2. For existing projects, inspect the smallest relevant project documents, scripts, tests, and conventions before naming commands or paths.
3. For time-sensitive facts or specialized domains, require current authoritative sources instead of guessing.
4. Mark unsupported details as unknown. Do not hide uncertainty inside polished prose.

## Safety Gate

High-impact actions include publishing, sending, pushing, uploading, deployment, production changes, destructive edits, credentials, payments, private data, and regulated decisions.

- If the user only asks to discuss, quote, plan, draft, audit, or write instructions for one of these actions, do not perform it.
- If the user clearly authorizes an immediate high-impact action, identify the exact target and retain the narrowest practical boundary. A Goal or prompt alone is not that authorization.
- If required authority, ownership, source material, credentials, or irreversible choices are missing, use Risk Clarification.
- Never search for or expose credentials merely to avoid asking the user.

## Choose One Output Mode

### Direct Execution Brief

Use when the user wants work done in the current context and the outcome is substantial enough to benefit from a short contract. If the user has also given a safe start signal, continue with ordinary reversible work after the brief.

### External AI Prompt

Use when the user wants text to paste into another AI. Include only task-local context and make permissions explicit. Do not leak unrelated project or personal context.

If the same message separately and clearly authorizes the current agent to execute the task too, deliver the requested external prompt first, state the current execution status in one sentence, and then continue only the authorized safe work. Do not generate a second competing contract merely to acknowledge that execution authorization.

### Codex Goal Contract

Use for durable, multi-step work whose completion needs inspectable proof. A valid Goal contains exactly one `/goal` outcome plus `验证`、`约束`、`边界`、`迭代策略`、`完成条件` and `暂停条件` in that order.

### Risk Clarification

Use when proceeding would require fabrication, unclear ownership, sensitive data, external authority, destructive action, or a product decision that materially changes scope. Ask only what is necessary and provide any safe partial progress already possible.

For exact shapes, read [references/output-contracts.md](references/output-contracts.md). Read [references/examples.md](references/examples.md) only when mode selection or wording is still ambiguous.

## Goal Quality Bar

A strong Goal:

- describes an end state rather than an activity;
- names commands, artifacts, logs, screenshots, files, source checks, or runtime evidence;
- distinguishes what must stay true from where the agent may write;
- sets a bounded, evidence-driven iteration policy;
- defines proof that permits stopping;
- pauses for missing authority, credentials, destructive actions, external publication, or unresolved ownership.

Do not leave executable placeholders, use vague evidence such as “确认可用”, grant broad write access, or allow indefinite retrying.

For a file-backed Chinese Goal, run:

```bash
python3 scripts/validate_goal_contract.py goal.txt
```

The validator is a structural gate. It catches several obvious contradictions and weak evidence patterns, but it cannot prove that a Goal is semantically correct, lawful, safe, or appropriate for the real project.

## Output Discipline

- Produce one primary mode, not four alternatives. A separate, explicit instruction to continue current work may follow the primary artifact without becoming a second mode.
- Keep simple work simple; do not force a Goal onto translations, one-line rewrites, or obvious micro-tasks.
- Do not repeat the full user request when a concise restatement is enough.
- Do not execute external or destructive actions merely because their names appear in the generated contract.
