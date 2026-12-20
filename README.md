# Idea-Driven Long-Term Evolution Meta-Guidance Framework

<p align="center">
  <a href="https://github.com/yiheng8023/meta-guidance/actions/workflows/check.yml"><img src="https://img.shields.io/github/actions/workflow/status/yiheng8023/meta-guidance/check.yml?branch=main&amp;label=CI&amp;logo=github" alt="Document checks"></a>
  <a href="https://github.com/yiheng8023/meta-guidance/commits/main/"><img src="https://img.shields.io/github/last-commit/yiheng8023/meta-guidance?color=blue&amp;label=Last%20commit" alt="Latest commit"></a>
  <a href="https://github.com/yiheng8023/meta-guidance/stargazers"><img src="https://img.shields.io/github/stars/yiheng8023/meta-guidance?style=flat&amp;logo=github&amp;color=ffaa00" alt="GitHub Stars"></a>
  <a href="https://github.com/yiheng8023/meta-guidance/network/members"><img src="https://img.shields.io/github/forks/yiheng8023/meta-guidance?style=flat&amp;logo=github&amp;color=grey" alt="GitHub Forks"></a>
  <a href="guidance/"><img src="https://img.shields.io/badge/Editions-General%20%7C%20AI-586069" alt="General and AI editions"></a>
  <a href="README.zh-CN.md"><img src="https://img.shields.io/badge/Docs-%E4%B8%AD%E6%96%87%20%7C%20English-3776AB" alt="Chinese and English documentation"></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/yiheng8023/meta-guidance?color=green" alt="Apache-2.0 license"></a>
</p>

<p align="center">
  <a href="README.zh-CN.md">简体中文</a> | <a href="README.md">English</a>
</p>

**Keep everyday choices simple. Give consequential decisions more thought.**

How do you know a change helped? A team may finish its part sooner while somebody else spends longer fixing the result.

Meta-Guidance helps people, teams and AI collaborators weigh tradeoffs in complex systems and revise decisions in light of outcomes. The harder a decision is to reverse, the more it pays to agree in advance on what to check.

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

## Community

[Contributing](CONTRIBUTING.md) · [Issues and suggestions](https://github.com/yiheng8023/meta-guidance/issues) · [Get help](SUPPORT.md)

### Contributors

Thank you to everyone who shares counterexamples and results, checks translations, reviews changes or helps maintain the project.

<p align="center">
  <a href="https://github.com/yiheng8023/meta-guidance/graphs/contributors">
    <img src="https://contrib.rocks/image?repo=yiheng8023/meta-guidance" alt="Meta-Guidance contributors">
  </a>
</p>

### Star history

<p align="center">
  <a href="https://www.repostars.dev/?repos=yiheng8023/meta-guidance">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://www.repostars.dev/api/embed?repo=yiheng8023/meta-guidance&amp;theme=dark">
      <img src="https://www.repostars.dev/api/embed?repo=yiheng8023/meta-guidance&amp;theme=light" alt="GitHub star history for Meta-Guidance" width="800">
    </picture>
  </a>
</p>

## Voluntary sponsorship and support

Sponsorship is voluntary. It has no bearing on review priority, editorial choices or project decisions and comes with no service commitment.

If Meta-Guidance has been useful to you, you can support maintenance through the repository owner’s [PayPal page](https://www.paypal.com/ncp/payment/LNTF8KXGJXMZY) or the QR codes below.

<table>
  <tr>
    <th width="300">WeChat Pay (CNY)</th>
    <th width="300">Alipay (CNY)</th>
  </tr>
  <tr>
    <td align="center" valign="middle" width="300"><a href="docs/assets/sponsoring/wechat-pay.png"><img src="docs/assets/sponsoring/wechat-pay.png" alt="WeChat Pay sponsorship QR code" width="260"></a></td>
    <td align="center" valign="middle" width="300"><a href="docs/assets/sponsoring/alipay.png"><img src="docs/assets/sponsoring/alipay.png" alt="Alipay sponsorship QR code" width="260"></a></td>
  </tr>
</table>

Check the recipient before paying. See the [sponsorship guide](SPONSORING.md) for details.

## License and support

[yiheng8023](https://github.com/yiheng8023) maintains this open source project under the [Apache License 2.0](LICENSE). See [NOTICE](NOTICE) for attribution. Verify facts in context and use appropriate professional judgment.

Community support is best effort. [Get help](SUPPORT.md)
