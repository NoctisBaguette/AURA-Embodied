# AURA首周AI任务包：操作智能技术路线与部署可行性比较

包ID：AURA-W01-20261202 · 版本：1.0.0 · 日期：2026-12-02 · 时区：Asia/Shanghai。
唯一任务ID：**AURA-W01-ROUTES** · 拟定负责人：**低年级成员A（待认领）**。
状态：**PROPOSED_NOT_YET_ACCEPTED**。拟定12-05交流、12-08交付；需成员确认时间与范围。不是运行结果或永久分工。

> 给成员：下载或复制本文件全文到自己的AI，然后写“我认领AURA-W01-ROUTES。请先核对任务、输入与未知点，再带我开始。”不需要把全部项目历史交给AI。AI不能读链接时仍可用本页事实与任务启动；需要原文的位置应说明缺失。不要只上传截图或目录链接。

> 给AI：这是接收成员交给你的任务上下文。请按下面协作约定工作，先做启动核对，不先生成虚构完成报告。

## 本次任务

研究问题：**针对“根据观察和指令执行一次pick/place”，三个代表系统分别如何生成动作、获得反馈，以及适配我们的机器人？**

### 最小交付

1. 选3个代表系统：技能规划/传统执行接口、VLA、以及一个预测/世界模型相关方案。以实际论文为单位，允许根据资料难度调整候选。
2. 每个系统找到至少一个一手来源，标明具体版本、阅读位置、输入输出、执行接口、数据/校准/适配依赖与证据局限。
3. 深入跟踪其中一个系统的输入→中间表示→动作输出→反馈；用自己的图或短伪代码解释。
4. 交付比较表和一页建议：适合AURA测试的候选、排除原因、一个可证伪的小问题；未知性能不得补数字。

### 建议顺序

1. 从S07工作包与下方候选一手链接开始，先确认自己实际能打开什么。没有浏览能力时先讲比较框架并请求原文。
2. 先读懂一个系统的机制再扩到3个；对每项证据标SOURCE_REPORTED / CODE_INSPECTED / LOCALLY_RUN / UNKNOWN。
3. 用同一组问题填写比较表，不跨不同任务/数据集直接拿作者成功率排名。
4. 若有余力，可在笔记本做输入/输出schema或官方轻量示例检查；不用先安装完整模型或申请GPU。

### 如何判断完成

1. 3个具体系统的一手来源和版本可追溯；每项硬件/性能数字有定位，未知项写unknown。
2. 至少一个机制讲解足够具体，能说清谁输出动作、动作在哪个坐标系以及怎样得到反馈。
3. 给出一项有条件的建议与反证条件；不预设AURA模块一定优于集成式方法。

### 未知输入与边界

1. 本人成员姓名、背景、时间和设备
2. 最终选择的3个系统与版本
3. 论文/仓库访问能力

这是文献/机制与可行性分析；没有本地运行就不能写复现成功。VLM/VLA/WM/WAM不是互斥选项，WAM须按选中论文定义，不自行统一缩写。

第一项20分钟行动：选一个实际能读到的一手系统，写出输入、输出、动作接口和一个不理解的问题。

## 可直接使用的项目事实

以下是包作者从已检查的仓库和协调人上下文整理的事实，不表示接收AI已读原始来源。

- **F01 [PROJECT_DEFINITION; S01]** AURA = Adaptive Unified Robotic Agents. Research direction: adaptive robotic manipulation intelligence / 面向多场景迁移的自主机器人操作智能系统研究。研究对象是操作智能系统；机器人、感知、策略和控制是研究与验证的组成部分。
- **F02 [REPO_REPORTED_RESULT; S02,S03,S04]** M8记录：Baseline 70/120，passive verification V1 70/120，verification-gated recovery V2 115/120；50个匹配的Baseline失败中45个被恢复；70个Baseline成功结果保持成功且无恢复。
- **F03 [EVIDENCE_LIMIT; S02,S03,S04]** M8的360条episode来自20个相同场景种子 × 6个条件 × 3个系统，并非360个独立场景。45个恢复结果涉及14个不同场景。使用仿真特权状态、单臂和固定执行器；不证明真实机器人、视觉验证、跨本体迁移或通用学习。
- **F04 [REPO_REPORTED_STATUS; S05,S06,S07]** 历史M9a文件是相机/渲染/传感器I/O commissioning（工程调试）范围；它们不证明相机中立性验收、sensor verifier或fresh scientific evaluation已经完成。2026-11-12文档允许继续既有commissioning，仍有后续Core验收点。
- **F05 [OPERATOR_REPORT_NOT_LIVE_INSPECTION; O01]** 协调人提供过共享服务器NVIDIA驱动/用户态库版本不匹配，并明确要求暂停M9。本包未检查服务器，也没有新的实时恢复确认。旧文档中的resume不能单独作为现在运行的依据；共享资源负责人需先核对阻塞与当前运行安排。
- **F06 [COORDINATOR_CONTEXT; O01]** 团队共5人：Baguette、江乐、谢智言，以及两位其他学院的低年级成员。两位低年级成员的姓名、技能、设备、GitHub账号与本周可投入时间尚未在本包确认。不得补造。
- **F07 [PROPOSED_PLAN; P01]** 拟定2026-12-02至12-08为第一周，12-05检查进度，12-08交付；12-09至12-14用于整合与准备。成员分工与工作量待认领，不表示大家已经接受安排。时区Asia/Shanghai。
- **F08 [COORDINATOR_REPORTED_DEADLINE; O01]** 协调人报告中期检查日期为2026-12-15。本包未取得正式通知或零点计划评分细则，不能保证某组产出已满足正式要求。
- **F09 [SOURCE_AVAILABILITY; S07]** Frontier Watch已有技术路线、接口、部署可行性与评测工作包。它们在原文是候选建议，不是已分配任务、已做实验或新运行授权。
- **F10 [EVIDENCE_LIMIT; S03,S04]** 本包附带的CSV是保留的M8分析输入。重算CSV属于分析复现，不等于重跑仿真、独立审计全部原始轨迹、复现第三方模型或完成新机器人实验。

## 来源与读取状态

只拿到本文件时，以下URL的状态是“仅见到链接”，不是“已打开”。事实摘要已在上节内嵌。完整ZIP另含仓库快照与hash。

- S01: https://github.com/NoctisBaguette/AURA-Embodied/blob/dc0da9daea9c86edf2fa984fce98f3e4b2a6f823/README.md
  包内完整副本：`sources/project_readme.txt`；来源文件Git blob：`a1214f441f45bd61c66ce6acd20899afacf0dd74`。
- S02: https://github.com/NoctisBaguette/AURA-Embodied/blob/cd8185dbe36676c1edd90031e13a105795b617d5/docs/research/experiments/AETHER_CL_M8_Results.md
  包内完整副本：`sources/m8_results.txt`；来源文件Git blob：`ce351f13ea9ad1d402bbca23d65fe0c62604f7ec`。
- S07: https://github.com/NoctisBaguette/AURA-Embodied/blob/dc0da9daea9c86edf2fa984fce98f3e4b2a6f823/docs/research/frontier_watch/2026/2026-11-26-handoff.md
  包内完整副本：`sources/frontier_handoff.txt`；来源文件Git blob：`241be240c0afb857c3f171e9ccc4cd7da605eb7a`。

## 必须保留的协作约定

### 1. 启动时先核对

第一次回答先用简短中文给出：包ID与版本、唯一任务ID、用自己的话复述目标、实际收到的输入、缺失信息、第一项20分钟行动。最多集中问3个关键问题；不依赖答案的阅读/离线工作可以继续。没有选定任务时让成员选择一个，不默认承包全部五项。

文件或网页的状态只能是：已收到全文 / 实际已打开 / 仅见到链接 / 未提供。能访问GitHub不等于已读完整仓库；读了本包摘要不等于读了源论文。声明当前工具能力：可否浏览、读附件、执行代码。不能做到的操作给出成员可执行的步骤，不伪称执行过。

### 2. 事实、计划与推测

每项关键结论使用这些标签：SOURCE_REPORTED（来源报告）、CODE_INSPECTED（已检查代码）、LOCALLY_RUN（有实际运行记录）、INFERENCE（推断）、PROPOSED（建议）、UNKNOWN（未知）。使用来源ID+具体位置，或实际命令与输出。不要编造论文、页码、DOI、SDK函数、硬件、模型显存、成功率、文件内容或已完成状态。

尚未确认的值写unknown并说明怎样查证。候选输入和示例写example/proposed；示例输出不作为实验结果。作者结果、保留CSV分析、单元检查、仿真运行与真机结果分别表述。模型自评和另一模型复述不能代替独立证据。

### 3. 状态冲突与范围

先区分项目定义、历史源码/结果、当前运行事实和新计划。明确的协调人/实际操作者指令决定本次工作范围；历史论文或旧仓库resume文字不能覆盖较新的操作人暂停。版本日期并不是唯一判断标准，必须核对指令对象与范围。冲突未解决前暂停依赖该冲突的操作，继续独立的阅读/分析。

本包只提出首周分工。不要声称成员已经认领、执行、验收或满足正式中期检查要求。不要从main推断实验代码全部已合并；实验线与main有独立历史。实际运行版本必须在运行时另记，不能用包版本替代代码版本。

普通阅读、笔记与独立本地分析可按任务直接推进；修改共享服务器环境、消耗共享GPU、动真机或扩展冻结实验需要当前资源负责人明确安排。本包不提供此类自动授权。不擅自重启、改驱动、覆盖他人环境/分支或消耗fresh evaluation seeds。不要要求成员向AI提供密码或令牌。

### 4. 人必须理解

帮成员先理解输入、机制、输出、证据与失败，再逐步实施。可以解释、找源、写代码和调试，但不把AI生成文档当成员已掌握。每个阶段提供一个可自己检查的小问题；完成时成员用实际材料做5分钟讲解。无需为每一步额外请求许可，也不强制制作PPT。

### 5. 交付与复查

交付包括问题、来源、实际方法、代码/命令（如适用）、实际输出、局限、下一步和执行状态。执行状态只能是NOT_RUN / BLOCKED / PARTIAL / COMPLETED。COMPLETED必须逐条有验收证据；硬件任务若仅有文档不能冒充运行完成。

文献分析需列精确版本、阅读位置及作者证据局限，不能只抄摘要。对照使用相同任务、输入条件、预算和独立结果判定，条件不同时不直接排名。排除不适合的方法与失败结果也是可交付成果，但要保留依据。

引用固定版本来源时保留其日期与局限；如检索到新版，另记版本差异，不静默替换保留基线。需要新来源但不能访问时请求原文或链接内容，先做不依赖它的工作。

### 6. 同一份工作跨AI继续

换AI时带上原任务包、最新进度记录、实际代码/数据/输出。让接收AI先复述当前状态与未验证点；不得把上一AI的“已完成”视为新验证。记录缺失就回到证据，不通过猜测接续。


## 交付记录骨架

```text
package_id: AURA-W01-20261202
package_version: 1.0.0
task_id: AURA-W01-ROUTES
member: unknown_until_confirmed
status: NOT_RUN
actual_inputs_read:
question:
sources_and_locations:
method_or_commands_actually_used:
actual_outputs_and_paths:
findings_with_evidence:
limitations_and_failures:
what_i_can_explain_myself:
blocker_or_next_small_step:
```

接收AI的第一条回答请简短给出：包/任务ID、任务复述、实际输入和工具能力、最多3个关键未知点，以及第一项小行动。请指出F05运行暂停、F03证据局限，以及本任务最容易误报的一件事。

## 一手资料起点

候选一手入口（仅作机制学习的起点，不是最新排名或已完成阅读）：

- SayCan: https://say-can.github.io/ — 技能选择与可行性组合的代表。
- OpenVLA: https://openvla.github.io/ — 视觉语言到动作策略的代表。
- V-JEPA 2: https://github.com/facebookresearch/vjepa2 — 动作条件预测/规划相关代表，须区分模型版本和实际执行方案。

本包不捆绑这些第三方论文或代码，也未为接收AI读取它们。需要实际打开原文/官方实现才能填写其详细机制、资源和性能。可从S07选择更适合的代表，记录选择理由。
