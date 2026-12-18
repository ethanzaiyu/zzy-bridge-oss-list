# 桥梁监测与试验档案

[并排比较](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=bridges) · [返回图谱](README.md) · [全部档案 CSV](data/bridges.csv) · [布点核查表](data/field-template.csv)

按证据类型选数据。这里收录在役监测、受控试验、模型试件、现场检测、工程报告与历史案例，同一座桥可以有多个研究阶段。主记录和补充材料均可直接打开。


<details>
<summary>数据使用边界与布点核查表</summary>

- 先看记录粒度。波形、降采样文件、半小时特征和事故条目回答的问题不同。
- 依据发布方说明、报告与论文整理。未核实的土层、材料参数、支座刚度和接触条件不能默认取零。
- 按桥梁、独立事件或试次留出测试数据。若缺少独立真值或同步时标，报告缺口，暂不估算触发提前量。
- 本专题用于筛选研究证据，不能单独决定实桥安装位置、报警阈值或安全结论。

## 布点核查表

复制 [空白记录表](data/field-template.csv)，每份记录对应一个工况和一组通道。不同构件和测轴逐项增加通道行，关键参数标明资料页码或文件编号。先登记证据类型，缺项填“待核”，不在公开仓库填写现场信息。

参见 [LTBP 现场研究规程](https://rosap.ntl.bts.gov/view/dot/35722)（2016 年版）。下列链接按官方馆藏 PDF 页序定位，阅读器忽略页码时可在文件内搜索章节编号。工程项目另核适用标准。

- [构件编号 · PDF 第 141 页](https://rosap.ntl.bts.gov/view/dot/35722/dot_35722_DS1.pdf#page=141)　`FLD-OP-SC-002`
- [局部坐标 · PDF 第 147 页](https://rosap.ntl.bts.gov/view/dot/35722/dot_35722_DS1.pdf#page=147)　`FLD-OP-SC-003`
- [冲击回波 · PDF 第 211 页](https://rosap.ntl.bts.gov/view/dot/35722/dot_35722_DS1.pdf#page=211)　`FLD-DC-NDE-004`

配套路线包括 [报警器选点与盲测](ROUTES.md#r17)、[多源采集与时间对齐](ROUTES.md#r18)、[多源检测与桥面脱层复核](ROUTES.md#r19) 和 [地震触发与事后研判](ROUTES.md#r20)。

</details>

## 按工况找数据

<a name="van"></a>

<details>
<summary><strong>01　Vänersborg</strong>　·　在役异常</summary>

[瑞典钢桥监测](https://zenodo.org/records/8300495) · [布点论文](https://doi.org/10.1016/j.dib.2023.109729)

| 维度 | 研究记录 |
| --- | --- |
| 桥型与边界 | 瑞典铁路单叶开启桥，铆接钢桁架。开桥时构件及传感器随桥叶转动。 |
| 工况与标签 | 64 次开桥事件，覆盖经核实的断裂出现前、期间及之后。 |
| 测点与通道 | A1–A5 共 5 个加速度计，SG1–SG16 记录杆件应变。另有倾角和气象。桥闭合时 A4 测水平方向，其余测竖向。 |
| 采样与文件 | CSV，200 Hz 采样，论文列出 50 Hz 低通。以原文图 6、7 核轴向及截面位置。 |
| 可以研究 | 把整次开桥作为分组单元，控制开度和气象后检查异常能否跨事件复现。 |
| 不能据此推断 | 64 次开桥不能视作 64 次独立断裂。未确认断裂时标前，不能估算预警提前量。 |

[与另一份档案比较](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=bridges&left=van) · [回目录 ↑](#按工况找数据)

</details>

<a name="hell"></a>

<details>
<summary><strong>02　Hell Bridge</strong>　·　受控损伤</summary>

[Hell Bridge 试验场](https://zenodo.org/records/14632942) · [试验场](https://www.ntnu.edu/kt/hell-test-arena) · [尺寸](https://link.springer.com/article/10.1007/s13349-025-01035-4) · [测点图](https://link.springer.com/article/10.1007/s13349-021-00530-8)

| 维度 | 研究记录 |
| --- | --- |
| 桥型与边界 | 挪威退役铆接钢桁架铁路桥，长 35 m、宽 4.5 m。足尺结构迁至试验场新基础。 |
| 工况与标签 | 对照基准和已知损伤状态，用模态激振器施加激励。 |
| 测点与通道 | 数据含结构加速度、应变和激励端加速度。相关试验论文在桥面下与侧桁布置加速度计，具体通道以本版布点图为准。 |
| 采样与文件 | v4 提供 data_100Hz.h5、Sensor layout.pdf、Drawings.pdf 及读取示例。100 Hz 是处理后采样率。 |
| 可以研究 | 按试次留出数据，在相同测点预算下比较不同布点方案，再逐个屏蔽通道检查鲁棒性。 |
| 不能据此推断 | 基础已变更，受控激振与在役车流的条件不同。损伤阶段标签不能给出实桥垮塌触发时刻。 |

[与另一份档案比较](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=bridges&left=hell) · [回目录 ↑](#按工况找数据)

</details>

<a name="galena"></a>

<details>
<summary><strong>03　Galena Creek</strong>　·　工程报告</summary>

[Galena Creek 监测系统](https://rosap.ntl.bts.gov/view/dot/64360)

| 维度 | 研究记录 |
| --- | --- |
| 桥型与边界 | 美国内华达州，两幅七跨钢筋混凝土双室箱梁桥，每幅长 526.2 m。第三跨长 210 m，由钢筋混凝土拱支承。第 2、4 跨设带弹性支承的铰。 |
| 工况与标签 | 报告记录北行桥地震监测与辅助监测系统，兼顾车辆、风和温度响应。 |
| 测点与通道 | 15 个位置布设 33 个单轴加速度计，覆盖墩顶、墩底、拱及上部结构。另设三轴地震仪，以及温度、风、位移和倾角监测。 |
| 采样与文件 | 报告第 3 章含布置图与安装说明。查表 3-1 核对通道和轴向。当前入口提供技术报告，未核到可供回放的原始事件包。 |
| 可以研究 | 参考同一位置配置多测轴的做法，区分单轴故障与整点通信故障，设计震后事件报告。 |
| 不能据此推断 | 15 个位置与 33 个加速度计口径不同。该桥的通道配置和触发规则不能直接套用到其他桥梁。 |

[与另一份档案比较](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=bridges&left=galena) · [回目录 ↑](#按工况找数据)

</details>

<a name="q235"></a>

<details>
<summary><strong>04　6 米钢桁架</strong>　·　模型试验</summary>

[6 米钢桁架振动基准](https://github.com/HuapingWan/Truss-Bridge-Model-Vibration-Benchmark-Dataset)

| 维度 | 研究记录 |
| --- | --- |
| 桥型与边界 | Q235 钢桁架模型，主跨 6.0 m、两侧各 0.7 m，主跨简支，杆件采用螺栓连接。 |
| 工况与标签 | 1 组基准和 15 组竖杆截面变化工况。分别有白噪声激振和三种车重的双轴模型车通过试验。 |
| 测点与通道 | 12 个加速度计、5 个位移传感器。不同激励模式下的实录通道不同，按仓库布点图定位。 |
| 采样与文件 | 采样率 512 Hz。激振试验记录 512 s 加速度，过车试验记录 40 s 加速度及位移。按仓库说明访问外部文件。 |
| 可以研究 | 在一种激励下选点，留出另一种激励复核。相同通道预算下比较异常定位与位移重构。 |
| 不能据此推断 | 截面变化属于受控模拟损伤。模型车和试件的响应幅值、频率及触发时间不能直接换算到在役实桥。 |

[与另一份档案比较](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=bridges&left=q235) · [回目录 ↑](#按工况找数据)

</details>

<a name="munich"></a>

<details>
<summary><strong>05　Munich 试验桥</strong>　·　荷载试验</summary>

[Munich 试验桥样例](https://github.com/imcs-compsim/munich-bridge-data)

| 维度 | 研究记录 |
| --- | --- |
| 桥型与边界 | 慕尼黑试验桥。入口提供小样本及可视化程序，几何、边界与测轴需按原文和数据字段核对。 |
| 工况与标签 | 仓库附 2022 年 4 月 11 日的一次加载试验样本。 |
| 测点与通道 | 样本覆盖加速度、应变、力、倾角四类传感器。 |
| 采样与文件 | 样本采样率 100 Hz。附 Python 与 MATLAB 例程，约 3 TB 全量数据需向作者申请。 |
| 可以研究 | 复现各类通道读取和绘图，核查量纲、符号与时间轴，为台架数据导入做准备。 |
| 不能据此推断 | 单次加载无法评估长期漂移或跨季节误报率。仓库公开不表示全量观测已随代码发布。 |

[与另一份档案比较](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=bridges&left=munich) · [回目录 ↑](#按工况找数据)

</details>

<a name="sdnet"></a>

<details>
<summary><strong>06　SDNET2021</strong>　·　现场无损检测</summary>

[SDNET2021](https://commons.und.edu/data/19/) · [预处理子集](https://github.com/ehoxha91/impact_echo_datasets) · [方法报告](https://rosap.ntl.bts.gov/view/dot/54794)

| 维度 | 研究记录 |
| --- | --- |
| 桥型与边界 | 美国北达科他州 Grand Forks 五座在役混凝土桥面板。按桥号和空间位置管理样本。 |
| 工况与标签 | 2020 年夏现场检测。按现场凿除范围建立无脱层、上层钢筋网上方脱层及下方脱层三类真值。 |
| 测点与通道 | 冲击回波、探地雷达和红外热成像结合标注地图。先核对不同测线的方向与空间坐标。 |
| 采样与文件 | 1,936 条标注冲击回波信号与 5 幅标注红外拼接图，另有标注雷达信号。注意区分原始数据与后续裁剪、上采样子集。 |
| 可以研究 | 按整座桥留出，比较单一检测方法与多源融合对不同深度脱层的识别能力。 |
| 不能据此推断 | 同一桥面的相邻像素与测点不能算独立桥样本。局部缺陷图不能直接给出全桥承载力或失效时间。 |

[与另一份档案比较](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=bridges&left=sdnet) · [回目录 ↑](#按工况找数据)

</details>

<a name="rt345"></a>

<details>
<summary><strong>07　Route 345</strong>　·　受控损伤</summary>

[钢纵梁桥静动载试验](https://zenodo.org/records/15497673)

| 维度 | 研究记录 |
| --- | --- |
| 桥型与边界 | 美国纽约州 Waddington，跨 Big Sucker Brook 的钢纵梁桥。跨度和支座约束待核。 |
| 工况与标签 | 拆除更换前进行机械损伤试验。比较损伤前后的车辆通过和卡车三处停载。 |
| 测点与通道 | 车过桥记录双轴加速度，静载记录应变。两类试验要分别核对工况编号。 |
| 采样与文件 | 使用 v2 的 Rt345Bridge.h5。v1 汇编脚本误把多个场景的应变取自同一场景。 |
| 可以研究 | 固定停载位置比较应变变化，再检查独立车次的振动特征是否支持相同判断。 |
| 不能据此推断 | 静载应变和过车加速度来自不同试验，不宜直接拼成同步多通道样本。 |

[与另一份档案比较](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=bridges&left=rt345) · [回目录 ↑](#按工况找数据)

</details>

<a name="z24"></a>

<details>
<summary><strong>08　Z24</strong>　·　受控损伤</summary>

[Z24 桥试验](https://bwk.kuleuven.be/bwm/z24)

| 维度 | 研究记录 |
| --- | --- |
| 桥型与边界 | 瑞士斜交后张预应力混凝土双室箱梁桥，跨径 14 + 30 + 14 m。中墩与主梁固结，桥台柱与梁间设混凝土铰。 |
| 工况与标签 | 先长期监测，再于拆除前开展分阶段试验，包括降墩、混凝土剥落和预应力筋损伤。 |
| 测点与通道 | 短期试验在桥面和两座桥墩布网，共 291 个自由度，分 9 次布置，保留 5 个参考通道。 |
| 采样与文件 | 短期受迫振动试验为 100 Hz，抗混叠滤波截止 30 Hz。需登记，限非商业研究，按要求致谢和引用，不得转交数据。 |
| 可以研究 | 分开建模季节性变化与受控损伤，用共同参考通道对齐不同批次振型。 |
| 不能据此推断 | 291 个自由度不能当作同步安装的 291 台传感器。人工降墩记录也不能替代实际场地土参数。 |

[与另一份档案比较](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=bridges&left=z24) · [回目录 ↑](#按工况找数据)

</details>

<a name="kw51"></a>

<details>
<summary><strong>09　KW51</strong>　·　运营与加固</summary>

[KW51 铁路桥监测](https://zenodo.org/records/3745914) · [测点布置](https://bwk.kuleuven.be/bwm/kw51) · [同桥有限元模型](https://zenodo.org/records/17366772) · [统计复算](https://github.com/wittenberg/CAFDA-SHM_code)

| 维度 | 研究记录 |
| --- | --- |
| 桥型与边界 | 比利时鲁汶钢系杆拱铁路桥，长 115 m、宽 12.4 m，双线有砟曲线轨道。 |
| 工况与标签 | 15 个月，覆盖斜杆连接加固前、施工期和加固后。分别提供列车经过和环境振动片段。 |
| 测点与通道 | 桥面与拱肋各 6 个单轴加速度计，另测桥面、斜杆和钢轨应变，鲁汶侧布置纵向位移传感器，并有温湿度。 |
| 采样与文件 | 按日提供列车及环境振动窗口和模态跟踪结果。另有同桥蓝图、MATLAB / Stabil 模态及准静力算例。 |
| 可以研究 | 将实测点匹配至模型节点和自由度，按加固阶段与温度分组，用留出车次检查虚拟传感。 |
| 不能据此推断 | 加固前后可比较状态变化。数据窗口不覆盖所有车次，模型输出不能当作实测缺失段。 |

[与另一份档案比较](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=bridges&left=kw51) · [回目录 ↑](#按工况找数据)

</details>

<a name="openload"></a>

<details>
<summary><strong>10　openLAB · 加载</strong>　·　受控损伤</summary>

[openLAB 损伤加载](https://zenodo.org/records/18546379)

| 维度 | 研究记录 |
| --- | --- |
| 桥型与边界 | 德国包岑专为研究建造的预应力混凝土模型桥，结构尺寸及支承形式待查试验图纸。 |
| 工况与标签 | 2025 年 5 月 5–7 日破坏性加载试验，多个损伤状态下施加扫频与噪声激励。 |
| 测点与通道 | 记录激振器产生的加速度和第 1、2 跨检波器振动速度，还提供轨道车辆通过时的位置。 |
| 采样与文件 | v1 附测点布置 PDF，先核通道编号、量纲和各文件采样率。 |
| 可以研究 | 固定激励类型比较各损伤阶段传递特性，用轨道车辆位置区分过车影响。 |
| 不能据此推断 | 速度和加速度不能直接比较幅值。研究模型桥的加载阶段不能换算为在役桥事故发生概率。 |

[与另一份档案比较](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=bridges&left=openload) · [回目录 ↑](#按工况找数据)

</details>

<a name="box"></a>

<details>
<summary><strong>11　混凝土箱梁</strong>　·　荷载试验</summary>

[混凝土箱梁桥荷载试验](https://zenodo.org/records/18860209)

| 维度 | 研究记录 |
| --- | --- |
| 桥型与边界 | 安装监测系统的混凝土箱梁桥。发布摘要未列出桥名、跨径、支座和材料强度。 |
| 工况与标签 | 车辆通过和静力加载，先按试验记录区分动态与静态工况。 |
| 测点与通道 | 加速度、倾角、温度和应变时程。具体截面、测轴与安装方式待核。 |
| 采样与文件 | v1 为 load_test_boxgirder_bridge.zip。读取元数据后再确定采样、同步和单位。 |
| 可以研究 | 固定荷载类别考察温度影响，对比倾角与应变的重复性。 |
| 不能据此推断 | 发布说明未给出已确认损伤序列，不能把不同载荷直接标成不同损伤等级。 |

[与另一份档案比较](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=bridges&left=box) · [回目录 ↑](#按工况找数据)

</details>

<a name="berg"></a>

<details>
<summary><strong>12　Bergsøysund</strong>　·　环境响应</summary>

[Bergsøysund 浮桥](https://zenodo.org/records/8051201) · [布点与浮箱](https://www.ntnu.edu/kt/research/dynamics/monitoring/bergsoysund)

| 维度 | 研究记录 |
| --- | --- |
| 桥型与边界 | 挪威钢桁架浮桥，全长 931 m，7 座混凝土浮箱支承，端部支承且无中间系泊。 |
| 工况与标签 | 2014–2018 年风浪、位移和加速度监测。按海况划分数据。 |
| 测点与通道 | 项目列出 14 个三轴加速度计、5 个风速仪、6 个波浪雷达、1 个 GNSS 位移传感器。各期有效通道需核文件。 |
| 采样与文件 | v5 发布两档 HDF5 数据，经 200 Hz 原始采样降到 2 Hz 和 10 Hz。 |
| 可以研究 | 配对风速、波浪和桥梁低频响应，测试海况改变引起的误报。 |
| 不能据此推断 | 降采样数据不能恢复原始高频冲击。浮箱支承下的响应不能直接外推至陆上固定墩桥。 |

[与另一份档案比较](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=bridges&left=berg) · [回目录 ↑](#按工况找数据)

</details>

<a name="gjem"></a>

<details>
<summary><strong>13　Gjemnessund</strong>　·　环境响应</summary>

[Gjemnessund 桥](https://zenodo.org/records/5979695) · [仪器与位置](https://www.ntnu.edu/kt/research/dynamics/monitoring/gjemnessund)

| 维度 | 研究记录 |
| --- | --- |
| 桥型与边界 | 挪威悬索桥，全长 1,257 m，主跨 623 m，钢箱梁与混凝土桥塔。 |
| 工况与标签 | 公开部分为 2013–2018 年风速与加速度记录。 |
| 测点与通道 | 项目列出 2 个三轴加速度计和 1 个风速仪，位置见校方图 2。 |
| 采样与文件 | v1 为 HDF5 文件，发布 2 Hz 和 10 Hz 两档降采样数据，原采样率为 200 Hz。 |
| 可以研究 | 按风向和风速分层建立低频振动基线，跨年份检验误报。 |
| 不能据此推断 | 两个加速度测点难以支持任意局部损伤定位。公开文件无法还原高频瞬态。 |

[与另一份档案比较](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=bridges&left=gjem) · [回目录 ↑](#按工况找数据)

</details>

<a name="flood"></a>

<details>
<summary><strong>14　FLOOD-SHAB</strong>　·　环境响应</summary>

[FLOOD-SHAB 斜拉桥](https://zenodo.org/records/20443860)

| 维度 | 研究记录 |
| --- | --- |
| 桥型与边界 | 斜拉桥案例，具体几何和基础待核。水位取自约 3 km 上游的 Saline River 水文站。 |
| 工况与标签 | 2026 年 4 月水文事件，含上游水位站数据中断。缺测段不能按低水位处理。 |
| 测点与通道 | 记录模态、加速度均方根与最大值、位移计和拉索荷载传感器均值，以及气象与代理水位。 |
| 采样与文件 | 每行对应约 30 分钟记录的汇总特征，未提供原始加速度波形。 |
| 可以研究 | 对齐水文与气象变量，做缺失敏感性分析，检查环境变化下的特征漂移。 |
| 不能据此推断 | 代理水位不能作为桥址实测水深或冲刷深度，汇总值不能验证毫秒级触发。 |

[与另一份档案比较](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=bridges&left=flood) · [回目录 ↑](#按工况找数据)

</details>

<a name="early"></a>

<details>
<summary><strong>15　openLAB · 早龄期</strong>　·　施工监测</summary>

[openLAB 混凝土硬化](https://zenodo.org/records/12735389)

| 维度 | 研究记录 |
| --- | --- |
| 桥型与边界 | 德国包岑 openLAB 研究桥施工期。结构状态随混凝土硬化演变。 |
| 工况与标签 | 公开片段从 2024 年 1 月 22 日至 3 月 11 日，覆盖 49 天。 |
| 测点与通道 | 记录加速度和温度，布设及采集系统见随附资料。 |
| 采样与文件 | v3 仅上传部分观测，按文件逐日核实可用时间窗。 |
| 可以研究 | 把龄期、温度和动力特性联合分析，避免把正常硬化误判为结构异常。 |
| 不能据此推断 | 施工状态与成桥加载试验的边界不同。不同阶段的通道不能仅凭同名拼接。 |

[与另一份档案比较](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=bridges&left=early) · [回目录 ↑](#按工况找数据)

</details>

<a name="truss"></a>

<details>
<summary><strong>16　缩尺钢桁架</strong>　·　缩尺试验</summary>

[钢桁架缩尺试验](https://zenodo.org/records/15658671)

| 维度 | 研究记录 |
| --- | --- |
| 桥型与边界 | 缩尺钢桁架桥试件。相似比、支承和材料实测参数须回到试验说明查证。 |
| 工况与标签 | 系列试验涉及不同构件移除后的响应。 |
| 测点与通道 | 位移传感器和应变计，构件对应关系按原始工作表核对。 |
| 采样与文件 | v1 提供 XLSX 试验记录。先核每列单位、试次、测点和基准状态。 |
| 可以研究 | 按试次对比局部应变和整体位移变化，为传力路径假设提供对照。 |
| 不能据此推断 | 缺少相似关系和边界对应时，无法把试件响应幅值或时标直接移用于实桥。 |

[与另一份档案比较](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=bridges&left=truss) · [回目录 ↑](#按工况找数据)

</details>

<a name="history"></a>

<details>
<summary><strong>17　历史连续倒塌</strong>　·　案例汇编</summary>

[桁架桥连续倒塌案例库](https://zenodo.org/records/8154618)

| 维度 | 研究记录 |
| --- | --- |
| 桥型与边界 | 多座桁架桥的历史案例，含几何和结构背景。每座桥的尺寸、材料和支承需逐案核实。 |
| 工况与标签 | 汇编初始损伤、传播过程、倒塌和后果信息。 |
| 测点与通道 | 案例描述，未见可直接使用的同钟多测点时程。 |
| 采样与文件 | 1.0 版案例数据库，追溯原始事故材料时记录来源层级和冲突。 |
| 可以研究 | 按桥型和破坏路径建立情景清单，明确每个机理需要的独立观测。 |
| 不能据此推断 | 案例条目不能冒充传感器波形、独立负例或总体暴露量，不能据此估算漏报率或事故率。 |

[与另一份档案比较](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=bridges&left=history) · [回目录 ↑](#按工况找数据)

</details>
