# Contribute to Meta-Guidance

[Home](README.md) · [简体中文](CONTRIBUTING.zh-CN.md)

Contributions are welcome in English or Chinese. You can [open an issue](https://github.com/yiheng8023/meta-guidance/issues/new) with an observation, even if you have no proposed fix.

## Show us where the text falls short

- **A principle has a limit.** Point to the passage, describe the conditions, and compare the expected and observed outcomes. What evidence would change your mind?
- **A translation changes a decision.** Quote the two phrases side by side and explain how readers might act differently.
- **A link or formatting detail is broken.** The page and location are enough.

Replace private conversations, confidential data and personal details with examples suitable for public discussion.

## Submit a change

For the AI edition, edit the [English original](guidance/ai/meta-guidance.md) and its [Chinese translation](guidance/ai/meta-guidance.zh-CN.md) together when meaning changes. Translation fixes can stand on their own. Discuss upstream changes here before updating a downstream copy.

1. Branch from `main`. Find the relevant edition in [guidance](guidance/). Preserve filenames, encoding and line endings.
2. Compare the English and Chinese texts for that edition. If a principle changes, check whether the other edition is affected. Explain any wording that intentionally differs by audience.
3. Run `python -B scripts/check_docs.py` from the repository root. It checks document pairs, entry points and local links. Review meaning against the text and examples separately.
4. Open a pull request against `main`. Describe the problem, how you checked the change and any limits. One sentence is enough for a small correction.

Only contribute work you have the right to share under the project's [Apache License 2.0](LICENSE). Credit outside sources and link to the original where possible.
