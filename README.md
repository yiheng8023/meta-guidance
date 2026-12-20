# Idea-Driven Long-Term Evolution Meta-Guidance Framework

**English** · [简体中文](README.zh-CN.md)

[![Document checks](https://github.com/yiheng8023/meta-guidance/actions/workflows/check.yml/badge.svg?branch=main)](https://github.com/yiheng8023/meta-guidance/actions/workflows/check.yml)
[![Apache 2.0](https://img.shields.io/badge/License-Apache--2.0-276749)](LICENSE)
[![Sponsor](https://img.shields.io/badge/Sponsor-PayPal-145DA0)](https://www.paypal.com/ncp/payment/LNTF8KXGJXMZY)

How do you know a change helped? A team may finish its part sooner while somebody else spends longer fixing the result.

Meta-Guidance helps people, teams and AI collaborators judge tradeoffs in complex systems and revise decisions in light of outcomes. Keep everyday decisions simple. Give high-impact or hard-to-reverse decisions more scrutiny.

## Choose an edition

| What you want to do | English | 简体中文 |
| --- | --- | --- |
| Understand a system, compare options or review a decision | [General edition](guidance/general.en.md) | [通用版](guidance/general.zh-CN.md) |
| Give an AI collaborator guidance for a specific task | [AI Collaboration and Machine-Native Compilation](guidance/ai/meta-guidance.md) | [AI 协作与机器原生编译版](guidance/ai/meta-guidance.zh-CN.md) |

The general edition starts with people's long-term interests. The AI edition uses *subject* for anyone or anything that participates in a decision, acts or experiences its effects. Human safety, dignity, trust and long-term well-being remain the priorities.

## Try it on a decision

Suppose a team wants to send its weekly report earlier and proposes dropping the human review.

**Find where the time goes.** Look at recent reports. Separate time spent waiting for data, checking figures, waiting for approval and correcting published errors. If most of the delay comes from missing data, try collecting it earlier.

**Decide what would change your mind.** Keep publication approval in place during the trial. Track when readers receive accurate figures and how many corrections follow. If the first draft arrives half a day earlier but readers wait an extra day for accurate figures, reconsider the change.

**Give an AI collaborator a clear scope.** Supply the AI edition through an instruction field your tool supports, then add a specific request like this one.

> Use the weekly report records I provide to identify the biggest delay. Separate observations from hypotheses. Suggest one reversible experiment and tell me what outcome would disprove your explanation. Return advice only. Leave the files unchanged and send no messages.

The AI edition guides judgment. The user and the host determine permissions. Verify facts and leave professional decisions to the people responsible for them.

## Canonical source and citation

The [guidance files on `main`](guidance/) in [this repository](https://github.com/yiheng8023/meta-guidance) are the single source of truth for the framework. Propose revisions here first. Each edition has a corresponding English and Chinese text. For a reproducible citation or integration, record the file path and full commit ID.

The AI edition follows the [English original](guidance/ai/meta-guidance.md). Its [Chinese translation](guidance/ai/meta-guidance.zh-CN.md) is maintained alongside it. The initial English source and its translation match the files distributed with [YIYUAN Accord 3.3.21](https://github.com/yiheng8023/YIYUAN-Accord/blob/4f00719b50ca70a4d4f1206ae61c7350b271893f/product/skill-sources/meta-guidance.md). Future revisions start here. Downstream projects verify and adopt a specific revision.

The [earlier AI draft](https://github.com/yiheng8023/meta-guidance/blob/036361ff7d1ce88d0ffa7a3806d50347a66b6846/guidance/ai-prompt.en.md) is preserved in the first commit for historical comparison.

## Contribute and support

Have a counterexample or a translation that changes a decision? [Open an issue](https://github.com/yiheng8023/meta-guidance/issues/new) or read the [contribution guide](CONTRIBUTING.md). Remove private details before posting.

This project is open source under the [Apache License 2.0](LICENSE). See [NOTICE](NOTICE) for attribution.

You can support maintenance through [PayPal](https://www.paypal.com/ncp/payment/LNTF8KXGJXMZY), [WeChat Pay](https://github.com/yiheng8023/YIYUAN-Accord/blob/4f00719b50ca70a4d4f1206ae61c7350b271893f/docs/assets/sponsoring/wechat-pay.png) or [Alipay](https://github.com/yiheng8023/YIYUAN-Accord/blob/4f00719b50ca70a4d4f1206ae61c7350b271893f/docs/assets/sponsoring/alipay.png). Check the recipient before paying. Sponsorship is voluntary and has no bearing on review priority, editorial choices or project decisions.
