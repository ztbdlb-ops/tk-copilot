<div align="center">

# TK顶级操盘手 · `tk-copilot`

**别再把几百页运营文档塞进吃灰的收藏夹——直接把美区 TikTok Shop 顶级操盘手编译进你的 AI。**

[![Agent Skill](https://img.shields.io/badge/Agent_Skill-SKILL.md-111111?style=for-the-badge)](./SKILL.md)
[![Modules](https://img.shields.io/badge/Playbooks-25_Modules-2563EB?style=for-the-badge)](#核心能力架构)
[![Scripts](https://img.shields.io/badge/Local_Tools-Zero_Dependency-10B981?style=for-the-badge)](#确定性本地计算引擎)
[![License: MIT](https://img.shields.io/badge/License-MIT-F59E0B?style=for-the-badge)](./LICENSE)

*一套为 **TikTok / TikTok Shop 美区短视频带货** 打造的端到端 AI Agent Skill。*  
*不是泛泛而谈的提示词合集，而是带路由、带判断阈值、带反例清单、带确定性计算脚本的**可执行运营系统**。*

</div>

---

## 为什么做 `tk-copilot`？

大多数做 TikTok 的人，用通用 AI 都会遇到三个死穴：

| 用通用 AI 问 TikTok | 装上 `tk-copilot` 之后 |
|---|---|
| 回答全是大白话套话：“多发优质内容、提升完播率” | **直接给可执行指令**：今天第几天、做哪 3 件事、通过标准是什么、没过下一步怎么切 |
| 不懂美区生态，号型、风控、GMV Max 归因全靠瞎编 | **按任务精准路由 25 份实战手册**：只加载当前场景，不浪费 Token，不胡说八道 |
| 算运费、算保本 ROAS、筛账号日志经常算错数 | **调用本地 Python 确定性脚本**：材积重、到仓价、保本 ROAS、24h 同窗自然流初筛零误差 |

---

## 核心能力架构

> **按需路由机制**：`SKILL.md` 作为中枢调度器，根据你的提问意图自动按需加载对应模块，覆盖 **「起号 → 选品 → 内容/AI分镜 → 店铺/达人 → 核算/GMV Max 投流」** 全链路闭环：

```text
用户问题 ──▶ SKILL.md 意图路由
               ├── 01. 起号与风控   (5 册) ──▶ 14 天日程 / 9 类号型风控 / 矩阵汰换 / 零播排查
               ├── 02. 选品与测品   (4 册) ──▶ 每日看榜 / 差评反推新品 / 跟品换品 / 加量阈值
               ├── 03. 内容与 AI    (7 册) ──▶ UGC 触感 / 功能快切 / 实拍 KOC / 英西口播 / Seedance 2.0 分镜 / 爆款反推 / 审片
               ├── 04. 店铺与达人   (5 册) ──▶ 开店履约 / 链接承接 / 达人建联 / 分账授权 / 团队提成与带教
               └── 05. 核算与投流   (4 册) ──▶ 头尾程与保本 / 转化漏斗 / GMV Max 决策单 / 归因与加热排雷
                                   +
               └── 确定性本地引擎   (2 脚本) ─▶ scripts/account.py（打卡+筛号） & scripts/math_shop.py（运费+利润+ROAS）
```

<details>
<summary><b>展开查看全部 25 份实战模块清单</b></summary>

| 领域 | 模块文件 | 核心交付内容 |
|---|---|---|
| **起号与风控** | `account.md` · `accounts-market.md` · `launch.md` · `screen.md` · `issues.md` | 账号定位、设备环境与 9 类橱窗号风控对比、D1–D14 单号日程、同窗自然流筛号规则、零播/掉量排查 |
| **选品与测品** | `radar.md` · `sourcing.md` · `strategy.md` · `pilot.md` | 每日看榜顺序、节庆备货倒排、差评反推新品、追热点 vs 换角度判断、小团队测品加量信号 |
| **内容与 AI** | `ugc.md` · `cut.md` · `shoot.md` · `voice.md` · `prompt.md` · `reverse.md` · `review.md` | 礼物/触感两段式 UGC、功能快切三图法、真人 KOC 收割、英西语钩子与剪辑节奏、Seedance 2.0 提示词工作台、爆款九镜反推、废片与合规审片 |
| **店铺与达人** | `shop.md` · `listing.md` · `creators.md` · `affiliate.md` · `team.md` | 本土/跨境履约与分仓测算、高转化链接承接、达人筛选寄样、TAP/MCN 分账授权核对、组长制带教与回款激励 |
| **核算与投流** | `economics.md` · `funnel.md` · `ads.md` · `adlab.md` | 空派/海运材积重与单单净利、内容/链接归因排查、GMV Max 冷启动/扩量/预算上限决策、Creative Boost 排雷 |

</details>

---

## 30 秒接入你的 AI

支持所有兼容 `SKILL.md` 规范的 AI Agent（**Antigravity / Codex / Claude Code / Cursor** 等）：

```bash
# 1. 克隆到 Antigravity Skills 目录
git clone https://github.com/ztbdlb-ops/tk-copilot.git ~/.gemini/config/skills/tk-copilot

# 或克隆到 Codex Skills 目录
git clone https://github.com/ztbdlb-ops/tk-copilot.git ~/.codex/skills/tk-copilot
```

> Windows PowerShell 用户将 `~` 替换为 `$HOME`（如 `$HOME\.gemini\config\skills\tk-copilot`）即可。

---

## 真实场景怎么问？

装好后，直接把你正在卡壳的业务丢给它：

```text
用 tk-copilot：今天是美区新号养号第 1 天，卖冬季保暖手套，告诉我今天具体做哪 3 件事、第一条视频英文开头怎么写。
```

```text
用 tk-copilot：我有一款便携高压喷头，帮我用功能快切三图法写一套 15 秒美区带货分镜 + Seedance 2.0 提示词，并标出哪些画面容易成废片。
```

```text
用 tk-copilot：售价 $24.99、到仓成本 $3.2、尾程 $4.8、操作费 $0.5、平台费 $1.5、达人佣金 $3.75、损耗 $0.8，帮我算保本 ROAS 和允许的最高 CPA。
```

```text
用 tk-copilot：GMV Max 跑了 3 天全案几乎没消耗，素材只有 4 条，按排查顺序告诉我先查什么、什么时候止损。
```

---

## 确定性本地计算引擎

不靠大模型“心算”，内置 2 个零外部依赖、零联网的 Python 工具（Python 3.9+）：

```bash
# 1. 抽取第 N 天起号任务卡（支持 1–14）
python scripts/account.py day 1

# 2. 按 24 小时自然流窗口批量初筛账号日志（过滤异常态、自动判定主测候选/连续零播）
python scripts/account.py check assets/account-log.csv --hours 24

# 3. 精准核算单单净利、保本 ROAS 与安全 CPA 上限
python scripts/math_shop.py unit \
  --price 24.99 --landed 3.2 --last 4.8 --handling 0.5 \
  --fee 1.5 --commission 3.75 --loss 0.8 --other 0

# 4. 核算空派/快递材积重与单件到仓美元成本
python scripts/math_shop.py freight \
  --cm 50 40 30 --kg 17 --divisor 6000 --qty 144 \
  --cny-kg 48 --cny-item 12 --cny-extra 0 --fx 7.2
```

---

## 仓库结构

```text
tk-copilot/
├── SKILL.md                # 总控路由与交付纪律
├── agents/openai.yaml      # Agent 客户端展示元数据
├── assets/account-log.csv  # 账号筛号日志标准模板
├── references/             # 25 份按需加载的实战参考手册
└── scripts/
    ├── account.py          # 14 天日程查询 & 自然流同窗筛号引擎
    └── math_shop.py        # 头尾程 / 单品净利 / 保本 ROAS / 预算 / 漏斗计算引擎
```

---

## 合规与免责声明

本项目用于 TikTok / TikTok Shop 电商运营工作流学习与实战推演参考。所有示例数值均属行业经验模型，不构成收益保证或平台政策承诺。账号资格、费率、实名规则、广告归因与内容审核政策持续动态更新，请始终以目标站点官方后台与最新服务条款为准，坚持合规经营。

## License

Released under the [MIT License](./LICENSE). 如果这套操盘手 Skill 帮你省了试错费，欢迎点一颗 **Star**。
