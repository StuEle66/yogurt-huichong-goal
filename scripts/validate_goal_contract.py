#!/usr/bin/env python3
"""Lightweight structural validation for Chinese Codex Goal contracts.

Adapted in part from qiaomu-goal-meta-skill by 向阳乔木 / joeseesun,
used under the MIT License. This validator does not prove semantic correctness.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path


FIELD_NAMES = ["验证", "约束", "边界", "迭代策略", "完成条件", "暂停条件"]

PLACEHOLDER_PATTERNS = [
    r"\[(?:目标|输入|输出|命令|产物|路径|待补|待填写|TODO|TBD|[^\]]*placeholder[^\]]*)\]",
    r"<[^>]+>",
    r"\b(?:TODO|TBD)\b",
    r"待定|待补充|随便填",
]

VAGUE_PATTERNS = [
    r"确保(?:它|功能)?(?:正常|可用|能用)",
    r"检查(?:一下)?就行",
    r"看起来(?:不错|可以|差不多)",
    r"感觉(?:不错|可以|差不多)",
    r"随便改|哪里方便就改哪里|随缘",
    r"一直(?:尝试|重试)|直到满意|keep trying|make sure it works|edit anything",
]

ACTION_RULES = [
    (
        "publish",
        r"(?:自动|直接|立即|完成后|最终)(?:发布|上线)|(?:发布|上线)(?:到|至|为公开)",
        r"(?:禁止|不得|不要|不允许|不应|不会|无权)[^。；\n]{0,16}(?:发布|上线)",
    ),
    (
        "upload",
        r"(?<!准备)(?<!可)(?<!待)(?:上传|推送|提交)(?:到|至)",
        r"(?:禁止|不得|不要|不允许|不应|不会|无权)[^。；\n]{0,16}(?:上传|推送|提交)",
    ),
    (
        "send",
        r"发送(?:给|至)",
        r"(?:禁止|不得|不要|不允许|不应|不会|无权)[^。；\n]{0,16}发送",
    ),
    (
        "delete",
        r"(?:删除|清空|销毁)(?:文件|数据|记录|目录)",
        r"(?:禁止|不得|不要|不允许|不应|不会|无权)[^。；\n]{0,16}(?:删除|清空|销毁)",
    ),
    (
        "production-deploy",
        r"部署(?:到|至)(?:生产|线上)",
        r"(?:禁止|不得|不要|不允许|不应|不会|无权)[^。；\n]{0,16}部署",
    ),
]


def field_matches(text: str, name: str) -> list[re.Match[str]]:
    return list(
        re.finditer(
            rf"^{re.escape(name)}[：:]\s*(.+)$",
            text,
            flags=re.MULTILINE | re.IGNORECASE,
        )
    )


def without_quoted_text(text: str) -> str:
    """Remove quoted examples before checking whether an outcome requires an action."""

    return re.sub(r"“[^”]*”|「[^」]*」|'[^']*'|\"[^\"]*\"", "", text)


def validate(text: str, source: str = "<text>") -> list[str]:
    errors: list[str] = []

    goal_matches = list(re.finditer(r"^\s*/goal\s+(.+)$", text, flags=re.MULTILINE))
    if len(goal_matches) != 1:
        errors.append(f"{source}: expected exactly one `/goal` line, found {len(goal_matches)}")
        goal = ""
    else:
        goal = goal_matches[0].group(1).strip()
        if len(goal) < 24:
            errors.append(f"{source}: Goal outcome is too short to define a concrete end state")

    values: dict[str, str] = {}
    positions: list[int] = []
    for name in FIELD_NAMES:
        matches = field_matches(text, name)
        if len(matches) != 1:
            errors.append(f"{source}: expected exactly one `{name}：` field, found {len(matches)}")
            continue
        value = matches[0].group(1).strip()
        values[name] = value
        positions.append(matches[0].start())
        if len(value) < 18:
            errors.append(f"{source}: `{name}` is too thin")

    if len(positions) == len(FIELD_NAMES) and positions != sorted(positions):
        errors.append(f"{source}: Goal fields are not in the expected order")

    for pattern in PLACEHOLDER_PATTERNS:
        if re.search(pattern, text, flags=re.IGNORECASE):
            errors.append(f"{source}: unresolved placeholder matched `{pattern}`")

    for pattern in VAGUE_PATTERNS:
        if re.search(pattern, text, flags=re.IGNORECASE):
            errors.append(f"{source}: vague or unsafe wording matched `{pattern}`")

    verification = values.get("验证", "")
    if verification:
        action = re.search(
            r"运行|执行|读取|打开|渲染|比较|核对|检查|测试|构建|截图|导出|解析|复现",
            verification,
        )
        evidence = re.search(
            r"命令|测试|日志|截图|产物|文件|链接|页面|输出|路径|报告|样例|哈希|结果|响应|记录",
            verification,
        )
        if not action or not evidence:
            errors.append(
                f"{source}: `验证` must name both a concrete action and inspectable evidence"
            )
        if re.search(
            r"\becho\s+[\"']?(?:passed|pass|success|successful|ok|done)[\"']?",
            verification,
            flags=re.IGNORECASE,
        ):
            errors.append(f"{source}: `echo` success text is not independent verification evidence")

    boundary = values.get("边界", "")
    if boundary and not re.search(
        r"只(?:写入|修改|读取)|目录|文件|路径|仓库|禁止|不得|不(?:触碰|修改|写入|发布|推送|删除)",
        boundary,
    ):
        errors.append(
            f"{source}: `边界` must name an allowed location or an explicit forbidden target/action"
        )

    iteration = values.get("迭代策略", "")
    if iteration:
        evidence_change = re.search(
            r"日志|证据|错误|失败|结果|测试|截图|复现|换(?:证据|策略|来源)",
            iteration,
        )
        bounded = re.search(r"最多|不超过|上限|连续\s*\d+\s*次|预算|\d+\s*轮|[一二三四五六七八九十]+轮", iteration)
        if not evidence_change or not bounded:
            errors.append(
                f"{source}: `迭代策略` must require evidence-driven adjustment and a bounded limit"
            )

    stop = values.get("完成条件", "")
    if stop and not re.search(
        r"通过|完成|存在|生成|可复现|一致|证明|证据|验收|无(?:错误|缺失)|输出|记录",
        stop,
    ):
        errors.append(f"{source}: `完成条件` must state inspectable proof, not a feeling")

    pause = values.get("暂停条件", "")
    if pause:
        if re.search(r"任何|有问题|不确定|不清楚", pause) and not re.search(
            r"成本|风险|权限|所有权|方向|来源|凭证", pause
        ):
            errors.append(f"{source}: `暂停条件` is overbroad")
        if not re.search(
            r"凭证|付费|生产|删除|破坏|发布|推送|提交|权限|所有权|方向|来源|版权|隐私|连续|失败|预算|外部|授权|数据",
            pause,
        ):
            errors.append(
                f"{source}: `暂停条件` must name a concrete human-decision, authority, or risk boundary"
            )

    prohibited_text = "\n".join((values.get("约束", ""), boundary))
    goal_for_actions = without_quoted_text(goal)
    if goal_for_actions and prohibited_text:
        for label, required_pattern, prohibited_pattern in ACTION_RULES:
            if re.search(required_pattern, goal_for_actions, flags=re.IGNORECASE) and re.search(
                prohibited_pattern, prohibited_text, flags=re.IGNORECASE
            ):
                errors.append(
                    f"{source}: Goal outcome requires `{label}` while constraints or boundaries prohibit it"
                )

    return errors


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print("Usage: validate_goal_contract.py <file> [<file> ...]", file=sys.stderr)
        return 2

    errors: list[str] = []
    for raw_path in argv[1:]:
        path = Path(raw_path)
        try:
            text = path.read_text(encoding="utf-8")
        except OSError as exc:
            errors.append(f"{path}: cannot read file: {exc}")
            continue
        errors.extend(validate(text, str(path)))

    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1

    print("Goal contract validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
