# 思路驱动的长期演化元指导体系

<p align="center">
  <a href="https://github.com/yiheng8023/meta-guidance/actions/workflows/check.yml"><img src="https://img.shields.io/github/actions/workflow/status/yiheng8023/meta-guidance/check.yml?branch=main&amp;label=CI&amp;logo=github" alt="文档检查状态"></a>
  <a href="https://github.com/yiheng8023/meta-guidance/commits/main/"><img src="https://img.shields.io/github/last-commit/yiheng8023/meta-guidance?color=blue&amp;label=Last%20commit" alt="最近提交"></a>
  <a href="https://github.com/yiheng8023/meta-guidance/stargazers"><img src="https://img.shields.io/github/stars/yiheng8023/meta-guidance?style=flat&amp;logo=github&amp;color=ffaa00" alt="GitHub Stars"></a>
  <a href="https://github.com/yiheng8023/meta-guidance/network/members"><img src="https://img.shields.io/github/forks/yiheng8023/meta-guidance?style=flat&amp;logo=github&amp;color=grey" alt="GitHub Forks"></a>
  <a href="guidance/"><img src="https://img.shields.io/badge/Editions-General%20%7C%20AI-586069" alt="通用版与 AI 版"></a>
  <a href="README.md"><img src="https://img.shields.io/badge/Docs-%E4%B8%AD%E6%96%87%20%7C%20English-3776AB" alt="简体中文和英文文档"></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/yiheng8023/meta-guidance?color=green" alt="Apache-2.0 许可证"></a>
</p>

<p align="center">
  <a href="README.zh-CN.md">简体中文</a> | <a href="README.md">English</a>
</p>

**小事轻处理，大事深处理。**

面对复杂系统，怎样判断一个改动是否真的有用？如果它让一个环节更快，却让另一个人承担了更多返工，原先的判断还成立吗？

元指导帮助个人、团队和 AI 协作者看清目标、权衡影响，并用实际结果修正判断。影响越大、越难撤回，越值得提前弄清边界和验证方法。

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

## 社区

[贡献指南](CONTRIBUTING.zh-CN.md) · [问题与建议](https://github.com/yiheng8023/meta-guidance/issues) · [如何求助](SUPPORT.zh-CN.md)

### 贡献者

感谢每一位提出反例、分享实践结果、校对译文、参与评审和维护项目的贡献者。

<p align="center">
  <a href="https://github.com/yiheng8023/meta-guidance/graphs/contributors">
    <img src="https://contrib.rocks/image?repo=yiheng8023/meta-guidance" alt="元指导贡献者">
  </a>
</p>

### Star 增长趋势

<p align="center">
  <a href="https://www.repostars.dev/?repos=yiheng8023/meta-guidance">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://www.repostars.dev/api/embed?repo=yiheng8023/meta-guidance&amp;theme=dark">
      <img src="https://www.repostars.dev/api/embed?repo=yiheng8023/meta-guidance&amp;theme=light" alt="元指导仓库的 GitHub Star 历史趋势" width="800">
    </picture>
  </a>
</p>

## 自愿赞助与支持

赞助完全自愿。它不会改变评审顺序、内容取舍或项目决策，也不附带服务承诺。

如果元指导对你有帮助，欢迎通过仓库所有者的[公开 PayPal 页面](https://www.paypal.com/ncp/payment/LNTF8KXGJXMZY)或下方收款码支持维护。

<table>
  <tr>
    <th width="300">微信支付（人民币）</th>
    <th width="300">支付宝（人民币）</th>
  </tr>
  <tr>
    <td align="center" valign="middle" width="300"><a href="docs/assets/sponsoring/wechat-pay.png"><img src="docs/assets/sponsoring/wechat-pay.png" alt="微信支付自愿赞助收款码" width="260"></a></td>
    <td align="center" valign="middle" width="300"><a href="docs/assets/sponsoring/alipay.png"><img src="docs/assets/sponsoring/alipay.png" alt="支付宝自愿赞助收款码" width="260"></a></td>
  </tr>
</table>

付款前请核对收款方。详见[赞助说明](SPONSORING.zh-CN.md)。

## 许可与支持

本项目由 [yiheng8023](https://github.com/yiheng8023) 维护，按 [Apache License 2.0](LICENSE) 开源，署名信息见 [NOTICE](NOTICE)。使用元指导时，请结合实际情境核实事实，保留必要的专业判断。

社区会尽力提供帮助。[如何求助](SUPPORT.zh-CN.md)
