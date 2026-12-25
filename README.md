<div align="center">

# TK顶级操盘手 · `tk-copilot`

**把美区 TikTok Shop 全链路运营体系，编译成一个可直接上岗的 AI Agent Skill。**

[![Agent Skill](https://img.shields.io/badge/Agent_Skill-SKILL.md-111111?style=for-the-badge)](./SKILL.md)
[![Modules](https://img.shields.io/badge/Playbooks-25_Modules-2563EB?style=for-the-badge)](#一全链路能力框架5-大模块--25-份实战手册)
[![Scripts](https://img.shields.io/badge/Local_Engines-2_Python_Scripts-10B981?style=for-the-badge)](#二确定性本地脚本引擎2-个零依赖工具)
[![License: MIT](https://img.shields.io/badge/License-MIT-F59E0B?style=for-the-badge)](./LICENSE)

*面向 **TikTok / TikTok Shop 美区短视频带货** 的端到端实战操作系统。*  
*不塞几万字大杂烩，而是通过 `SKILL.md` 按任务自动路由 25 份结构化实战手册 + 2 个本地确定性 Python 计算引擎。*

</div>

---

## 核心设计：为什么它不像普通 Prompt？

| 维度 | 普通 AI 对话 / 提示词合集 | `tk-copilot`（TK顶级操盘手） |
|---|---|---|
| **调用方式** | 把一大段提示词硬塞进窗口，Token 浪费且重点失焦 | **`SKILL.md` 意图路由**：问起号只读起号模块，问投流只读 GMV Max 模块 |
| **输出质量** | 泛泛而谈：“多拍优质内容、提升完播率” | **直接给可执行方案**：今日动作、秒段分镜、判断阈值、反例红线与止损条件 |
| **算账与筛号** | 大模型“心算”运费、ROAS、筛号数据经常算错 | **本地 Python 确定性引擎**：材积重、保本 ROAS、24h 同窗自然流初筛零误差 |

---

## 一、全链路能力框架（5 大模块 · 25 份实战手册）

```text
tk-copilot/
├── SKILL.md                    # 总控路由中枢：识别角色与任务 → 按需加载手册 → 统一交付纪律
├── agents/openai.yaml          # Agent 客户端展示元数据
├── assets/account-log.csv      # 账号每日数据日志标准模板
├── references/                 # 5 大业务领域 · 25 份独立实战手册（按需加载）
│   ├── [01 起号与风控 · 5 册]   account · accounts-market · launch · screen · issues
│   ├── [02 选品与测品 · 4 册]   radar · sourcing · strategy · pilot
│   ├── [03 内容与 AI  · 7 册]   ugc · cut · shoot · voice · prompt · reverse · review
│   ├── [04 店铺与达人 · 5 册]   shop · listing · creators · affiliate · team
│   └── [05 核算与投流 · 4 册]   economics · funnel · ads · adlab
└── scripts/                    # 2 个本地零依赖 Python 计算引擎
    ├── account.py              # 14 天起号打卡卡片 + 24h 同窗自然流自动筛号
    └── math_shop.py            # 头尾程材积重 / 单品净利 / 保本 ROAS / 预算 / 漏斗核算
```

### 模块 1：起号、账号生态与风控排查（5 册）
| 手册文件 | 核心解决的问题 |
|---|---|
| `references/account.md` | 账号定位、角色分工、自营入口与新链接测素材节奏、渠道绑定原则 |
| `references/accounts-market.md` | 真机 vs 云手机、环境 4 项基础设定、9 类常见橱窗号风控与转化对比、防关联 5 条纪律、矩阵淘汰线与倒三角流量池模型 |
| `references/launch.md` | **D1–D14 逐日单号起号与测素材日程**（每天的具体动作、产物、通过标准与未通过下一步） |
| `references/screen.md` | 账号养好没的保守筛号判准、同窗自然流对比逻辑、如何用日志判断「主测候选」還是「止损弃号」 |
| `references/issues.md` | 零播、掉量、单条不获推荐、老号重启与账号受限的标准排查顺序 |

### 模块 2：每日看榜、选品备货与测品加量（4 册）
| 手册文件 | 核心解决的问题 |
|---|---|
| `references/radar.md` | 每日看榜与巡查标准次序（发现视频、新品筛选口径、间隔两小时同链接快照追踪增量） |
| `references/sourcing.md` | 选品、跟品、节庆备货倒排、起订量与毛利参考、**从低星差评反推新品改款机会** |
| `references/strategy.md` | 什么时候追近期成交、什么时候找新品或换切入角度（先发优势与同质片密度判断） |
| `references/pilot.md` | 小团队低成本测品流程：区分「需求 / 点击 / 承接」三层问题与值得加量的成交信号 |

### 模块 3：爆款内容、AI 分镜（Seedance 2.0）与审片（7 册）
| 手册文件 | 核心解决的问题 |
|---|---|
| `references/ugc.md` | 情绪、礼盒、触感类原生 UGC 两段式结构（使用者反应 + 解疑证据，含浴球/捏捏优化思路） |
| `references/cut.md` | **功能快切三图法**（瓶身 / 处理前 / 处理后）、6 秒素材取 3 秒节奏与跨商品结构迁移 |
| `references/shoot.md` | 真人实拍与 KOC「收割型」短片脚本、数字人风险避坑、桌面快测与素材归档规范 |
| `references/voice.md` | 情绪→产品→行动口播公式、美区英西语钩子设计、先声后画与剪辑停顿节奏 |
| `references/prompt.md` | **Seedance 2.0 全能参考提示词工作台**、镜头控制写法、常见生成翻車修错与低成本一致性锁定 |
| `references/reverse.md` | 爆款参考片「九镜逆向拆解」流程：把对标爆款分段转化成可复用的自研提示词 |
| `references/review.md` | 拆別人的片与审自己的片：时间码拆解、物理因果/回弹/水柱断裂等高发废片检查与发布自查 |

### 模块 4：店铺履约、达人合作与团队带教（5 册）
| 手册文件 | 核心解决的问题 |
|---|---|
| `references/shop.md` | 美区本土/跨境店铺履约要点、包装试寄损耗核对、分仓成本与库存预售原则 |
| `references/listing.md` | 商品链接承接优化、英西语同脚本对照测试、夸大功效反例与合规更正 |
| `references/creators.md` | 达人建联、寄样筛选优先级、原片交付/二剪/肖像声音/付费推广权利切分 |
| `references/affiliate.md` | 达人选链接、TAP/MCN/CAP 合作权责核对、公开/定向/广告佣金去重分账表 |
| `references/team.md` | 放量团队组长制分工（1 组长配 6–8 运营）、老带新验收标准、两种回款提成与保底模型 |

### 模块 5：单品核算、漏斗诊断与 GMV Max 投流（4 册）
| 手册文件 | 核心解决的问题 |
|---|---|
| `references/economics.md` | 头程空派/海运材积重公式、单单净利结构、保本 ROAS 与安全 CPA 上限验算 |
| `references/funnel.md` | 「内容带来曝光，链接承接成交」症状回溯漏斗：优先查哪一项、用什麼数据推翻假设 |
| `references/ads.md` | **GMV Max 决策单**：冷启动测试、稳定期扩量、预算上限预留空间、全案无量与单支加热排查 |
| `references/adlab.md` | 曝光预期价值模型、2 秒/6 秒留存诊断、自然单与广告归因去重、最大投放量与 Creative Boost 排雷 |

---

## 二、确定性本地脚本引擎（2 个零依赖工具）

所有计算均在本地 Python 3.9+ 运行（**无第三方依赖、无需联网**），彻底避免大模型算错数：

```bash
# 1. 抽取第 N 天起号任务卡（支持 1–14 天）
python scripts/account.py day 1

# 2. 按 24 小时自然流窗口批量初筛账号日志（自动过滤异常状态，输出「主测候选 / 连续零播 / 补样」）
python scripts/account.py check assets/account-log.csv --hours 24

# 3. 精准核算单单净利、保本 ROAS 与允许的最高 CPA
python scripts/math_shop.py unit \
  --price 24.99 --landed 3.2 --last 4.8 --handling 0.5 \
  --fee 1.5 --commission 3.75 --loss 0.8 --other 0

# 4. 核算空派/快递材积重与单件到仓美元成本
python scripts/math_shop.py freight \
  --cm 50 40 30 --kg 17 --divisor 6000 --qty 144 \
  --cny-kg 48 --cny-item 12 --cny-extra 0 --fx 7.2

# 5. 核算 GMV Max 预算上限与漏斗转化指标
python scripts/math_shop.py budget --gmv 5000 --roas 5 --factor 1.2 --cap 900
python scripts/math_shop.py funnel --impressions 50000 --clicks 1200 --orders 45 --sales 1125 --spend 300
```

---

## 三、30 秒安装接入

支持所有兼容 `SKILL.md` 规范的 AI Agent（**Antigravity / Codex / Claude Code / Cursor** 等）：

```bash
# 克隆到 Antigravity Skills 目录
git clone https://github.com/ztbdlb-ops/tk-copilot.git ~/.gemini/config/skills/tk-copilot

# 或克隆到 Codex Skills 目录
git clone https://github.com/ztbdlb-ops/tk-copilot.git ~/.codex/skills/tk-copilot
```

> Windows PowerShell 用户将 `~` 替换为 `$HOME`（如 `$HOME\.gemini\config\skills\tk-copilot`）即可。

---

## 四、直接这样问它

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

## 合规与免责声明

本项目用于 TikTok / TikTok Shop 电商运营工作流学习与实战推演参考。所有示例数值均属行业经验模型，不构成收益保证或平台政策承诺。账号资格、费率、实名规则、广告归因与内容审核政策持续动态更新，请始终以目标站点官方后台与最新服务条款为准，坚持合规经营。

## License

Released under the [MIT License](./LICENSE). 如果这套框架对你有帮助，欢迎点一颗 **Star**。
