# Provenance

Public edition: `蛔虫 Goal`

- Skill machine name: `huichong-goal`
- Repository: https://github.com/StuEle66/yogurt-huichong-goal

## Reviewed upstream

- Project: `qiaomu-goal-meta-skill`
- Author: 向阳乔木 / `joeseesun`
- Repository: https://github.com/joeseesun/qiaomu-goal-meta-skill
- License: MIT
- Reviewed commit: `f29e0189f2ea03392c50b4f1c7230886bd838a13`
- Review date: 2026-08-27

The public repository showed one commit at review time. The reviewed license contains `Copyright (c) 向阳乔木` and the standard MIT permission and warranty terms.

## Source categories

| Public file | Source category | Notes |
|---|---|---|
| `SKILL.md` | New public rewrite with inherited method | Retains the upstream Goal contract principles; adds four-mode intent compilation, explicit authorization semantics, and public-safe evidence rules. |
| `references/output-contracts.md` | New public rewrite with inherited Goal shape | The Goal fields derive from upstream; Direct Brief, External Prompt, and Risk Clarification are later additions. |
| `references/examples.md` | New | All examples were written for this public edition; no private examples were copied. |
| `scripts/validate_goal_contract.py` | Derivative code | Retains the concept and parts of the CLI, UTF-8 file reading, regex validation, error accumulation, and exit behavior; adds exact field cardinality, order checks, authorization contradiction checks, bounded iteration checks, and false-evidence rejection. |
| `tests/test_validator.py` | New | Regression tests include the three previously observed validator blind spots. |
| `README.md` and package metadata | New | Public documentation, naming, and installation guidance for this edition. |
| `LICENSE` and `THIRD_PARTY_NOTICES.md` | License compliance | Preserve the upstream notice and state the adaptation relationship. |

## Private source boundary

A private local intent compiler was consulted read-only to identify generalizable design ideas. Its identity profile, local paths, project map, dedicated workflows, private examples, and hard-coded tool routes are not redistributed here.

## Public edition additions

- Four-mode selection: Direct Execution Brief, External AI Prompt, Codex Goal Contract, and Risk Clarification.
- Authorization semantics that distinguish current permission from quotation, negation, discussion, planning, and future intent.
- Task-local evidence rules without a bundled personal profile.
- Chinese-first single output by default.
- Regression checks for duplicate fields, obvious outcome-boundary contradictions, and self-authored `echo` success messages.
- Public packaging, limitations, privacy checks, and forward-test evidence.

The similarity map is an engineering provenance record, not a legal conclusion.
