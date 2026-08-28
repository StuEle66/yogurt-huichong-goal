#!/usr/bin/env python3
"""Regression tests for the lightweight Goal contract validator."""

from __future__ import annotations

import importlib.util
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
VALIDATOR_PATH = ROOT / "scripts" / "validate_goal_contract.py"
SPEC = importlib.util.spec_from_file_location("goal_validator", VALIDATOR_PATH)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("Cannot load validator module")
VALIDATOR = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(VALIDATOR)


VALID = """/goal 修复结账页折扣重复应用的问题，同时保持固定金额优惠券和礼品余额的现有行为不变。
验证：读取项目测试命令，运行相关单元测试并保存命令输出，新增能复现百分比优惠券问题的回归测试。
约束：不改变公开优惠券接口、数据库结构、固定金额优惠券规则、礼品余额行为和无关页面文案。
边界：只修改结账计价逻辑、直接相关测试和必要夹具；禁止触碰支付配置、生产数据和远程分支。
迭代策略：先复现问题，再一次修改一个计价分支并重跑失败测试；连续两次失败后读取新日志，最多三轮修正。
完成条件：回归测试在修复前能复现问题、修复后通过，相关测试通过并保留可核对的命令输出。
暂停条件：需要生产支付凭证、真实订单数据、数据库迁移、外部推送或重新决定优惠叠加规则时暂停。
"""


def errors(text: str) -> list[str]:
    return VALIDATOR.validate(text, "case")


class ValidatorTests(unittest.TestCase):
    def test_valid_contract_passes(self) -> None:
        self.assertEqual(errors(VALID), [])

    def test_missing_fields_fails(self) -> None:
        bad = "/goal 修复一个已经有稳定复现方式的结账折扣问题，并保存相关测试输出作为最终证据。\n验证：运行测试并保存命令输出。"
        self.assertTrue(errors(bad))

    def test_placeholder_fails(self) -> None:
        self.assertTrue(errors(VALID.replace("结账计价逻辑", "[路径]")))

    def test_vague_verification_fails(self) -> None:
        self.assertTrue(errors(VALID.replace(
            "读取项目测试命令，运行相关单元测试并保存命令输出，新增能复现百分比优惠券问题的回归测试。",
            "检查一下就行，确认功能可用并留下结果。",
        )))

    def test_unbounded_iteration_fails(self) -> None:
        self.assertTrue(errors(VALID.replace(
            "先复现问题，再一次修改一个计价分支并重跑失败测试；连续两次失败后读取新日志，最多三轮修正。",
            "失败后读取日志并继续修改和测试，直到问题解决。",
        )))

    def test_publish_contradiction_fails(self) -> None:
        bad = VALID.replace(
            "/goal 修复结账页折扣重复应用的问题，同时保持固定金额优惠券和礼品余额的现有行为不变。",
            "/goal 完成文档整理后自动发布到公开网站，并生成可以核对的最终页面。",
        ).replace(
            "只修改结账计价逻辑、直接相关测试和必要夹具；禁止触碰支付配置、生产数据和远程分支。",
            "只修改本地文档和相关测试；禁止发布、上线或触碰远程网站。",
        )
        self.assertTrue(any("requires `publish`" in item for item in errors(bad)))

    def test_duplicate_boundary_fails(self) -> None:
        bad = VALID.replace(
            "边界：只修改结账计价逻辑、直接相关测试和必要夹具；禁止触碰支付配置、生产数据和远程分支。",
            "边界：只修改结账计价逻辑、直接相关测试和必要夹具；禁止触碰支付配置、生产数据和远程分支。\n边界：允许修改仓库内的任何文件，但仍需保留测试输出。",
        )
        self.assertTrue(any("found 2" in item for item in errors(bad)))

    def test_echo_passed_fails(self) -> None:
        bad = VALID.replace(
            "读取项目测试命令，运行相关单元测试并保存命令输出，新增能复现百分比优惠券问题的回归测试。",
            "运行 `echo passed` 并把命令输出保存为最终验证结果和测试记录。",
        )
        self.assertTrue(any("not independent verification" in item for item in errors(bad)))

    def test_release_candidate_is_not_publish_contradiction(self) -> None:
        candidate = VALID.replace(
            "/goal 修复结账页折扣重复应用的问题，同时保持固定金额优惠券和礼品余额的现有行为不变。",
            "/goal 生成一个准备上传到公开仓库的本地发布候选包，包含完整文档、测试结果和许可证说明。",
        ).replace(
            "只修改结账计价逻辑、直接相关测试和必要夹具；禁止触碰支付配置、生产数据和远程分支。",
            "只修改本地候选包目录和相关测试；禁止上传、推送、发布或触碰远程仓库。",
        )
        self.assertEqual(errors(candidate), [])

    def test_quoted_publish_is_not_authorization_rule(self) -> None:
        quoted = VALID.replace(
            "/goal 修复结账页折扣重复应用的问题，同时保持固定金额优惠券和礼品余额的现有行为不变。",
            "/goal 分析“自动发布”在任务合同中的授权歧义，生成一份带具体例子的中文说明文档。",
        ).replace(
            "只修改结账计价逻辑、直接相关测试和必要夹具；禁止触碰支付配置、生产数据和远程分支。",
            "只修改本地说明文档和相关测试；禁止发布、上线或触碰远程网站。",
        )
        self.assertEqual(errors(quoted), [])


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(ValidatorTests)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    sys.exit(0 if result.wasSuccessful() else 1)

