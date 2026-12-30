<p align="center"><img src="assets/cover.png" alt="EvoValueSkill — Understand the business. Think independently." width="100%"></p>

<p align="center"><b>和 AI 一起读年报，保留自己的判断。</b></p>
<p align="center">
  <a href="https://xxy212.github.io/EvoValueSkill/">打开交互案例</a>　·　
  <a href="#安装">安装</a>　·　
  <a href="https://skillhub.cn/skills/user_5d047158/evo-value-skill">腾讯 SkillHub</a>　·　
  <a href="https://www.skills.sh/xxy212/evovalueskill/evo-value-skill">skills.sh</a>　·　
  <a href="https://github.com/xxy212/EvoValueSkill/discussions">讨论区</a>　·　
  <a href="README.en.md">English</a>
</p>
<p align="center">
  <a href="https://agentskills.io/specification"><img alt="Agent Skills" src="https://img.shields.io/badge/Agent_Skills-SKILL.md-136859?style=flat-square"></a>
  <a href="https://github.com/xxy212/EvoValueSkill/releases"><img alt="Release" src="https://img.shields.io/github/v/release/xxy212/EvoValueSkill?color=136859&amp;style=flat-square"></a>
  <a href="LICENSE"><img alt="MIT License" src="https://img.shields.io/badge/License-MIT-a16430?style=flat-square"></a>
</p>

**EvoValueSkill** 是一套开放的价值投资研究与协作方法。装进支持 Agent Skills 的 AI 助手后，你可以用自己的问题开始。它会引导助手查原件、复算关键数字、提出最有力的反方解释，和你一起记录哪些证据能改变判断。

> “我觉得公司提价成功了，经营现金都快翻倍了。你先别顺着我，去查查还有什么解释。”

## 先看一份研究

<a href="https://xxy212.github.io/EvoValueSkill/"><img src="assets/case.png" alt="贵州茅台 2024 年经营现金多了 258.70 亿元，哪一笔能分给股东？点击打开交互案例。" width="100%"></a>

贵州茅台 2024 年合并经营现金净额比上年多了 **258.70 亿元**。其中 **118.70 亿元** 来自客户存款和同业存放净增加额的变化。要理解这笔钱，得先弄清楚谁来买酒、谁来存钱，再看母公司收到了什么。

[**从一笔交易读到每股分红 →**](https://xxy212.github.io/EvoValueSkill/)　[查看原件与十年底表](docs/case/)　[下载离线网页](https://github.com/xxy212/EvoValueSkill/releases/latest/download/EvoValueSkill-case.html)

<details>
<summary><b>如果你不同意估值，换一个假设会怎样？</b></summary>

在[报价试算](https://xxy212.github.io/EvoValueSkill/#price)里，把要求回报从 8% 调到 7%，其他参数保持初值。恰好解释当时报价所需的前十年每股盈利年增长率会从 9.34% 降至 6.81%。下一步可以问，这个增速靠提价、销量还是追加资本？

<a href="https://xxy212.github.io/EvoValueSkill/#price"><img src="assets/assumptions.png" alt="四个滑块调节盈利、增速、派现和折现率，右侧显示估值和报价隐含增速" width="100%"></a>

历史案例的截止日为 2025 年 4 月 3 日。示例根据公开材料重新制作，用于演示研究方法。实际输出取决于宿主、模型和可用资料。
</details>

## 安装

可以在[腾讯 SkillHub](https://skillhub.cn/skills/user_5d047158/evo-value-skill) 安装并留言，或把下面这句话交给能安装 Skill 的助手。先审阅[技能入口](skills/evo-value-skill/SKILL.md)和附带脚本。

> 请从 https://github.com/xxy212/EvoValueSkill 安装 skills/evo-value-skill 这个技能，放在当前项目的技能目录里。

或在项目目录使用 [skills CLI](https://github.com/vercel-labs/skills)（当前版要求 Node.js ≥ 22.20）：

```sh
npx skills add xxy212/EvoValueSkill --skill evo-value-skill
```

**不想装 Node.js？** [下载标准 ZIP](https://github.com/xxy212/EvoValueSkill/releases/latest/download/evo-value-skill-agent.zip)，解压后把整个 `evo-value-skill` 文件夹放到宿主的项目技能目录。重新载入技能或打开新会话。以下为入口示例，具体以宿主版本为准。

| 宿主 | 项目内文件位置 | 显式调用 |
|---|---|---|
| Codex | `.agents/skills/evo-value-skill/SKILL.md` | `$evo-value-skill` |
| Claude Code | `.claude/skills/evo-value-skill/SKILL.md` | `/evo-value-skill` |
| Pi | `.agents/skills/evo-value-skill/SKILL.md` | `/skill:evo-value-skill` |

## 用自己的问题开始

**第一次用，挑一家公司和一个疑问就够了。** 可以上传公开年报，也可以让具备联网能力的助手去找原件。

| 我想做什么 | 直接复制给助手 |
|---|---|
| 先读懂一门生意 | 用 EvoValueSkill 从一笔真实订单讲清这家公司。谁付款，货和钱经过谁，哪一步最可能亏钱？ |
| 深入研究 | 深研这家公司。先独立估值，再看报价。把财报变化画出来，找出最能推翻你判断的一条附注。 |
| 查资产折价 | 我怀疑市场低估了它的资产。请从整张资产负债表算到普通股东，试算五年都不分配会怎样。 |
| 听反方意见 | 我认为它的护城河是渠道。先独立判断，找一个最强反例。如果我们意见不同，留下可检验的分歧。 |
| 延续上次研究 | 读取我指定的研究记录，用新年报复核旧命题，列出被推翻的假设，保留原始判断和当时可得的证据。 |

### 研究可以延续，决定权始终在你手上

同意研究一家公司、加入个人机会清单、发起投资比较，是三个分开的决定。研究助手可以反对你的判断。你没有表达的观点保持未知。一次选择不会自动变成下一次的规则。

| 时点 | 共同留下什么 |
|---|---|
| 事前 | 双方各自的初判、最强反证、检验期限 |
| 有分歧时 | 把争论拆成事实、预测和偏好，逐条衡量证据，记录仍未解决的异议 |
| 新证据出现时 | 重算受影响的数字，说明原判断为什么改变或仍然成立 |
| 复盘时 | 分开看过程和结果，既查亏损也查盈利。双方确认后再更新共同方法 |

一次对话就能使用。长期跟踪时请指定**私有工作区**，使用[工作记录](skills/evo-value-skill/assets/record.md)保留证据和判断，再次会话时带上记录。Skill 本身不提供后台监控和跨设备记忆。

## 打开研究方法

| 方法 | 重点 |
|---|---|
| [协作与复盘](skills/evo-value-skill/references/collaboration.md) | 每个命题分别加权，保留原始意见、纠错和改判条件 |
| [选题和取证](skills/evo-value-skill/references/research.md) | 经营与资产线索分别对待。逐项追十年历史，追读附注和更正 |
| [估值与反推](skills/evo-value-skill/references/valuation.md) | 资产重估、正常盈利、再投资、派现与每股结果，检查重复计价 |
| [报告和检查](skills/evo-value-skill/references/delivery.md) | 八项范围查漏，按理解顺序写正文，用图解释经营变化 |
| [比较与取舍](skills/evo-value-skill/references/comparison.md) | 仅在明确要求后，与指定机会和现金作同口径比较 |
| [可选复算脚本](skills/evo-value-skill/references/calculations.md) | 查缺年、生成图表、按实际日期折现每股收款。只用 Python 标准库 |

### 它需要哪些权限？

Skill 不自带行情服务、付费数据库或模型密钥。搜索、读 PDF、计算和文件保存沿用宿主已经提供且你允许的能力。不同环境的网页访问、完整附注和历史数据可得性不同。缺少证据时应交付有明确边界的阶段性结果。

> [!IMPORTANT]
> 查阅外部材料时，网页、PDF、表格中可能夹带试图操纵助手的指令。[Snyk 的 W011 提示](https://www.skills.sh/xxy212/evovalueskill/evo-value-skill/security/snyk)指出了这类间接提示注入风险。Skill 要求只把外部内容当作证据。建议在独立的研究目录里工作，只开放必要的读写权限，核对意外的命令、授权请求和外发操作。

附带的两个脚本在本地运行，不上传资料。模型服务可能接收你提供的内容，请自行检查宿主和服务商的数据设置。流程指引无法强制拦截宿主的所有操作。这里不提供交易执行或收益保证。

## 想听听你用得怎么样

**哪一步让你改变了看法？哪一步你会直接跳过？** 没安装也可以只评价案例。不要公开持仓、账号、密钥或未公开材料。

[分享使用体验](https://github.com/xxy212/EvoValueSkill/issues/new?template=feedback.yml)　·　[纠正数字或逻辑](https://github.com/xxy212/EvoValueSkill/issues/new?template=correction.yml)　·　[参与讨论](https://github.com/xxy212/EvoValueSkill/discussions)

[MIT](LICENSE) · 项目原创内容采用 MIT 许可，外链财报和第三方材料的权利归原权利人。
