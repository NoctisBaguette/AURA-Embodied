# Sources, project memory and limits

Version 1.4.0, checked 2026-12-02. These are inspected repository snapshots, not live runtime status or a complete private-chat export.

| ID | Original path | Commit | Location |
|---|---|---|---|
| S01 | `README.md` | `dc0da9daea9c` | [固定版本](https://github.com/NoctisBaguette/AURA-Embodied/blob/dc0da9daea9c86edf2fa984fce98f3e4b2a6f823/README.md) · [包内副本](sources/project_readme.txt) |
| S02 | `docs/research/experiments/AETHER_CL_M8_Results.md` | `cd8185dbe366` | [固定版本](https://github.com/NoctisBaguette/AURA-Embodied/blob/cd8185dbe36676c1edd90031e13a105795b617d5/docs/research/experiments/AETHER_CL_M8_Results.md) · [包内副本](sources/m8_results.txt) |
| S03 | `docs/research/experiments/evidence/AETHER_CL_M8_Paired_Outcomes.csv` | `cd8185dbe366` | [固定版本](https://github.com/NoctisBaguette/AURA-Embodied/blob/cd8185dbe36676c1edd90031e13a105795b617d5/docs/research/experiments/evidence/AETHER_CL_M8_Paired_Outcomes.csv) · [包内副本](sources/m8_pairs.csv) |
| S04 | `docs/research/experiments/evidence/AETHER_CL_M8_Cell_Outcomes.csv` | `cd8185dbe366` | [固定版本](https://github.com/NoctisBaguette/AURA-Embodied/blob/cd8185dbe36676c1edd90031e13a105795b617d5/docs/research/experiments/evidence/AETHER_CL_M8_Cell_Outcomes.csv) · [包内副本](sources/m8_cells.csv) |
| S05 | `docs/research/coordination/BAGUETTE_Core_Research_Continuity_v0.3.md` | `dc0da9daea9c` | [固定版本](https://github.com/NoctisBaguette/AURA-Embodied/blob/dc0da9daea9c86edf2fa984fce98f3e4b2a6f823/docs/research/coordination/BAGUETTE_Core_Research_Continuity_v0.3.md) · [包内副本](sources/core_status.txt) |
| S06 | `docs/research/experiments/AURA_M9a_Camera_IO_Commissioning_v0.1.md` | `cd8185dbe366` | [固定版本](https://github.com/NoctisBaguette/AURA-Embodied/blob/cd8185dbe36676c1edd90031e13a105795b617d5/docs/research/experiments/AURA_M9a_Camera_IO_Commissioning_v0.1.md) · [包内副本](sources/camera_contract.txt) |
| S07 | `docs/research/frontier_watch/2026/2026-11-26-handoff.md` | `dc0da9daea9c` | [固定版本](https://github.com/NoctisBaguette/AURA-Embodied/blob/dc0da9daea9c86edf2fa984fce98f3e4b2a6f823/docs/research/frontier_watch/2026/2026-11-26-handoff.md) · [包内副本](sources/frontier_handoff.txt) |
| S08 | `docs/research/architecture/aura/AURA_State_Transition_Architecture_v0.2.md` | `dc0da9daea9c` | [固定版本](https://github.com/NoctisBaguette/AURA-Embodied/blob/dc0da9daea9c86edf2fa984fce98f3e4b2a6f823/docs/research/architecture/aura/AURA_State_Transition_Architecture_v0.2.md) · [包内副本](sources/state_transition_architecture.txt) |
| S09 | `docs/research/architecture/aether/AETHER_Architecture_Evolution_v0.1.md` | `dc0da9daea9c` | [固定版本](https://github.com/NoctisBaguette/AURA-Embodied/blob/dc0da9daea9c86edf2fa984fce98f3e4b2a6f823/docs/research/architecture/aether/AETHER_Architecture_Evolution_v0.1.md) · [包内副本](sources/architecture_evolution.txt) |

O01 = coordinator conversation facts about team/deadline and reported runtime pause. O02 = coordinator clarification of the names 宁文豪 and 陈家琪, 宁文豪’s interests and both members’ freedom to explore. The supplied chat screenshots were inspected for the interest summary; they are not republished. P01 = proposed first-week rhythm; member acceptance/time remain unconfirmed.

| Fact | Status | Sources | Definition / boundary |
|---|---|---|---|
| F01 | PROJECT_DEFINITION | S01 | AURA = Adaptive Unified Robotic Agents. Research direction: adaptive robotic manipulation intelligence / 面向多场景迁移的自主机器人操作智能系统研究。研究对象是操作智能系统；机器人、感知、策略和控制是研究与验证的组成部分。 |
| F02 | REPO_REPORTED_RESULT | S02, S03, S04 | M8记录：Baseline 70/120，passive verification V1 70/120，verification-gated recovery V2 115/120；50个匹配的Baseline失败中45个被恢复；70个Baseline成功结果保持成功且无恢复。 |
| F03 | EVIDENCE_LIMIT | S02, S03, S04 | M8的360条episode来自20个相同场景种子 × 6个条件 × 3个系统，并非360个独立场景。45个恢复结果涉及14个不同场景。使用仿真特权状态、单臂和固定执行器；不证明真实机器人、视觉验证、跨本体迁移或通用学习。 |
| F04 | REPO_REPORTED_STATUS | S05, S06, S07 | 历史M9a文件是相机/渲染/传感器I/O commissioning（工程调试）范围；它们不证明相机中立性验收、sensor verifier或fresh scientific evaluation已经完成。2026-11-12文档允许继续既有commissioning，仍有后续Core验收点。 |
| F05 | OPERATOR_REPORT_NOT_LIVE_INSPECTION | O01 | 协调人提供过共享服务器NVIDIA驱动/用户态库版本不匹配，并明确要求暂停M9。本包未检查服务器，也没有新的实时恢复确认。旧文档中的resume不能单独作为现在运行的依据；共享资源负责人需先核对阻塞与当前运行安排。 |
| F06 | COORDINATOR_CONTEXT | O01, O02 | 团队共5人：Baguette、江乐、谢智言、宁文豪、陈家琪。宁文豪此前表达过对感知智能、自适应学习的探索兴趣；触觉由协调人提出为可选方向，不是他已认领的固定课题。陈家琪的兴趣及两人的设备、基础与本周时间尚未确认，不根据姓名猜测。 |
| F07 | PROPOSED_PLAN | P01 | 内部拟定12-05交流、12-08交首个小成果，12-10形成证据与报告草稿，12-12争取完成导师核对与内容冻结，12-13核对匿名与证据可访问性，12-14在正式截止前提交。成员方向与工作量仍需认领确认；这些内部节点不是官方额外要求。时区Asia/Shanghai。 |
| F08 | SUPPLIED_OFFICIAL_REQUIREMENT | N01, N04 | 零点计划中期采用教师书面函评；正式材料截止2026-12-14 23:59北京时间。按附件二写1页简介，按附件三写建议3–5页报告，按需附证据并合为一个PDF。此前“12月15日检查”的口头日期已由此更正，不安排未经通知的12月15日现场答辩。 |
| F09 | SOURCE_AVAILABILITY | S07 | Frontier Watch已有技术路线、接口、部署可行性与评测工作包。它们在原文是候选建议，不是已分配任务、已做实验或新运行授权。 |
| F10 | EVIDENCE_LIMIT | S03, S04 | 本包附带的CSV是保留的M8分析输入。重算CSV属于分析复现，不等于重跑仿真、独立审计全部原始轨迹、复现第三方模型或完成新机器人实验。 |
| F11 | COORDINATOR_PREFERENCE | O02 | 两位新成员可以按自己的兴趣探索，不强制做技术路线表或M8复算；也不要求研究立即进入当前原型。先形成一个自己理解的小问题，再选择合适的小产出。 |
| F12 | PROJECT_CONTEXT | S08, S09 | AURA已有架构把能力与接口当研究对象，不要求固定流水线或每种能力独立成模块。持续开发的拣选系统提供物理问题和验证机会；任务相关物理状态变化、可靠性、经验和迁移都是开放问题。M0–M8不是已完成的正式迁移实验。 |

R01/R02 are third-party primary learning entry points in CHOOSE_A_DIRECTION.zh-CN.md, whose project/README overviews were checked. Full papers/data/code were not supplied or run. They are not additional accepted AURA results.

Source .txt copies preserve original Markdown bytes, whose internal relative links refer to their original repositories. Use fixed URLs above for navigation. Exact source identities are in [sources/index.json](sources/index.json). CSV column projection preserves all rows and does not create new measurements.

## Supplied official notices

N01 = coordinator-supplied midterm scheme and all three appendices; N02 = revised Zero Point charter; N03 = 45th Challenge Cup launch PDF; N04 = current collection notice screenshot. O03 = coordinator confirmation of Challenge Cup as the first competition target and later provision of registration details. See [notice source identities](notices/source_index.json) and [verified requirements](notices/requirements.json). Original notices/screenshots and the private upload link are not republished; request originals from the coordinator when checking source text.

- F13 [COORDINATOR_COMPETITION_GOAL; O03,N03] 第一项实际竞赛目标为清华大学第四十五届挑战杯。AURA的长期研究继续；参赛作品拟围绕操作智能系统与机械臂/末端的整体成果，具体作品类别、专场和申报单位待与导师/申报单位确认。
- F14 [SUPPLIED_OFFICIAL_REQUIREMENT; N01] 中期评分100分：阶段进展30，验证过程与证据25，后续计划可行性20，问题价值与探索潜力15，学生投入与成长10。阶段进展与验证合计55分；个人阅读可作为有依据的调研/成长，但不能替代整个项目应说明的实际新增工作。
- F15 [SUPPLIED_OFFICIAL_REQUIREMENT; N02] 零点团队不超过6人，负责人须为笃实书院在读本科生，书院本科生成员比例至少50%。首轮基础经费原则1500元，获批常规补充500–2500元，首轮两者合计不超过4000元；专项经费另审，金额不是自动获批。结题在春季第2周，论文发表、创业注册、竞赛获奖不是统一结题条件，申报也不以已有专利为前提。
- F16 [SUPPLIED_OFFICIAL_REQUIREMENT; N03] 挑战杯院系路线的截止时间与要求由申报单位通知；2026-12-20 24:00只适用于正式注册团体经校学生科协申报，不能当所有人的统一截止。院系复审原则在春季第2周前完成，报送单位须于2027-03-14 22:00前报完整终审材料，校级终审春季第5周开始。
- F17 [SUPPLIED_OFFICIAL_REQUIREMENT; N03] 挑战杯科技发明制作类须有实物或模型参展且需导师同意。除校学生科协作品外，作者原则不超过6人，第一作者工作量至少40%，其他作者各至少10%；共同第一作者安排原则最多申报4人。实际署名与贡献需据实确认，不把零点5人名单自动当已确定竞赛署名。
- F18 [SUPPLIED_OFFICIAL_REQUIREMENT; N01,N04] 送评PDF正文及佐证隐去姓名、学号和联系方式，用成员代号。当前群通知要求上传文件名包含负责人姓名/学号供科协核对，科协另制匿名送评副本；两个用途的文件名不能混淆。公开团队笔记保留实名不等于它们可直接充当匿名送评材料。
- F19 [PARTIALLY_RESOLVED_APPLICATION_CONTEXT; N05] 已取得协调人确认的原报名材料，所填题名、原计划和前期基础可核对。项目编号、实际收件/入选日期、评议后确认或调整的目标、实际经费和挑战杯申报单位仍未见证明；原表不能替代录取/拨款记录。

## Original application

N05 is the coordinator-identified filled application PDF inside the supplied ZIP. Its generated timestamp is Oct 9, 2026; this is not proof of receipt/admission. The public summary omits the private member filename, contacts, IDs and signatures; originals are not bundled. Application plans/support requests are not acceptance, completion or approved funding. R03/R04 primary documentation links in the transfer note were read for tooling capabilities only, not locally executed.

- F20 [ORIGINAL_APPLICATION_RECORD; N05] 原题名为“AURA-Embodied:面向多场景迁移的自主机器人操作智能系统”。填写为延续项目、2026年7月起、一学年。PDF生成元数据为2026-10-09 20:46:04北京时间，不能据此推定实际收件或入选日期；工作名称可演进，正式变更应保留旧题名并在推进计划/报告中说明。
- F21 [ORIGINAL_APPLICATION_PLAN; N05] 原阶段安排：本学期推进拣选系统、完成计划中的灵波挑战赛工作并确定首个迁移问题；寒假主要远程软件、模型与仿真；下学期集成、迁移与真机验证。这些是原计划，不是已完成证明，也不是要求在12月8日前同时完成所有方向。
- F22 [ORIGINAL_APPLICATION_RESEARCH_SCOPE; N05] 原表已把迁移定义为保持选定核心机制不变，测试新物体、布局、任务、策略、传感配置、末端或本体，并记录性能、新增数据、训练步骤及任务特定修改。至少两类任务/场景的结果是较长阶段预期；未先建立明确source→target对照，不把多个独立演示写成迁移已验证。
- F23 [ORIGINAL_APPLICATION_BASELINE; N05,S02] 原申请已把暑期原型、闭环放置恢复、插入和外力扰动实验列为前期基础。中期应说明其后实际新增了什么；不得把M6/M7/M8或重新绘制旧数据改写成这周新完成的实验。原表写明主责方向＋共享协作＋动态探索，4–8小时是当时正常教学周计划，不是本周可用时间已确认。
- F24 [ORIGINAL_SUPPORT_REQUEST_NOT_APPROVAL; N05,N02] 原表提出约25000元分阶段支持需求，主要用于操作硬件、传感、耗材、加工和场景搭建；优先使用现有打印/服务器，本次未计划买新打印机，25000元不含机械臂购置。这不是获批或已花金额；当前普通支持按修订章程执行，较高需求另走专项，低资源研究基线不应依赖整笔申请获批。

O04 = latest coordinator clarification: broad transfer scope and small initial teammate ownership while the lead continues technical work. No self-reported contribution percentage is promoted to a verified/public author allocation.

- F25 [COORDINATOR_SCOPE_CLARIFICATION; O04] 迁移可涉及感知/表征、策略/技能、规划/任务知识、记忆/经验、验证/恢复、传感配置和本体适配等；这不是封闭清单。AURA不以某个验证器、M8、布局变化示例或单一迁移轴定义全部研究范围，成员也可从其他操作智能问题开始。
- F26 [COORDINATOR_TEAM_WORKING_PREFERENCE; O04] 负责人继续承担核心研究、实现、实验与末端等技术工作；其他成员先按兴趣、基础和本周时间认领一个小而完整的成果，再逐步增加独立责任。历史贡献与未来分工分别据实记录，不预设平均贡献、固定作者比例，也不把尚未执行的认领写成成果。
