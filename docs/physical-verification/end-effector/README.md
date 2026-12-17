# NoctiGrip R2 · 复合柔性末端执行器

**挑战杯｜面向多品类无序堆叠场景的自适应柔性抓取机器人系统**

2026-12-17 更新　·　机械臂、手腕与末端协同　·　数字样机，待实物验证

## D2.58　机械臂和手腕怎样帮助末端创造抓取机会？

本轮保留同一套末端，比较直接夹取和先沿底面移动、松开复看、转腕后换方向夹取。轻载样例中，直接夹取更省时。部分偏载样例从两端接触后完成了放置，低摩擦重载仍可能在搬运中失稳。还发现取物时能进入的空间，松手撤出时未必够用。

下一步将把观察角度、接触许可、整机进退路径和额外用时一起纳入动作选择。当前为参考机械臂上的数字样机研究，实机安装、感知、管线、受力与跨品类效果仍待验证。

[授权成员查看本轮工程记录与回放](https://github.com/NoctisBaguette/NoctiGrip/tree/4efc7871c3f9dd22eba0a86af31c5e2c49a480b5/docs/end_effector_r2/d258_20261217)

## D2.57　换物品之后，怎样选择接触方向？

本轮在同一套末端上比较了滚动件、带把手物品、叠放件、可压缩物品和内部载荷会移动的试件。对于同一外形，轻载时较窄的入口更省时。内部偏载增大后，从两端接触的方案在这组仿真中表现更稳定。试件预先摆成两个方向，箱内转腕仍需验证。

两次低位试提都通过，后续仍可能因重心变化而失稳。补充观察倾斜趋势后，一个失败样例能在低位放回。还发现部分落点在松开时会与箱壁干涉。下一步检验真实物品上的观测、接触损伤、装配误差和整机路径。上述结果仅来自数字样机，尚未证明真实跨品类成功率或承载能力。

[授权成员查看本轮工程记录与回放](https://github.com/NoctisBaguette/NoctiGrip/tree/f6d54176ec7d14fd666f7db66a5e495ea98cafc8/docs/end_effector_r2/d257_20261217)

## D2.56　目标到了，是否只到了这一件？

本轮测试了下层物体姿态稳定、上层薄件也跟着一起移动的错拣情况。低位试提时要观察邻件，放置后还要复核原位和落区。视线受阻时先补充观察。能先取上层时，优先更换顺序。需要暂存薄件时，先确认承接空间、相对高度和接触许可。

同一套硬件调整接触高度后，在一组刚体仿真中减少了下层物体被带动的情况。整机复核也发现部分开合与升降组合存在内部干涉。接下来仍需验证单侧装拆、重复定位、包装压痕和实际观测能力。本轮数据不能作为实物承载或分拣效率的证明。

[授权成员查看本轮工程记录与回放](https://github.com/NoctisBaguette/NoctiGrip/tree/83a43a1617d10f0ef24ba499e54c03e48210315c/docs/end_effector_r2/d256_20261217)

## D2.55　先调整场景，再判断能否抓取

这轮把重点放回整套末端执行器。同一套硬件遇到贴壁、挤在一起或上下遮挡的物体时，先判断能否直接抓取。若通道受阻，尝试移动物体、分开邻件或改变朝向，再重新观察。对不允许移动的邻件，应更换抓取顺序或停止。仿真中也记录了滑移、下层物体被带动和试提后侧倾的失败情况。

下一步仍是有支撑的单侧装配和重复定位验证。吸附能力、承载和实际工作节拍均待实测。

[授权成员查看本轮工程记录与回放](https://github.com/NoctisBaguette/NoctiGrip/tree/f57cb2d705cff809f6649d72296ef3ee05f19eca/docs/end_effector_r2/d255_20261217)

## D2.54　多一个接触点，还是让指尖主动运动？

本轮把任务分成两类。第一类是在夹紧之前贴合不规则表面。第二类是抓稳以后，继续改变物体相对手掌的位置和朝向。对比中保持同一套末端，分别记录物体实际移动了多少、是否出现意外侧翻，以及失败之后需要多少恢复时间。

初步仿真显示，能完成一次姿态调整，并不代表连续调整时仍然稳定。后续将把接触稳定性、换型停机、重新标定和每件合格任务耗时一起评估。当前仍处于数字样机阶段，下一步是有支撑的装配和接触验证。

[授权成员查看本轮工程记录与回放](https://github.com/NoctisBaguette/NoctiGrip/tree/1a2080e562188ed2bc346e01fc258d9cda8b20ff/docs/end_effector_r2/d254_20261217)

## D2.53　同一套末端能连续完成多少种操作？

本轮把评价范围扩展到一段连续任务。让机器人在不更换手指、不重新标定的条件下，先聚拢物体，再分开、夹持、微移并调整姿态。分析时分别记录手指相对手掌的运动、机械臂运动和桌面支撑的作用。仿真中，预留下一步的操作空间可以减少无效接触。只看电机是否到位，仍然可能漏掉物体滑动。

当前结果来自数字样机。后续实物试验将同步记录手指与物体的位置、调整所需的时间，以及抓取失败后能否在支撑面上恢复。

[授权成员查看本轮工程记录与回放](https://github.com/NoctisBaguette/NoctiGrip/tree/e8dc14e3db63c3d77e6c52da32a519df76bd15f7/docs/end_effector_r2/d253_20261217)

## D2.52　换一个抓取方向，手指就能进去吗？

同一只纸盒移入更拥挤的料箱后，换方向能避开箱壁，但手指仍可能碰到邻近物体。本轮在同一场景下比较了不同指型，并把传动误差和指尖挠度纳入动作复核。模拟中，驱动端读数正常时，指尖仍可能偏离目标。后续单侧试验将同步记录驱动端和指尖的实际运动。当前结论来自数字样机，负载与恢复能力仍待实测。

[授权成员查看本轮仿真与工程记录](https://github.com/NoctisBaguette/NoctiGrip/tree/10ae443176cbfe4c058685093fa9b24034f6a92b/docs/end_effector_r2/d252_20261217)

## D2.51　换一批物体，需要停下来调整机构吗？

本轮把多种开合机构放在相同的指尖和纸盒场景中比较。除了能否夹住目标，还检查进入时所需的外部空间、邻近障碍物和连续切换尺寸时的人工调整次数。数字样机显示，小件入口处的尺寸优势不一定能保留到大件场景。我们会继续保留多种方案，分别评估混拣与分批作业。

当前仍在设计阶段。下一步结合单侧组件评估传动支撑、换向误差和故障恢复。现有结果仅来自几何与力学模型，实物负载和连续抓取表现仍待验证。

[授权成员查看本轮设计对比与仿真资料](https://github.com/NoctisBaguette/NoctiGrip/tree/671e5eb539eacfc0132290a0f4cd424eca681aa1/docs/end_effector_r2/d251_20261217)

## D2.50　换一个供应商，动作和装配还能复用吗？

本轮把国内采购和可替换性一起纳入验证。我们分开记录商品页面、尺寸图和厂家性能数据，发现同一参考表中的力矩、转速和功率并不完全一致。采购样机前还需要核对具体批次、工作制及实物接线。

数字样机的检查发现，线束装好后可以避开周围零件，但检修时拔出插头仍可能被连杆挡住。我们调整了布线，比较了多个检修位置，并把更换驱动后的计数标定和末端位移复核加入单侧试验计划。当前仍无实物承载或抓取成功率结论。

[授权成员查看本轮模型、仿真与试配资料](https://github.com/NoctisBaguette/NoctiGrip/tree/0bb1ded9c6a202bab54727fce93ec740cf8ba4c3/docs/end_effector_r2/d250_20261217)

## D2.49　电机能装进去，夹指就能准确到位吗？

我们对照厂商提供的电机模型，修正了安装孔方向和线束空间，并调整了电机、齿轮和连杆的装配顺序。初步计算表明，同一套驱动能否满足目标，取决于物体表面、导向阻力和两侧载荷分配。下一步先在独立支撑的单侧工位上测量。

在斜放邻箱的场景中，我们给传动末端加入小角度偏差。电机编码器读数没有变化，夹指与邻箱的间距却已低于预设值。模拟中的独立末端测量发现了这一偏差。后续将比较更换工具或改变物体表面前后的定位、滑移和恢复表现。目前只有数字样机结果，尚未验证实物承载、温升与失电保持。

[授权成员查看本轮模型、计算和视频](https://github.com/NoctisBaguette/NoctiGrip/tree/ea1095dd4bd94dfc88db68b1d856a39d5cf5a27b/docs/end_effector_r2/d249_20261217)

## D2.48　邻箱位置变了，原来的抓取动作还能用吗？

我们把两侧夹指的接触要求固定下来，分别改变工具形状、邻箱高度和偏角。数字样机中，原来能进入直缝的夹指，在邻箱倾斜后可能离箱壁太近。单独调整靠近邻箱的一侧，可以在保留接触区域的同时恢复间距。换用顶部吸取时，还要重新检查收起的工具能否避让，并单独确认密封。

这组对照将用于比较固定动作、仅换工具、换工具并调整动作三种方法。几何接触、实际抓稳和失败恢复将分别记录。升降机构的失电试算也发现，静止时能保持位置，并不能证明运动中来得及停下。下一步先比较无动力试件，再在有独立支撑的单侧工位上测量。当前尚无实物抓取成功率或承载结论。

[授权成员查看本轮模型、对照实验与视频](https://github.com/NoctisBaguette/NoctiGrip/tree/b15bcb9cdc8b3ed604b393a3abed7a990c327294/docs/end_effector_r2/d248_20261217)

## D2.47　夹指能合拢，为什么不能直接抬到顶？

我们在数字样机上检查了夹指开合与升降的组合。在常用抓取高度可以达到的窄开口，抬高后可能使指座与壳体相撞。为此，我们分别设置收拢位和检修位，并在后续规划中保留这组干涉姿态作为反例。

装配检查还发现，提前装上腕部支架会挡住电机的紧固工具。我们调整了装配顺序，并为单侧无动力试件留出观察支撑是否就位的空间。下一步将在同一工位上记录装拆、导向阻力与重复定位，再验证异常停止和断电保持。当前结果来自几何检查，实物承重与抓取成功率仍待测量。

[授权成员查看本轮视频、试件和验证记录](https://github.com/NoctisBaguette/NoctiGrip/tree/182337332b61a9230df59bbcc17314fed360398d/docs/end_effector_r2/d247_20261216)

## D2.46　回零成功，能证明两侧夹指都可以正常操作吗？

当一侧夹指需要单独抬起以避开障碍时，系统还需确认它能按预期到达目标位置。我们在离线模型中模拟了高位信号缺失的情况。普通回零仍能完成，增加往返检查后才发现异常。因此，后续操作技能需要分别记录回零结果和沿途反馈，遇到异常时暂停执行并保留诊断信息。

本轮已完成数字样机的装配与部分姿态检查，并准备了单侧无动力试件。下一步将验证装配、重复定位与异常处理。实物精度、承重能力和抓取成功率仍待测量。

[授权成员查看本轮视频、试件和验证记录](https://github.com/NoctisBaguette/NoctiGrip/tree/7014ea3772aa00032c0de16e1161477c9e48d1a1/docs/end_effector_r2/d246_20261216)

## D2.45　升降过程中，指端为什么会晃动？

本轮保留上一版整机方案，单独检查一侧升降机构的导向、支撑与回零条件。针对滑块倾斜可能引起的定位偏差，设计了可打印的对照试件，计划同时测量晃动和滑动阻力。

下一步需要在实物上检查重复定位、独立回零与断电保持能力。当前仅完成几何分析和装配抽查，尚无实际定位精度和负载数据。

[授权成员查看升降动画、试件和验证记录](https://github.com/NoctisBaguette/NoctiGrip/tree/e8a8c369302970c5888d2892f14490e952311c3f/docs/end_effector_r2/d245_20261216)

## D2.44　夹指张开时，怎样保持抓取高度？

这次回到整机，分析了夹指开合与独立升降之间的配合，并检查了驱动和装配间隙对指端定位的影响。我们保留原有方案，增加一组低成本试件，准备用同一套台架比较换向空程、卡滞和重复拆装后的精度。

下一步先完成单侧机构验证，再结合气动软指、可换夹指和中置吸盘测试持续夹持、滑移判断与失败恢复。此前的齿条方案和测量夹指继续保留作对照。当前结果来自几何检查与运动计算，尚未建立实物负载或拣选成功率结论。

[授权成员查看整机动画、试件及未完成事项](https://github.com/NoctisBaguette/NoctiGrip/tree/8fa8ba12049e1a1f305a9bfd797d493d59fadcca/docs/end_effector_r2/d244_20261216)

## D2.43　夹指发生变形，物体也在下滑吗？

我们设计了可换的台架测量试件，用于分开观察夹指变形和试块相对移动。已完成两种刚度方案的建模、初步静力分析、装配干涉抽查，并用合成图像测试了读数程序。分析还发现，拍摄角度发生变化时，程序可能把视角变化当成受力变形。

下一步固定相机，用外置测力计标定，观察持续夹持时的漂移和卸载后的回零。再比较不同工具在相同任务下的抗滑、损伤与失败恢复表现。目前没有实物测力精度、抓取成功率或额定负载结论。

[授权成员查看演示、简报和台架试验方案](https://github.com/NoctisBaguette/NoctiGrip/tree/33d1ff2bd4e379c8bf7bd6a00ba76b31cafc5ac5/docs/end_effector_r2/d243_20261216)

## D2.42　夹指贴住了，抓取就可靠吗？

我们把动作是否到位、能否保持夹力、物体是否滑移分开评估。已完成两种可换夹指的几何对照和一轮装配检查，准备通过台架试验比较平面与倾斜表面上的接触和滑移。气动软指继续用于包络抓取方向的研究。

后续会把验证结果用于抓取模式、构型和位姿的选择，并在相同任务下区分首次成功与异常恢复。当前没有新版实物承载、成功率或未知物体泛化的实验结论。

[授权成员查看中文简报、演示视频与验证计划](https://github.com/NoctisBaguette/NoctiGrip/tree/73b8a0dbd2ae5ae6f439eb0ba80bfe5bb3c2dd6a/docs/end_effector_r2/d242_20261216)

## D2.41　为什么气动手指弯了，物体还是会滑？

我们在准备两类验证。第一类比较不同供气条件下的压力响应，再测固定开口下的实际夹持力，区分供气问题和接触问题。第二类针对纸箱吸附，研究如何识别倾斜、泄漏、滑移和残余支撑接触，再决定是否更换吸点或抓取模式。

目前已经完成一套气动模块的装配试件设计和初步几何检查。现有结果不能证明特定厂商适配、实物承载或抓取成功率。下一步将先验证可换接口，再把实测结果接入操作技能的选择和复抓判断。

[授权成员查看中文演示、试件和实验记录](https://github.com/NoctisBaguette/NoctiGrip/tree/planning/end-effector-r2-20261126/docs/end_effector_r2/d241_20261216)

## D2.40　进场前先看整只手能不能放下

我们把可换指型装回整机模型，复查了吸盘升降时的干涉，也对比了纸盒旁有遮挡时的进场条件。一个直接影响决策的现象是，同一只手指浅插能通过，继续下探时，指座可能先碰到旁边的箱子。系统需要把接触深度、工具构型和周围空间放在一起判断。

下一步先测反复拆装后的间隙和回零误差，再研究什么时候可以换一个接触点，什么时候需要调整接近方向或先腾出空间。连杆和齿条两条设计路线均保留。上述结果来自静态几何检查和局部力学估算，实际承载、抓取成功率和跨场景泛化仍需验证。

[授权成员查看演示和试装记录](https://github.com/NoctisBaguette/NoctiGrip/tree/planning/end-effector-r2-20261126/docs/end_effector_r2/d240_20261216)

## 操作技能 S0.2　换了工具，哪些经验还能复用？

我们把“为目标接触位置留出空间”作为可迁移的操作目标。局部几何对照显示，即使物体和摆放位置不变，换用另一种手指或改变接触深度，都可能改变是否需要先挪动物体的判断。下一步考虑按能力分配准备和抓取任务，并验证单臂与双臂之间如何交接。

评估时分别记录变化的条件、复用的知识、目标侧所需数据与人工适配成本。离线回放已比较两种软件数据表示，也发现几何检查方法本身会影响决策。后续比较学习策略时将固定检查方法。本轮尚未验证真实双臂协作、零样本泛化或实物抓取成功率。

[授权成员查看实验记录和复现包](https://github.com/NoctisBaguette/NoctiGrip/tree/planning/end-effector-r2-20261126/docs/end_effector_r2/manipulation_skills/s02_20261216)

## D2.39　换指后，抓取策略也要调整

气动软指仍是主要方案。本轮增加了面向纸盒和圆柱件的可换接触件，保留连杆和齿条两条机械路线。局部装配检查发现，换指可能改变工具的操作空间，也会改变手指与同一物体接触的位置。后续决策需要结合实际安装的指型、目标外形与位姿误差，判断原有抓取参数是否仍然适用。

我们已准备可打印的装配试件和对照实验。下一步测量反复拆装后的指尖偏移和卡滞，再验证夹持稳定性、物品损伤与失败恢复。当前结果来自局部几何检查，尚无实物承载或成功率结论。

[授权成员查看中文演示、试件和验证记录](https://github.com/NoctisBaguette/NoctiGrip/tree/planning/end-effector-r2-20261126/docs/end_effector_r2/d239_20261216)

## D2.38　两侧手指需要同时下探吗？

我们在同一遮挡场景中比较了双指等高、两侧错开以及更换一侧接触件的方案。几何检查发现，独立升降可以给吸盘留出接近空间，但能否把手指放入窄缝，还要考虑指根厚度和装配游隙。左指下探更深也可能给物体带来额外转矩，需要用实物验证。

本轮保留连杆和齿条两条路线。我们已准备局部装配试件和量规，下一步比较反复拆装后的指尖位置变化，并测量受力变形。尚无实际夹持力、承载能力或抓取成功率结论。

[授权成员查看中文动画、试件与方案记录](https://github.com/NoctisBaguette/NoctiGrip/tree/planning/end-effector-r2-20261126/docs/end_effector_r2/d238_20261216)

## 操作技能 S0.1　直接抓取受阻时，先做什么？

这条系统研究线与末端结构设计并行。我们希望验证，在同一套硬件和相同初始场景下，联合选择接近位姿、末端构型和操作顺序，能否比只调整抓取位姿更可靠地完成无损拣选。

第一轮用纸盒遮挡场景检查了候选动作的几何关系，并用脚本模拟反馈缺失、目标移动不足和连带抓起等异常。下一步需要在接触仿真和台架上验证，再比较直接成功、计划内调整后成功、失败恢复、总耗时与邻物扰动。现阶段没有实物成功率或模型泛化结论。

[授权成员查看实验记录与中文演示](https://github.com/NoctisBaguette/NoctiGrip/tree/planning/end-effector-r2-20261126/docs/end_effector_r2/manipulation_skills/s01_20261216)

## D2.37　能张开，为什么还会碰到旁边的货物？

这轮把纸盒和相邻物品放进同一个料箱模型。沿一个方向接近时，两指内侧都留有空间，但手指外侧会碰到邻物。先在箱口上方调整方向，再从另一侧靠近，模型能够完成两指接触、吸盘下移和竖直退出。带物退出的演示假设抓持稳定，实际密封与滑移仍需测量。

团队还检查了机构内部的干涉。吸盘在起点和终点都能避开指座，中途却可能相撞。下一步将比较先调整开口和修改指座两种方案，并实测打印件配合、受力变形和回零误差。这个例子说明，抓取可供性判断还要包含接近、构型切换和撤出的路径。中文动画、结构模型与计算记录保存在受限工程档案中。

## D2.36　抓小物体时的姿态适合直接收纳吗？

连杆版的模型检查发现，手指在较低位置能靠得很近，但保持最小开口向上收时，指座会碰到掌心外壳。新版调整了顶部气路与线束布局，给收纳动作单独设置开口和升降顺序。后续规划抓取时，需要一起考虑抓取姿态和进出料箱的路径。

齿条版同步调整了传动组件的位置，保留齿宽，在选定的贴壁工况下消除了原来的几何干涉。装配检查也发现，大齿轮会挡住两颗轴螺钉的工具通道，因此先固定侧板和轮轴，再装齿轮。下一步用打印试件核对实物配合、线缆出口、换向空程和回零重复性。本轮为 CAD 研究，实物抓取和负载仍待验证。中文演示和工程文件保存在受限档案中。

## D2.35　气管需要多大的支架？

本轮将两条机械路线整理成一段中文 CAD 动画。连杆方案演示了两侧手指独立调高、中央吸盘伸缩、纸盒接近及模组拆装。齿条方案展示了伸缩传动、三档手动换位和侧向走管。现阶段的两指构型用于验证模式、构型与位姿能否配合，实际密封、承重和抓取成功率仍待测试。

在名义几何下，较短的托座能减少局部占用，但缩短支架后软管仍可能碰到运动件，驱动侧也会限制贴壁作业。我们计划先在同一台架上比较自由走管与短托座，观察软管回弹、摩擦和接头牵拉，同时测量连杆换向空程。后续再用纸盒、软包装和杯子记录首次抓取成功率、失败恢复率和耗时。团队演示视频与详细模型保存在受限工程档案中。

## D2.34　如何区分换向空程和受力变形？

连杆版完成了新版传动关节和手动配合试件设计。计算表明，增大主动杆的截面可以提高刚度，但配合过松时，手指换向仍会出现明显的空程。计划先在同一台打印机上比较不同配合，再分别测量空程和受力位移，作为选择材料与传动方案的依据。

齿条版同步调整了气管走向，局部检查中导向件已避开料箱侧壁，驱动部分还需调整。团队保留两条路线，继续验证夹持开口、手指升降、中央吸盘和障碍物之间的关系。本轮为模型检查，尚无新版样机负载、定位精度或抓取成功率数据。

## D2.33　先用手动试件验证关节

本轮将关节的转动和固定分开，完成了可打印的单侧手动试件设计。下一步先验证装配、转动阻力、侧向间隙与重复定位，再确定哪些受力部件值得换成金属。保留齿条与连杆两条设计路线。

模型中还发现，窄开口下手指支架可能碰到中央吸盘，抬得太高又会影响物体进入。后续决策需联合检查开口、高度、吸盘状态和物体外形。当前依据是几何与受力分析，实际负载、精度和抓取成功率仍需台架实验。

## D2.32　同一抓取任务下，两种机构各有什么优势？

本轮统一了抓取开口、指尖高度和受力条件，对比两种末端机构。连杆版在当前通道模型中占用空间更小，适合优先试装。齿条版便于保持指尖高度和手动切换安装位置，仍需解决侧向空间占用。

局部仿真显示，调整指座受力路径可以减少变形。接下来用相同的测量件对比新旧指座，分别记录弹性变形、换向空程和拆装后的重复定位偏差。以上为模型分析与试件设计，整机精度、承载能力和抓取成功率仍需实物验证。

## D2.31　夹紧之后，还能轻松调整手指高度吗？

我们用简化模型分别检查了物体重量和夹持反力对升降的影响。只考虑重量时，开口越大，升降阻力往往越大。加上侧向夹持后，较小开口下也可能出现较大的阻力。因此首轮演示计划先调整手指高度和开口，再抓取并由机械臂搬运。若需重新调整，先让物体得到支撑。

本轮完成了装配顺序检查、局部受力仿真和手动试件设计。下一步测量换向空程、偏摆与重复回位，另行验证断电保持能力。仿真只用于筛选方案，新版实物承载能力和抓取成功率仍待验证。

## D2.30　电机转到位，手指就一定齐了吗？

本轮在双指模型中补充了升降传动的轴向限位，并对比不同出线方案。最紧凑的一版在待机时没有发现碰撞，但夹取小物体时，固定线束会挡住移动气管。调整出线方向后，所检查的姿态通过了这项干涉检查。后续规划需要同时检查待机、接近、闭合和退出过程。

在两侧阻力不同的简化仿真中，分别利用编码器反馈有助于减小两侧高度差。但传动换向时，电机已转动，手指可能仍在消除间隙。下一步先做单侧断电试装，再从手指端测量重复回位、换向偏差和管线拖拽。上述结果属于设计检查和仿真，实际抓取精度与载荷仍待实测。

## D2.29　换指方便了，还能保持小开口吗？

我们修改了手指锁紧方式，给不同的伸缩机构分别设计了拆装路径。在原来发生干涉的一组小开口姿态下，新结构通过了几何采样检查。另一种机构保留了手动切换安装位置的能力。选择安装位置时需要同步调整管线支撑。

简化仿真显示，加强支架有助于减小侧向变形，但实际管线拖拽和打印偏差还可能造成摩擦。下一步先验证单个接口的重复拆装、管线间隙和升降换向误差。大开口下的几何检查仍有分歧，暂不把它列为可保证的抓取范围。

## D2.28　为什么同样的开口，有时能抓，有时会卡住？

本轮把管线、可换指座和升降机构放回同一个模型，检查手指独立升降时的连接关系。我们发现，同样的目标开口在不同高度下可能出现内部干涉。调整升降和闭合的先后顺序后，一组离散姿态通过了几何检查。实际拣选还要同时考虑料箱底面、周围物体和连续运动过程。

下一步用单侧样件分别测量换向间隙、管线拖拽和重复拆装后的偏差。后续抓取决策需要结合当前构型和接近路径来判断动作能否执行。现阶段尚未完成新版整机的带载测试。

## D2.27　机身变低以后，能否进入更窄的空间？

本轮比较了双指紧凑构型与可换模组构型。双指方案降低了收拢和抓取进场时的高度，但也占用了备用安装位置，部分出线方向还需要额外的侧向空间。因此，后续决策要根据物品开口、周边障碍高度和带线束的完整外形选择构型。

我们增加了独立升降的参考位置检查，保留了齿条与连杆两条路线。下一步用试打印件和单模组台架测量重复定位、线束弯曲和装配偏差。当前结果限于几何模型与离线测试，整机实测仍待完成。

## D2.26　手指高度不同，系统怎么确认各自回到原位？

本轮继续比较连杆和齿条机构。我们调整了管线支撑，缩小了收拢高度，并检查了双指在同一开口下分别升降的构型。对于连杆机构，手指保持竖直时，开合动作仍会改变指尖高度。下一步将在独立升降控制中加入高度补偿，保留齿条方案作对照。

离线测试发现，指尖接近同一高度时，实际开口仍可能跟不上指令。后续抓取技能要分别核对开口、两侧高度和吸盘位置。断电丢失位置、数据过期或传感器读数不一致时，系统应暂停自动执行。下一步用单模组台架和外部量具检查回零偏差、换向间隙和重复装配误差。现有证据限于几何检查与仿真，实物精度和抓取成功率仍待验证。

## D2.25　指尖伸得进去，整只手能进去吗？

本轮沿用连杆与齿条两条路线，比较了同一纸盒和不同高度的障碍物。连杆双指在本次狭窄通道模型中可以进场。齿条方案先碰到管架，继续检查还发现传动件也会碰壁。下一轮将一起调整管路与传动布局，保留齿条在固定高度下平移的优势。

我们还调整了管线固定位置，缩小了收拢时的外形，并设计了两件试打印小样，便于检查带插头的线能否从侧面装入。新的离线检查会区分已发现干涉、给定条件下未见碰壁和未覆盖的组合。后续选抓取策略时，要同时考虑手指数量、开口、构型和障碍物高度。

**下一步**　先断电、断气试装，测量线管拖拽、齿轮间隙、换向空程和重复装配后的偏差。当前证据限于模型与计算。载荷、闭环执行和拣选成功率仍待实测。

## D2.24　开合时如何保持指尖高度？

连杆可以保持手指朝向，但开合时指尖仍沿弧线移动。我们调整了结构，在相同开合行程下减少了所需的升降补偿。两种径向机构仍在并行比较。狭窄场景优先验证对置双指，固定高度下的径向移动仍保留另一套方案作对照。

本轮在模型中发现了两类限制。手指收得很紧时，部分升降位置会发生干涉。小开口下，气管与紧固件之间的空间也很小。后续规划要根据手指数、开口和高度共同判断可行性。下一步用无动力试装件测量换向间隙、气管拖拽和指尖变形，再决定哪些动作可以进入技能库。当前结果来自几何检查和简化受力分析，实物验证仍待完成。

## D2.23　障碍物更高时，闲置手指还能避开吗？

本轮在更高的障碍物之间放置同一个纸盒，比较两种机构各自的双指和四指配置。四种装配模型中，仅一种对置双指配置在指定入口姿态下完成了无干涉的垂直进场。四指配置即使抬起闲置手指，部分结构仍会碰到邻物。这给拣选决策增加了一个判断条件。除了计算指尖开口，还要用当前安装配置和管路外形检查整条进场路径。

我们还检查了手指合拢时保持指尖等高所需的运动补偿，并用有限元分析比较了关键零件的刚度。下一步先测换向空程、带管起动阻力和受力变形，再决定材料与驱动选型。两条机构路线均保留。现阶段尚无新版样机负载、抓取成功率或作业效率的实测结论。

## 前期对照　障碍物较低时的分区避让

当目标被两侧更高的物品挡住时，即使工作手指有地方伸进去，其余手指也可能先撞到邻物。我们用同一组障碍物、相同的工作指进入深度，对比了两种接近方式。

![窄通道几何对比。整体下降时两侧闲置指与障碍物干涉，分开控制高度时两侧留有间隙。示意图省略传动机构。](channel.svg)

**CAD 结果**　整体下降时，左右两侧均出现干涉。保持工作指进入深度不变、让其余手指停在较高位置后，该测试位姿没有检测到实体重叠。下一步要在台架上检查软指变形、间隙和气管拖拽是否会抵消这一收益。

## D2.22　怎样区分指尖晃动和结构变形？

当手指伸入狭窄空间，导向件很小的转角也会放大成指尖位移。我们把前后倾斜、左右倾斜和绕竖轴扭转分开比较。不同导向形式各有优势。首轮试制优先选择能同时减小两个方向倾斜、又能复用现有零件的方案。抗扭表现较好的备选方案仍需验证受力变形。

两条径向机构路线均保留。四套装配模型已重新导入并完成指定姿态的几何检查。下一步将在相同测量位置和侧向力下记录换向位移、滑动阻力与磨损，区分装配间隙和结构挠度，再确定抓取进场所需余量。暂无新版实物精度或载荷结论。

## D2.21　如何降低试制成本，同时控制晃动？

本轮为两种末端执行器设计了共用的升降导向件，并用小试片比较配合间隙。设计检查发现，局部薄壁容易影响试制，导向间隙也会放大为指尖偏移。我们调整了受力面和行程末端的限位结构，保留金属导向方案用于对照。两条机构路线仍在并行推进。

两套装配模型均已重新导入检查。下一步将记录打印耗材、工时、良率和反复滑动后的阻力与晃动，并将实测偏差用于抓取进场余量评估。现阶段尚未证实整机成本优势或实际承重。

## D2.20　怎样给闲置手指留出空间？

同一个纸盒、同一抓取开口与进入深度下，我们保持闲置指的高度不变，尝试将它们稍微向外移。连杆方案中，手指利用了机身下方原有的空隙，离纸盒更远，机头外宽仍然相同。再继续向外移，箱壁余量就会减少。

齿轮齿条方案中，一种装配方式虽然静止时没有碰撞，拆卸时气管却挡住了工具。工作指和闲置指分别选择安装位置后，所测姿态的工具通道恢复畅通。

这两项发现来自 CAD。后续决策应同时考虑工作指与闲置指、周围物体和箱壁的位置。台架上将检查实际气管形变、定位间隙和受力偏移，再比较两种机构。尚无本轮实物抓取成功率或额定载荷。

## D2.19　两条机构路线并行验证

保留齿轮齿条伸缩与平行连杆两条路线。以同一个纸盒为对象，统一抓取开口和指尖进入深度后，连杆方案离箱壁更远，齿条方案抬起的闲置手指离纸盒更远。调整齿条方案的安装档位也能减少外侧占用。以上均为几何模型结果。

**这对决策有什么影响？** 需要同时检查料箱外侧余量、非工作手指与目标的距离，以及物体表面是否容易打滑。降低假设摩擦系数后，两条路线都无法在全行程满足原定驱动力要求。下一步分开测导向间隙、传动承载和真实软指的滑移条件，先取得可比较的台架数据。

## D2.18　开口相同，为什么一个能进料箱、另一个会碰壁？

同一个纸盒、相同开口与进入深度，长指座的空余部分会先碰到箱壁。换成短指座，或者提前调整长指座上的安装位置，两种方案在相同入口姿态都能避开箱壁。四指短座相较上一轮的收拢占地面积减少约 27%，估算干重减少约 8%。这些数据来自 CAD 和质量估算。

杯子实验用几何模型比较了两种障碍物高度。对置双指在某一进场角度能越过较低的箱壁，但气管支架会碰到较高的障碍物。进场前微调腕部朝向后，两种高度下都没有检出干涉。四指构型即使抬起闲置手指，机身仍可能过宽。

**给感知与决策组的建议**　除了目标大小，还要输入邻物高度、剩余通道宽度及当前安装构型。先筛掉会发生干涉的进入和退出路径，再根据抓取能力和动作成本选择吸附、包络或混合方式。轻量驱动的额定扭矩未通过预设的双指纯摩擦夹持工况，暂不承诺载荷。

## D2.17　张开手指时，指尖能否保持同一高度？

保持手指朝向和保持指尖高度是两个不同的问题。连杆能保持指座相对手掌的角度，但指尖仍会沿圆弧升降。我们给升降机构增加了独立导向，并把高度补偿加入开口规划。名义模型中，22 个采样姿态通过了本轮几何检查。旧的紧凑收纳位则出现了新的干涉，因此下一步要实测可用范围，再交给决策模块。

针对打印支架可能晃动的问题，我们将驱动器移近各模块的径向中心线，改用包围式支架。相同假设下，四组简化计算都显示新支架变形较小。代价是自重和收纳尺寸增加。台架试验将先测滑动阻力、间隙和复位误差，再单独检查夹持力矩与指尖挠度。暂不申报额定载荷。

## D2.16　保持抓取开口，减少外侧占用

同一个纸盒，两侧手指的位置和高度都相同，机械臂能否在更窄的空间里接近它？本轮在同一抓取位姿下对比了三种手动安装位置。调整安装位置并重新分配伸展与升降行程后，其中一种构型的横向外廓缩小了约 19%。代价是抓取小物体时的最小开口变大，气管余量也需要重新调整。

两个候选机构现在都有三档安装位置。我们用装反、未解锁就拉出等操作检查了几何限位，并保留了拆装过程中的干涉案例。下一步先做小样，测量多次拆装后的指尖偏差和管线牵引力。紧固件防松、承载能力及带压工作仍待实测。

**与决策模块的关系**　手动安装位置属于当前设备状态。规划器在这个状态下选择可行的抓取姿态、开口和手指高度。只有同时满足接触位置、周边空间和管线约束的动作才进入候选集合。以上为设计目标，尚未完成机器人实测。

## D2.15　两种方案都要能装、能拆

更换一根手指所在的模块时，其他三根能不能留在原位？

两种方案现在可以共用一个拆装姿态。仿真中，保留相邻模块和它们的管线，先断开待拆模块的管线、解除锁定，再将它抬起后向外取出。两种方案各检查了 40 个位置，均未发现实体重叠。提前向外拉则两种方案都会卡住。这个结果说明操作顺序也要写进系统约束。

- **结构改进**　一个方案增加了运动件的避让空间，另一个方案为手指关节增加了支撑。实际刚度和松动程度还要测量。
- **新方案筛选**　第三种方案能在理论上抵消伸展时的高度变化，但四种候选布局在中间位置都有干涉。先保留设计记录，继续改进前两种方案。
- **下一项台架实验**　先用小样测装配松紧，再比较连续十次拆装后的指尖位置偏差，并记录接入气管前后的变化。复装误差会影响视觉给出的抓取位姿能否准确执行。

以上为离散姿态的几何检查。实物装配、连续运动、抓取成功率及负载能力仍待验证。

## 进展汇总

| 工作项 | 已有证据 | 还需要验证 |
| --- | --- | --- |
| 伸缩与收纳 | 保留两条机械路线。早期比较中，候选方案的单侧名义行程增加约 25%。上一轮加强结构后收纳尺寸有所增加，这一轮短座降低了收拢占地 | 深度增加后，原方案在部分姿态下更窄。两条路线继续并行测试 |
| 模块化装配 | 两种方案找到共同的拆装姿态，保留提前拉出时发生干涉的反例 | 单模块拆装、重复定位、换指后的管线走向 |
| 垂直运动 | 比较了工作指与闲置指高度对避障的影响 | 实际驱动件尺寸、升降速度、受载摆动及断电保持 |
| 承载与稳定性 | 已做初步力矩估算。当前双指夹取的目标载荷仍缺少余量 | 记录质量、重心、静载变形、反向间隙和滑移 |

## 与感知、决策和实验的接口

- **感知**　给出物体位姿、可吸附面、可包络区域、邻物高度和几何不确定性。
- **决策**　联合选择目标、抓取模式、参与的手指、构型与接近位姿。空间不足时允许改变接近方向、重排顺序或放弃当前尝试。
- **执行反馈**　记录实际到位、吸附状态、夹持稳定性和失败原因。首次成功率、失败后恢复成功率、总成功率与周期时间分开统计。
- **首批验证物**　纸盒、软包装和圆柱杯。先用已知物验证，再用未参与调参的实物检查泛化。

## English summary

**D2.29.** Revised finger retention cleared a previously obstructed narrow grasp in sampled geometry. Both mechanism options retain a common tool interface with separate removal paths. The guide comparison suggests less flex, while actual line forces and the largest opening still require verification. The next bench checks cover repeated exchanges and reversal play.

**D2.28.** The requested opening can be clear at one finger height and blocked at another. We checked the service lines and tool retention, then screened an alternative order of lift and closure. The sampled poses cleared the modeled checks. Continuous motion, line drag, reversal play and repeatability after tool changes still need physical testing.

**D2.27.** The compact two-finger model reduces height while using spare mounting space. Cable bends affect the clearance needed to reach cluttered objects. We retained the modular alternative and both radial mechanisms. Physical checks of cable routing and repeatable return remain pending.

**D2.26.** We reduced the modeled parked height and checked a pose with independent fingertip heights at a fixed opening. In an offline timing study, the tips could remain level while the opening lagged the target. The next bench trial will compare measured return positions with drive feedback and examine lost position, stale readings and repeatability after reassembly. Both mechanical approaches remain active. Hardware performance is unverified.

**D2.25.** An opposed linkage pair cleared the modeled narrow approach. The rack exposed interference in both its line guide and drive, so both remain targets for repackaging. We reduced parked bulk and prepared two side-loading guide samples. An offline check now separates wall interference from untested configurations. Physical fit, retention, drive effort and picking results remain open.

**D2.24.** A revised linkage reduces the vertical compensation needed for level closing. A second radial mechanism remains in the comparison. Some narrow openings still conflict with the lift or neighbouring stations, and the pneumatic line runs close to a fastener. The next unpowered checks will measure joint play, hose drag and deflection before these poses are used in manipulation skills. Physical performance remains unverified.

**D2.23.** With taller obstacles around the same target, only one opposed pair among four modeled configurations cleared the specified vertical approach. Raising the unused fingers alone no longer provided clearance. The planner should check the installed head and service lines along the entire approach. We also evaluated height compensation during closure and compared component stiffness with finite elements. The next bench checks separate joint play, lift drag with hoses and elastic deflection. Both radial mechanisms remain under study. No hardware payload or pick success claim follows.

**D2.22.** The lift comparison separates tilt in two directions from twist about the vertical axis. The first print candidate limits both tilts and reuses earlier parts. The alternative with less angular play in twist still needs a stiffness test. Four assembly models across both radial mechanisms passed reimport and scoped pose checks. Bench work will compare reversal, drag and wear under matched conditions before updating approach margins. Physical accuracy and payload remain unverified.

**D2.21.** Both radial mechanisms now have a common printable lift-guide candidate. Small fit specimens will help compare drag, tip motion and wear against a metal-guide baseline before a full build. The CAD assemblies reopened successfully. Product cost, payload and repeatability still require physical measurements.

**D2.20.** Moving the raised fingers outward improved clearance around the same carton without increasing the linkage head’s width in one tested pose. On the rack, an air line blocked tool withdrawal even though the installed parts fit. Using different mounts on the two pairs cleared the modelled tool paths. The next bench checks will measure hose movement and deflection. Both mechanisms remain active. These are CAD findings.

**D2.19.** Both mechanisms remain active. At the same carton opening and working depth, the linkage gained wall clearance while the rack kept the raised fingers farther from the object. A different rack seat also reduced the exterior span. Both drive estimates fell short somewhere in the stroke under a lower-friction assumption. Supported bench tests will compare guide play, transmission strength and slip. These are CAD and calculation results only.

**D2.18.** In a matched carton approach, unused carrier length caused a wall collision. Both a shorter carrier and a different manual seat cleared the entry. The modeled four-finger parked area fell by about 27% and estimated dry mass by about 8% versus the previous revision. For a round cup, obstacle height changed which approach angles worked. These checks support using neighbor height, current tooling and entry clearance in grasp planning. The compact reference drive falls short in the two-finger friction-only load case. Physical fit, grip and recovery still need bench evidence.

The current study compares two end-effector designs for mixed, cluttered bins. In one CAD scene, lowering the entire tool caused two collisions. Keeping the inactive fingers higher cleared the same obstacles at equal working depth. Approach depth, available width and the installed guides all affect which design fits. Both remain under evaluation.

D2.17 separates finger orientation from contact height. Coordinated lift compensated for the linkage arc in the ideal model. We checked 22 sampled poses and found an interference in a separate, previously used parking pose. A revised support reduced calculated frame motion in four simplified comparisons while adding weight and bulk. Bench tests will measure binding, backlash and return error before any load claims.

D2.16 compares three manual mounting positions. In one matched CAD approach, changing the setup reduced the overall width by about 19% at the same finger gap and tip height. This also increased the smallest reachable gap and changed the required hose slack. The planner must account for the installed setup. No real grasp or automatic tool change is claimed.

In D2.15 both designs cleared 40 sampled removal positions each with neighboring modules present. Pulling outward too early produced interference on both. The updated designs address fastener clearance and joint support. A third concept kept the ideal contact height constant but failed the mid-stroke packaging check in all four layouts tested.

The next milestone is a supported, unpowered module test. It will measure fingertip alignment after ten refits, play, hose drag and loaded deflection. Payload, cycle time, recovery and grasp success remain unverified for this revision.

[物理验证总览 · Physical verification](../README.md) · [授权成员工程档案 · Restricted engineering archive](https://github.com/NoctisBaguette/NoctiGrip/tree/planning/end-effector-r2-20261126/docs/end_effector_r2/archive)

本页供团队和导师查看阶段进展。详细模型、工程数据、视频与历史版本保存在受限仓库，访问需要单独授权。
