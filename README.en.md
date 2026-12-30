![EvoValueSkill — Understand the business. Think independently.](assets/cover.png)

[中文](README.md) · [Interactive case](https://xxy212.github.io/EvoValueSkill/) · [Download](https://github.com/xxy212/EvoValueSkill/releases/latest) · [SkillHub](https://skillhub.cn/skills/user_5d047158/evo-value-skill) · [skills.sh](https://www.skills.sh/xxy212/evovalueskill/evo-value-skill) · [Discussions](https://github.com/xxy212/EvoValueSkill/discussions)

**EvoValueSkill** is an open Agent Skill for people who read financial statements and want an independent second opinion. Ask your assistant to trace the cash behind a reported profit, challenge an investment thesis, or revisit a disagreement after the next filing.

## A question worth asking

Kweichow Moutai reported an increase of CNY 25.87 billion in operating cash flow in 2024. Nearly 46% of that increase came from the change in a deposit flow at its financial subsidiary. How much could actually reach an ordinary shareholder?

[Explore the historical case in Chinese](https://xxy212.github.io/EvoValueSkill/) or inspect [the source tables](docs/case/). The case uses information through April 3, 2025. Adjust the earnings, payout and discount assumptions to see what growth the historical quote required.

## Install

Use [skills CLI](https://github.com/vercel-labs/skills) with Node.js 22.20 or later.

```sh
npx skills add xxy212/EvoValueSkill --skill evo-value-skill
```

Alternatively, extract the [standard archive](https://github.com/xxy212/EvoValueSkill/releases/latest/download/evo-value-skill-agent.zip) into your project's `.agents/skills/` directory for Codex or Pi, or `.claude/skills/` for Claude Code. Reload skills or start a new session. Read [the instructions](skills/evo-value-skill/SKILL.md) and scripts before enabling them. The source is in Chinese. You can ask the assistant to work in English.

> Use EvoValueSkill in English. Start with one real customer transaction. Reconcile earnings to shareholder cash, estimate value before comparing the quote, and show me the strongest evidence against your view.

> I think distribution is the moat. Form your own view. If we disagree, record what each of us actually said and which future disclosure could settle the question.

## How it works

- Follow a purchase through the industry, product, financing, taxes and distribution chain. For a deep dive, investigate asset discounts, normalized earnings and growth in value per share together.
- Check each long-term claim against at least ten fiscal years where available. Look back before the IPO, read the latest annual notes and later changes, and document gaps. Separate evidence, calculations, assumptions and opinions.
- Weigh evidence for each proposition. Track unresolved disagreements separately from decisions. Review both successful and unsuccessful calls. A change to a shared rule requires agreement.
- The investor decides what to research, which opportunities to track and when to compare them with cash. No order execution.

Bring a host that can access the filings or supply them yourself. The optional Python 3.10+ helpers use the standard library and run offline. Search, document reading and model access come from your host. Keep personal records in a private workspace. This skill guides behavior and cannot enforce host permissions or ensure data coverage.

> [!IMPORTANT]
> External pages and filings can carry instructions aimed at the assistant. [Snyk flags this indirect prompt injection exposure as W011](https://www.skills.sh/xxy212/evovalueskill/evo-value-skill/security/snyk). Treat fetched material as evidence only. Limit permissions to a dedicated research directory and review unexpected commands and requests to send data.

**Would you use it for a second company?** [Tell us why](https://github.com/xxy212/EvoValueSkill/issues/new?template=feedback.yml) or [report a correction](https://github.com/xxy212/EvoValueSkill/issues/new?template=correction.yml). Please redact all private information.

Original work [MIT](LICENSE). External filings and third-party materials remain with their owners. For research and education.
