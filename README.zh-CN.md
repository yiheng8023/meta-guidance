# 思路驱动的长期演化元指导体系

**简体中文** · [English](README.md)

[![文档检查](https://github.com/yiheng8023/meta-guidance/actions/workflows/check.yml/badge.svg?branch=main)](https://github.com/yiheng8023/meta-guidance/actions/workflows/check.yml)
[![Apache 2.0](https://img.shields.io/badge/License-Apache--2.0-276749)](LICENSE)
[![自愿赞助](https://img.shields.io/badge/Sponsor-PayPal-145DA0)](https://www.paypal.com/ncp/payment/LNTF8KXGJXMZY)

面对复杂系统，怎样判断一个改动是否真的有用？如果它让一个环节更快，却让另一个人承担了更多返工，原先的判断还成立吗？

元指导帮助个人、团队和 AI 协作者看清目标、权衡影响，并用实际结果修正判断。日常小事可以直接处理。影响越大、越难撤回，越值得提前弄清边界和验证方法。

## 选择版本

| 我想做什么 | 中文 | English |
| --- | --- | --- |
| 研究一个系统、权衡方案或复盘决策 | [通用版](guidance/general.zh-CN.md) | [General edition](guidance/general.en.md) |
| 把判断原则交给 AI，用于一项具体任务 | [AI 协作与机器原生编译版](guidance/ai/meta-guidance.zh-CN.md) | [AI collaboration edition](guidance/ai/meta-guidance.md) |

通用版从人的长期价值出发。AI 版用“主体”涵盖参与决策、采取行动或承受影响的各方，把人的安全、尊严、信任和长期价值放在首位。

## 用一个决定试试看

假设团队想让周报更早发出，准备取消人工复核。

**先看时间花在哪里。** 取几次周报的记录，把等数据、核数字、等批准和发出后更正的时间分开。如果主要在等数据，可以先试着提前收集。

**说清什么结果会改变判断。** 试行期间保留发布审批，同时看读者何时拿到准确的报告、事后改了几次。如果初稿早了半天，读者却得再等一天才拿到正确数字，就该重新评估方案。

**交给 AI 时带上任务边界。** 在所用工具允许的指令入口提供 AI 版正文，再附上具体任务。例如可以这样写。

> 根据我提供的周报记录，找出交付最慢的环节。区分记录能证实的事实和你的推测，提出一个可撤回的小试验，并说明什么结果会推翻你的判断。只给我建议，保留原文件，不发消息。

AI 版只提供判断指引。任务权限由用户和所用系统决定，事实仍需查证，专业判断仍由相应责任人承担。

## 唯一真源与引用

[本仓库](https://github.com/yiheng8023/meta-guidance)的 [`main` 分支正文](guidance/)是元指导体系的唯一维护来源。修订先在这里提出，通用版和 AI 版分别配对维护中英文。引用或集成时，请记录文件路径与完整提交号，方便日后复核原文。

**AI 版以[英文原文](guidance/ai/meta-guidance.md)为准，[中文译文](guidance/ai/meta-guidance.zh-CN.md)同步维护。** 本仓库接收的这一对文件与 [YIYUAN Accord 3.3.21 的对应版本](https://github.com/yiheng8023/YIYUAN-Accord/blob/4f00719b50ca70a4d4f1206ae61c7350b271893f/product/skill-sources/meta-guidance.zh-CN.md)逐字节一致。后续修订先在这里完成，下游项目核对具体提交后再采用。

[较早的 AI 草稿](https://github.com/yiheng8023/meta-guidance/blob/036361ff7d1ce88d0ffa7a3806d50347a66b6846/guidance/ai-prompt.zh-CN.md)保留在首次提交中，供历史比对。

## 参与和支持

有一个原则失效的实际场景，或发现译文改变了判断？欢迎[提交问题](https://github.com/yiheng8023/meta-guidance/issues/new)或参阅[贡献指南](CONTRIBUTING.zh-CN.md)。公开前请隐去私人信息。

本项目按 [Apache License 2.0](LICENSE) 开源，署名信息见 [NOTICE](NOTICE)。

欢迎通过 [PayPal](https://www.paypal.com/ncp/payment/LNTF8KXGJXMZY)、[微信支付](https://github.com/yiheng8023/YIYUAN-Accord/blob/4f00719b50ca70a4d4f1206ae61c7350b271893f/docs/assets/sponsoring/wechat-pay.png)或[支付宝](https://github.com/yiheng8023/YIYUAN-Accord/blob/4f00719b50ca70a4d4f1206ae61c7350b271893f/docs/assets/sponsoring/alipay.png)自愿支持维护。付款前请核对收款方。赞助不影响审查顺序、内容取舍或项目决策。
