# 可选：不懂M8也能从这个故事开始

本文是选择“理解已有实验/结果分析”时使用的导读，不是任何新成员的默认作业。包版本1.1.1，2026-12-02。

## 一个物理故事

桌上有一个立方体和目标放置位置。一只仿真的Panda机械臂先抓起它，再移动、释放并撤回。实验关心物体是否真的在目标区域得到支撑并稳定放好，而不只看机械臂是否走完动作。

M8在既定时刻、满足已释放并受支撑的条件后，用物理引擎施加一小段侧向力。它不是直接把物体坐标改掉；接触动力学会影响物体最后移动到哪里。力大小是实验条件，实际位移是观察到的响应，两者不是同一个量。

## 比较的三个系统

| 系统 | 能做什么 | 这个比较想回答什么 |
|---|---|---|
| Baseline | 按既定固定动作执行 | 动作执行完，物体是否成功放好？ |
| V1 | 同样的动作，加被动结果验证 | 只知道失败、却不改变动作，会不会改善物理结果？ |
| V2 | 同样的初始执行，发现失败后允许一次有限恢复 | 有依据地干预，能否挽回一部分失败，又是否损害原本成功情况？ |

原任务还定义了总动作预算、阶段截止点、成功判定等。真正读协议时要核对这些限制；不能从这个故事复制参数去启动新实验。

## 什么才算放置成功

独立任务判定包括曾抓起/抬升、现在已释放且未被夹持、由指定桌面支撑、接近目标XY、末端撤离，以及连续稳定观察。具体阈值和实现见S02及其原协议。机械臂控制器完成不直接等于这些物理事实成立。

这里的验证仍使用仿真内部状态；如果换成摄像头或触觉，哪些事实能被可靠估计是后续问题。当前结果不证明已经解决感知。

## 数据怎样组织

| 名词 | 在这份实验里是什么意思 |
|---|---|
| scene / seed | 20个共同场景种子160–179；不同系统与力条件重复使用它们 |
| condition / point_id | 六个条件：normal、force-easy-v1和四个force-probe |
| episode | 一个系统在一个场景和一个条件下的一次运行；总计20×6×3=360 |
| paired row | 同一个scene/condition下三个系统的匹配记录，共20×6=120行 |
| cell row | 一个系统/condition聚合20个scene，共3×6=18行 |
| success | 对应任务结果判定；不应替换成controller_complete |

先打印表头、看一行的含义，再决定是否写分析代码。不要把字符串False直接传给bool后认为得到了False。

## 已记录的结果与边界

S02记录Baseline和V1各70/120成功，V2为115/120。V2对50个匹配的Baseline失败尝试恢复，45个成功、5个仍失败；70个原本成功的结果保持成功且无需恢复。

五个恢复失败的记录是scene172在probe2/3/4，以及scene178在probe3/4。保留轨迹表明四个approach阶段、一个descend阶段没有在截止前达到位置条件；不能进一步断言目标绝对不可达或猜测唯一硬件根因。

这些是保留结果，不是你或你的AI刚跑出的新实验。20个scene跨条件重复使用，不能当360个独立scene；结果来自单臂、固定任务/控制与特权状态仿真，不是通用自主真机或正式迁移验证。

## 如果你选了这条路径

第一阶段：用一个健康例子、一个放置失败例子解释三系统区别，先不写代码。下一阶段：用标准库csv读下面的精简数据，先重算一个condition；再按(seed, point_id)匹配检查成功、恢复、无必要干预和退化。

之后可以任选：重算全部结果、解释一个保留失败、检查干预代价、或研究真实传感下哪些成功条件可观察。后者首先是文献/评测设计，不允许擅自启动新M9实验。每阶段保存个人研究状态与下一步。

## 来源与可离线数据

下列数字来自已检查的仓库S02/S03/S04；全文快照在本包sources目录，固定版本链接见SOURCES.md。精简数据保留S03全部120行，只减少列，未生成新测量。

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
