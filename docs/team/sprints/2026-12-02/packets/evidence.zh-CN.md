# AURA首周AI任务包：M8结果分析复现与失败理解

包ID：AURA-W01-20261202 · 版本：1.0.0 · 日期：2026-12-02 · 时区：Asia/Shanghai。
唯一任务ID：**AURA-W01-EVIDENCE** · 拟定负责人：**低年级成员B（待认领）**。
状态：**PROPOSED_NOT_YET_ACCEPTED**。拟定12-05交流、12-08交付；需成员确认时间与范围。不是运行结果或永久分工。

> 给成员：下载或复制本文件全文到自己的AI，然后写“我认领AURA-W01-EVIDENCE。请先核对任务、输入与未知点，再带我开始。”不需要把全部项目历史交给AI。AI不能读链接时仍可用本页事实与任务启动；需要原文的位置应说明缺失。不要只上传截图或目录链接。

> 给AI：这是接收成员交给你的任务上下文。请按下面协作约定工作，先做启动核对，不先生成虚构完成报告。

## 本次任务

研究问题：**我们现有的CSV是否支持M8的具体结论？验证与恢复分别改变了什么，哪些情况仍会失败？**

### 最小交付

1. 用自己的Python脚本读取保留CSV，按system与condition重算分母、成功数及成功率；标准库csv即可，不需要GPU。
2. 按(seed, point_id)匹配分析恢复、无必要干预与最终退化；列出5个V2仍失败的scene-condition。
3. 输出一张条件比较表、一张图（或清晰的表），并解释为什么不能把360条episode当360个独立场景。
4. 结合S02给出失败分析与局限，区分日志直接观察与推测根因；写出运行命令与实际输出。

### 建议顺序

1. 先识别CSV表头、行数和True/False解析；不能用bool("False")或用Python eval解析数据。
2. 先重算一个condition，再扩到全部条件；任务不要求先装仿真器。
3. 匹配三个系统的同一seed/condition，分别检查成功、失败恢复、不必要干预和最终退化。
4. 保留自己实际执行的代码与输出，用5分钟解释一条成功恢复和一条失败记录。

### 如何判断完成

1. 实际脚本从输入重新计算，而不是把F02常数写成输出；保留代码、命令、输入hash与输出。
2. 能重算70/120、70/120、115/120，以及45/50恢复，并保留五个失败与20个共同scene的限制。
3. 用准确措辞“保留M8 CSV的分析复现”；不声称新仿真、新感知评测、原生运行或完整独立审计。

### 未知输入与边界

1. 本人成员姓名、Python基础和可用时间
2. 本地Python可用性
3. 是否取得完整源CSV；本包有可离线使用的精简列副本

先完成分析理解。传感器新实验、阈值搜索和新种子不是本任务；可选下一步仅设计离线sensor packet检查。

第一项20分钟行动：从内嵌CSV复制一个文件，用csv.DictReader打印表头、行数及第一条seed/condition，不提前编造统计结果。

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

- S02: https://github.com/NoctisBaguette/AURA-Embodied/blob/cd8185dbe36676c1edd90031e13a105795b617d5/docs/research/experiments/AETHER_CL_M8_Results.md
  包内完整副本：`sources/m8_results.txt`；来源文件Git blob：`ce351f13ea9ad1d402bbca23d65fe0c62604f7ec`。
- S03: https://github.com/NoctisBaguette/AURA-Embodied/blob/cd8185dbe36676c1edd90031e13a105795b617d5/docs/research/experiments/evidence/AETHER_CL_M8_Paired_Outcomes.csv
  包内完整副本：`sources/m8_pairs.csv`；来源文件Git blob：`2307630be4fe3211c9c5c83815baccd32a21c270`。
- S04: https://github.com/NoctisBaguette/AURA-Embodied/blob/cd8185dbe36676c1edd90031e13a105795b617d5/docs/research/experiments/evidence/AETHER_CL_M8_Cell_Outcomes.csv
  包内完整副本：`sources/m8_cells.csv`；来源文件Git blob：`e0e68c34bc40bd53b19407e4b2c15cc39619ae9c`。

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
task_id: AURA-W01-EVIDENCE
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

## 可离线分析的内嵌数据

下方为S03保留全部120条匹配记录的精简列副本。它是已有数据的列投影，不是新实验。将代码块原样另存为`m8_pairs_subset.csv`即可开始；不要复制代码围栏。完整ZIP附原始列CSV和S02说明。其他字段的根因解释需查原文，不从精简列猜测。

数据UTF-8 SHA-256：`974f7038bbb6c861760055a96f2e5ae7fa92beea3e163df28c272898d8a1e6ba`。复制时换行可能改变文件hash；数值分析前应与ZIP中的精确文件核对，不能静默忽略内容差异。

```csv
seed,point_id,eligible,success_baseline,success_v1,success_v2,v2_attempts,v2_recovery_actions,v2_rescue,v2_unnecessary_attempt,v2_final_regression,v2_added_tcp_path_m,v2_recovery_phase
160,normal,True,True,True,True,0,0,False,False,False,0.0,
160,force-easy-v1,True,True,True,True,0,0,False,False,False,0.0,
160,force-probe-1,True,True,True,True,0,0,False,False,False,0.0,
160,force-probe-2,True,True,True,True,0,0,False,False,False,0.0,
160,force-probe-3,True,True,True,True,0,0,False,False,False,0.0,
160,force-probe-4,True,True,True,True,0,0,False,False,False,0.0,
161,normal,True,True,True,True,0,0,False,False,False,0.0,
161,force-easy-v1,True,True,True,True,0,0,False,False,False,0.0,
161,force-probe-1,True,False,False,True,1,152,True,False,False,0.5741779886936877,settle
161,force-probe-2,True,False,False,True,1,153,True,False,False,0.6258968660171513,settle
161,force-probe-3,True,False,False,True,1,222,True,False,False,0.9393778968771876,settle
161,force-probe-4,True,False,False,True,1,227,True,False,False,0.9541720148317325,settle
162,normal,True,True,True,True,0,0,False,False,False,0.0,
162,force-easy-v1,True,True,True,True,0,0,False,False,False,0.0,
162,force-probe-1,True,True,True,True,0,0,False,False,False,0.0,
162,force-probe-2,True,True,True,True,0,0,False,False,False,0.0,
162,force-probe-3,True,True,True,True,0,0,False,False,False,0.0,
162,force-probe-4,True,False,False,True,1,139,True,False,False,0.47455891995092636,settle
163,normal,True,True,True,True,0,0,False,False,False,0.0,
163,force-easy-v1,True,True,True,True,0,0,False,False,False,0.0,
163,force-probe-1,True,True,True,True,0,0,False,False,False,0.0,
163,force-probe-2,True,True,True,True,0,0,False,False,False,0.0,
163,force-probe-3,True,True,True,True,0,0,False,False,False,0.0,
163,force-probe-4,True,True,True,True,0,0,False,False,False,0.0,
164,normal,True,True,True,True,0,0,False,False,False,0.0,
164,force-easy-v1,True,True,True,True,0,0,False,False,False,0.0,
164,force-probe-1,True,True,True,True,0,0,False,False,False,0.0,
164,force-probe-2,True,True,True,True,0,0,False,False,False,0.0,
164,force-probe-3,True,True,True,True,0,0,False,False,False,0.0,
164,force-probe-4,True,True,True,True,0,0,False,False,False,0.0,
165,normal,True,True,True,True,0,0,False,False,False,0.0,
165,force-easy-v1,True,True,True,True,0,0,False,False,False,0.0,
165,force-probe-1,True,False,False,True,1,130,True,False,False,0.4918357802807368,settle
165,force-probe-2,True,False,False,True,1,127,True,False,False,0.505447691575768,settle
165,force-probe-3,True,False,False,True,1,156,True,False,False,0.6025821795149382,settle
165,force-probe-4,True,False,False,True,1,179,True,False,False,0.7156543370403415,settle
166,normal,True,True,True,True,0,0,False,False,False,0.0,
166,force-easy-v1,True,True,True,True,0,0,False,False,False,0.0,
166,force-probe-1,True,False,False,True,1,123,True,False,False,0.4848230839638855,settle
166,force-probe-2,True,False,False,True,1,126,True,False,False,0.499637759397622,settle
166,force-probe-3,True,False,False,True,1,146,True,False,False,0.5669451822337223,settle
166,force-probe-4,True,False,False,True,1,177,True,False,False,0.728818717196586,settle
167,normal,True,True,True,True,0,0,False,False,False,0.0,
167,force-easy-v1,True,True,True,True,0,0,False,False,False,0.0,
167,force-probe-1,True,False,False,True,1,124,True,False,False,0.4918862321689733,settle
167,force-probe-2,True,False,False,True,1,127,True,False,False,0.5054226434692136,settle
167,force-probe-3,True,False,False,True,1,136,True,False,False,0.5491730446573941,settle
167,force-probe-4,True,False,False,True,1,196,True,False,False,0.8095886239257006,settle
168,normal,True,True,True,True,0,0,False,False,False,0.0,
168,force-easy-v1,True,True,True,True,0,0,False,False,False,0.0,
168,force-probe-1,True,False,False,True,1,122,True,False,False,0.48559561883030655,settle
168,force-probe-2,True,False,False,True,1,127,True,False,False,0.507024971105082,settle
168,force-probe-3,True,False,False,True,1,143,True,False,False,0.584244749064986,settle
168,force-probe-4,True,False,False,True,1,173,True,False,False,0.7126599854313705,settle
169,normal,True,True,True,True,0,0,False,False,False,0.0,
169,force-easy-v1,True,True,True,True,0,0,False,False,False,0.0,
169,force-probe-1,True,True,True,True,0,0,False,False,False,0.0,
169,force-probe-2,True,True,True,True,0,0,False,False,False,0.0,
169,force-probe-3,True,True,True,True,0,0,False,False,False,0.0,
169,force-probe-4,True,True,True,True,0,0,False,False,False,0.0,
170,normal,True,True,True,True,0,0,False,False,False,0.0,
170,force-easy-v1,True,True,True,True,0,0,False,False,False,0.0,
170,force-probe-1,True,True,True,True,0,0,False,False,False,0.0,
170,force-probe-2,True,True,True,True,0,0,False,False,False,0.0,
170,force-probe-3,True,True,True,True,0,0,False,False,False,0.0,
170,force-probe-4,True,True,True,True,0,0,False,False,False,0.0,
171,normal,True,True,True,True,0,0,False,False,False,0.0,
171,force-easy-v1,True,True,True,True,0,0,False,False,False,0.0,
171,force-probe-1,True,True,True,True,0,0,False,False,False,0.0,
171,force-probe-2,True,True,True,True,0,0,False,False,False,0.0,
171,force-probe-3,True,True,True,True,0,0,False,False,False,0.0,
171,force-probe-4,True,True,True,True,0,0,False,False,False,0.0,
172,normal,True,True,True,True,0,0,False,False,False,0.0,
172,force-easy-v1,True,True,True,True,0,0,False,False,False,0.0,
172,force-probe-1,True,False,False,True,1,154,True,False,False,0.6323236284447129,settle
172,force-probe-2,True,False,False,False,1,72,False,False,False,0.25914939714454066,descend
172,force-probe-3,True,False,False,False,1,80,False,False,False,0.24031244766025028,approach
172,force-probe-4,True,False,False,False,1,63,False,False,False,0.17290269684870474,approach
173,normal,True,True,True,True,0,0,False,False,False,0.0,
173,force-easy-v1,True,True,True,True,0,0,False,False,False,0.0,
173,force-probe-1,True,False,False,True,1,120,True,False,False,0.47167817071837403,settle
173,force-probe-2,True,False,False,True,1,138,True,False,False,0.4757858522918047,settle
173,force-probe-3,True,False,False,True,1,129,True,False,False,0.5171258552671085,settle
173,force-probe-4,True,False,False,True,1,156,True,False,False,0.6410073954029905,settle
174,normal,True,True,True,True,0,0,False,False,False,0.0,
174,force-easy-v1,True,True,True,True,0,0,False,False,False,0.0,
174,force-probe-1,True,False,False,True,1,151,True,False,False,0.5552345165214537,settle
174,force-probe-2,True,False,False,True,1,160,True,False,False,0.6084142086852544,settle
174,force-probe-3,True,False,False,True,1,190,True,False,False,0.7984817897571178,settle
174,force-probe-4,True,False,False,True,1,209,True,False,False,0.893221124050728,settle
175,normal,True,True,True,True,0,0,False,False,False,0.0,
175,force-easy-v1,True,True,True,True,0,0,False,False,False,0.0,
175,force-probe-1,True,False,False,True,1,131,True,False,False,0.4702657281286261,settle
175,force-probe-2,True,True,True,True,0,0,False,False,False,0.0,
175,force-probe-3,True,False,False,True,1,137,True,False,False,0.47151777559283936,settle
175,force-probe-4,True,True,True,True,0,0,False,False,False,0.0,
176,normal,True,True,True,True,0,0,False,False,False,0.0,
176,force-easy-v1,True,True,True,True,0,0,False,False,False,0.0,
176,force-probe-1,True,False,False,True,1,128,True,False,False,0.5130784284710648,settle
176,force-probe-2,True,False,False,True,1,136,True,False,False,0.5452575258439452,settle
176,force-probe-3,True,False,False,True,1,152,True,False,False,0.5744317890809818,settle
176,force-probe-4,True,False,False,True,1,221,True,False,False,0.8670856153204315,settle
177,normal,True,True,True,True,0,0,False,False,False,0.0,
177,force-easy-v1,True,True,True,True,0,0,False,False,False,0.0,
177,force-probe-1,True,False,False,True,1,126,True,False,False,0.503531249826775,settle
177,force-probe-2,True,False,False,True,1,134,True,False,False,0.5410979866881227,settle
177,force-probe-3,True,False,False,True,1,150,True,False,False,0.5700366319776785,settle
177,force-probe-4,True,False,False,True,1,200,True,False,False,0.8469421933477307,settle
178,normal,True,True,True,True,0,0,False,False,False,0.0,
178,force-easy-v1,True,True,True,True,0,0,False,False,False,0.0,
178,force-probe-1,True,False,False,True,1,177,True,False,False,0.7384255522364649,settle
178,force-probe-2,True,False,False,True,1,193,True,False,False,0.7910402689369777,settle
178,force-probe-3,True,False,False,False,1,70,False,False,False,0.2908045612217792,approach
178,force-probe-4,True,False,False,False,1,66,False,False,False,0.29065205375000647,approach
179,normal,True,True,True,True,0,0,False,False,False,0.0,
179,force-easy-v1,True,True,True,True,0,0,False,False,False,0.0,
179,force-probe-1,True,False,False,True,1,129,True,False,False,0.4659118197000709,settle
179,force-probe-2,True,True,True,True,0,0,False,False,False,0.0,
179,force-probe-3,True,False,False,True,1,128,True,False,False,0.46624946868186223,settle
179,force-probe-4,True,False,False,True,1,125,True,False,False,0.49287068893062946,settle
```
