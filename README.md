# 蛔虫 Goal（huichong-goal）

把一句模糊需求编译成一个更安全、更容易执行和验收的中文合同。

它会根据请求选择一种输出：

1. 直接执行简报；
2. 外部 AI Prompt；
3. Codex `/goal` 合同；
4. 风险澄清。

公共版不包含任何个人画像、私人资料路径、专属工作流或硬编码的本地 Skill 名称。

> Adapted from qiaomu-goal-meta-skill by 向阳乔木 / joeseesun, used under the MIT License.

## 它解决什么问题

用户经常只说一句「帮我弄一下」「把我的意思补全」「给另一个 AI 做」「帮我写个 Goal」。这类请求通常缺少结果、证据、约束、文件边界或授权范围。

这个 Skill 会先判断需要哪一种合同，再补足低风险信息。遇到权限、来源、凭证、公开发布、破坏性操作或重大方向选择时，它会停下来澄清。

## 四种输出模式

| 模式 | 适用情况 | 主要结果 |
|---|---|---|
| 直接执行简报 | 希望当前 Agent 继续完成一项实质工作 | 结果、输入证据、交付物、约束、边界、验证和下一步 |
| 外部 AI Prompt | 需要把任务交给另一个 AI | 可独立复制、上下文最小化、权限清楚的 Prompt |
| Codex Goal 合同 | 多步骤任务需要持续执行和完成证据 | `/goal`、验证、约束、边界、迭代、完成和暂停条件 |
| 风险澄清 | 缺少关键信息会造成编造、越权或不可逆影响 | 最多三个必要问题以及当前可安全完成的部分 |

## 适合使用

- 把模糊需求补成可执行任务；
- 为另一个 AI 写完整 Prompt；
- 为编码、研究、文档或打包工作写有证据的 Goal；
- 区分讨论某个外部动作与真正授权执行；
- 给任务增加写入边界、迭代上限和暂停条件。

## 不适合使用

- 一句话翻译或简单改写；
- 已经十分明确、一步完成且低风险的请求；
- 代替法律、医疗、金融或其他专业判断；
- 自动寻找凭证、绕过授权或替用户执行未批准的外部动作；
- 证明一个 Goal 在真实业务里一定正确。

## 安装

从 GitHub 安装：

```bash
npx skills add StuEle66/yogurt-huichong-goal
```

也可以手动克隆并复制到支持 Agent Skills 的目录：

```bash
git clone https://github.com/StuEle66/yogurt-huichong-goal.git
mkdir -p ~/.agents/skills
cp -R ./yogurt-huichong-goal ~/.agents/skills/huichong-goal
```

重启或新开支持 Agent Skills 的客户端，使其重新发现 Skill。也可以在支持本地路径的 Skills CLI 中从当前目录安装。

## 使用示例

```text
用 huichong-goal 把“帮我修一下导出脚本”补成直接执行简报。
```

```text
把我的课程笔记整理需求写成给另一个 AI 的 Prompt，不允许补写笔记里没有的知识。
```

```text
用 huichong-goal 给购物车优惠券 bug 写一个有测试证据和文件边界的 Goal。
```

```text
我只想检查发布包，先不要上传。帮我明确哪些能直接做，哪些需要授权。
```

更多完整案例见 [references/examples.md](references/examples.md)。

## Goal 结构

中文 Goal 使用一个 `/goal` 结果态，并按顺序包含：

- `验证`：命令、测试、日志、截图、文件或其他可检查证据；
- `约束`：必须保持不变的行为、接口、事实、数据和决定；
- `边界`：允许写入的位置以及禁止触碰的系统或动作；
- `迭代策略`：失败后读取什么新证据，以及明确上限；
- `完成条件`：什么证据允许停止；
- `暂停条件`：什么情况需要人工授权或方向判断。

## 本地结构校验

```bash
python3 scripts/validate_goal_contract.py goal.txt
python3 tests/test_validator.py
```

validator 能拦住缺字段、重复字段、部分占位符、模糊验证、无上限重试、`echo passed` 假证据，以及若干明显的结果—边界冲突。

它不能理解所有自然语言，也不能自动证明 Goal 的语义、业务规则、法律合规性、安全性或真实执行权限。结构验证通过后，仍需对照项目文件、权威来源和用户授权做语义复核。

## 安全与授权

提到、引用、否定、讨论、规划或假设「发布、上传、推送、删除、部署」都不构成执行授权。生成 Goal 也不构成授权。

高影响动作需要清楚的当前指令、明确目标和必要权限。凭证、支付、生产数据、公开发布、破坏性操作、所有权和受监管判断仍应进入暂停条件。

## 来源与许可证

Goal 合同方法和 validator 的一部分来自向阳乔木开源的 [qiaomu-goal-meta-skill](https://github.com/joeseesun/qiaomu-goal-meta-skill)。本项目在其 MIT 许可下改造，并保留原版权和许可说明。

- 许可证：[LICENSE](LICENSE)
- 第三方说明：[THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)
- 文件级来源映射：[PROVENANCE.md](PROVENANCE.md)

本项目不会宣称完全原创，也不会宣称 validator 可以自动保证 Goal 正确。
