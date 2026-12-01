# Sources, project memory and limits

Version 1.1.1, checked 2026-12-02. These are inspected repository snapshots, not live runtime status or a complete private-chat export.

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
| F07 | PROPOSED_PLAN | P01 | 拟定2026-12-02至12-08为第一周，12-05检查进度，12-08交付；12-09至12-14用于整合与准备。成员分工与工作量待认领，不表示大家已经接受安排。时区Asia/Shanghai。 |
| F08 | COORDINATOR_REPORTED_DEADLINE | O01 | 协调人报告中期检查日期为2026-12-15。本包未取得正式通知或零点计划评分细则，不能保证某组产出已满足正式要求。 |
| F09 | SOURCE_AVAILABILITY | S07 | Frontier Watch已有技术路线、接口、部署可行性与评测工作包。它们在原文是候选建议，不是已分配任务、已做实验或新运行授权。 |
| F10 | EVIDENCE_LIMIT | S03, S04 | 本包附带的CSV是保留的M8分析输入。重算CSV属于分析复现，不等于重跑仿真、独立审计全部原始轨迹、复现第三方模型或完成新机器人实验。 |
| F11 | COORDINATOR_PREFERENCE | O02 | 两位新成员可以按自己的兴趣探索，不强制做技术路线表或M8复算；也不要求研究立即进入当前原型。先形成一个自己理解的小问题，再选择合适的小产出。 |
| F12 | PROJECT_CONTEXT | S08, S09 | AURA已有架构把能力与接口当研究对象，不要求固定流水线或每种能力独立成模块。持续开发的拣选系统提供物理问题和验证机会；任务相关物理状态变化、可靠性、经验和迁移都是开放问题。M0–M8不是已完成的正式迁移实验。 |

R01/R02 are third-party primary learning entry points in CHOOSE_A_DIRECTION.zh-CN.md, whose project/README overviews were checked. Full papers/data/code were not supplied or run. They are not additional accepted AURA results.

Source .txt copies preserve original Markdown bytes, whose internal relative links refer to their original repositories. Use fixed URLs above for navigation. Exact source identities are in [sources/index.json](sources/index.json). CSV column projection preserves all rows and does not create new measurements.
