# NoctiGrip R2 · 复合柔性末端执行器

**挑战杯｜面向多品类无序堆叠场景的自适应柔性抓取机器人系统**

2026-12-14 更新　·　机械方案对比　·　尚未完成新版实物验证

当目标被两侧更高的物品挡住时，即使工作手指有地方伸进去，其余手指也可能先撞到邻物。我们用同一组障碍物、相同的工作指进入深度，对比了两种接近方式。

![窄通道几何对比。整体下降时两侧闲置指与障碍物干涉，分开控制高度时两侧留有间隙。示意图省略传动机构。](channel.svg)

**CAD 结果**　整体下降时，左右两侧均出现干涉。保持工作指进入深度不变、让其余手指停在较高位置后，该测试位姿没有检测到实体重叠。下一步要在台架上检查软指变形、间隙和气管拖拽是否会抵消这一收益。

## 本轮进展

| 工作项 | 已有证据 | 还需要验证 |
| --- | --- | --- |
| 伸缩与收纳 | 保留两条机械路线。候选方案的单侧名义行程增加约 25%，收起时的水平包络面积减小约 18%，高度变化很小 | 深度增加后，原方案在部分姿态下更窄。两条路线继续并行测试 |
| 模块化装配 | 检查了手指安装、工具可达性和气管空间，发现部分姿态下工具受阻 | 单模块拆装、重复定位、换指后的管线走向 |
| 垂直运动 | 比较了工作指与闲置指高度对避障的影响 | 实际驱动件尺寸、升降速度、受载摆动及断电保持 |
| 承载与稳定性 | 已做初步力矩估算。当前双指夹取的目标载荷仍缺少余量 | 记录质量、重心、静载变形、反向间隙和滑移 |

## 与感知、决策和实验的接口

- **感知**　给出物体位姿、可吸附面、可包络区域、邻物高度和几何不确定性。
- **决策**　联合选择目标、抓取模式、参与的手指、构型与接近位姿。空间不足时允许改变接近方向、重排顺序或放弃当前尝试。
- **执行反馈**　记录实际到位、吸附状态、夹持稳定性和失败原因。首次成功率、失败后恢复成功率、总成功率与周期时间分开统计。
- **首批验证物**　纸盒、软包装和圆柱杯。先用已知物验证，再用未参与调参的实物检查泛化。

## English summary

The current study compares two end-effector designs for mixed, cluttered bins. In one CAD scene, lowering the entire tool caused two collisions. Keeping the inactive fingers higher cleared the same obstacles at equal working depth. The newer candidate has a smaller parked footprint, but the earlier design still fits some deeper approaches better. Both remain under evaluation.

The next milestone is a supported, unpowered module test. It will measure access, play, hose drag and loaded deflection. Payload, cycle time, recovery and grasp success remain unverified for this revision.

[物理验证总览 · Physical verification](../README.md) · [授权成员工程档案 · Restricted engineering archive](https://github.com/NoctisBaguette/NoctiGrip/tree/planning/end-effector-r2-20261126/docs/end_effector_r2/archive)

本页供团队和导师查看阶段进展。详细模型、工程数据、视频与历史版本保存在受限仓库，访问需要单独授权。
