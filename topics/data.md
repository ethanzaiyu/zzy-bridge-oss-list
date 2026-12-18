[返回图谱](../README.md#目录)　·　[在线筛选](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=all&group=data)

# 桥梁实测与结构基准

多桥、多工况和有限元模型，区分真实、试验与合成　·　17 项

| 资源与入口 | 科研用途与核查线索 |
| --- | --- |
| **[KW51 铁路桥监测](https://zenodo.org/records/3745914)**<br>数据与算例 | 实桥监测。按加固前、施工期与加固后切分，比较环境影响与模态变化 <br>[研究档案](../BRIDGES.md#kw51) |
| **[KW51 有限元模型](https://zenodo.org/records/17366772)**<br>数据与算例 · MATLAB 依赖 | 数值模型。和同桥实测记录配对，先核查求解器格式、测点及坐标。含蓝图、列车准静力与模态示例，原脚本依赖 MATLAB 与 Stabil。仿真和同桥观测须分栏 |
| **[Hell Bridge 试验场](https://zenodo.org/records/14632942)**<br>数据与算例 | 受控试验。按施加损伤阶段留出，检查损伤识别对工况的敏感性。v4 附 100 Hz HDF5、布点图及结构图。足尺退役试验桥已经迁至新基础 <br>[研究档案](../BRIDGES.md#hell) |
| **[钢纵梁桥静动载试验](https://zenodo.org/records/15497673)**<br>数据与算例 | 受控试验。用静载响应交叉检查环境振动识别出的变化。Route 345 请用 v2。作者已修正 v1 将多个场景应变错误取自同一场景的问题 <br>[研究档案](../BRIDGES.md#rt345) |
| **[Bergsøysund 浮桥](https://zenodo.org/records/8051201)**<br>数据与算例 | 实桥监测。按风浪条件分层分析环境与结构响应的关系。发布文件为 2 Hz 与 10 Hz，风浪和浮托边界与陆上桥梁不同 <br>[研究档案](../BRIDGES.md#berg) |
| **[Gjemnessund 桥](https://zenodo.org/records/5979695)**<br>数据与算例 | 实桥监测。对齐长期风况与加速度，用不同时期检验稳定性。发布文件为 2 Hz 与 10 Hz，不能替代 200 Hz 原采样记录 <br>[研究档案](../BRIDGES.md#gjem) |
| **[瑞典钢桥监测](https://zenodo.org/records/8300495)**<br>数据与算例 | Vänersborg 铁路开启桥。按 64 次开桥事件比较已确认断裂前、中、后的信号 <br>[研究档案](../BRIDGES.md#van) |
| **[混凝土箱梁桥荷载试验](https://zenodo.org/records/18860209)**<br>数据与算例 | 荷载试验与监测。先区分已知荷载和运营事件再作对照 <br>[研究档案](../BRIDGES.md#box) |
| **[FHWA NBI](https://www.fhwa.dot.gov/bridge/nbi/ascii.cfm)**<br>数据与算例 | 桥梁资产清单。按年度核对字段定义与编码变化，研究桥龄和状态分布 |
| **[Z24 桥试验](https://bwk.kuleuven.be/bwm/z24)**<br>数据与算例 | 瑞士斜交预应力混凝土箱梁桥。对照长期温变与拆除前的分阶段损伤试验。KU Leuven 限非商业研究，需登记、致谢并引用相关论文，不得转交第三方 <br>[研究档案](../BRIDGES.md#z24) · 条款另核 · [许可](https://bwk.kuleuven.be/bwm/z24) |
| **[openLAB 损伤加载](https://zenodo.org/records/18546379)**<br>数据与算例 | 对比不同损伤阶段的激振与振动速度，按轨道车辆位置区分通过事件 <br>[研究档案](../BRIDGES.md#openload) |
| **[openLAB 混凝土硬化](https://zenodo.org/records/12735389)**<br>数据与算例 | 跟踪施工期温度和加速度，研究早龄期混凝土动力特性演变。公开上传部分为 49 天，不能按整个施工期连续数据使用 <br>[研究档案](../BRIDGES.md#early) |
| **[FLOOD-SHAB 斜拉桥](https://zenodo.org/records/20443860)**<br>数据与算例 | 对齐水文事件、索力和模态指标，识别环境扰动和缺测。约半小时一条特征记录，不含原始加速度时程。水位是上游代理量 <br>[研究档案](../BRIDGES.md#flood) |
| **[钢桁架缩尺试验](https://zenodo.org/records/15658671)**<br>数据与算例 | 根据缩尺试件的应变与位移比较不同构件缺失后的传力变化。属于实验室数据，外推前核查相似准则、支承和加载条件 <br>[研究档案](../BRIDGES.md#truss) |
| **[桁架桥连续倒塌案例库](https://zenodo.org/records/8154618)**<br>数据与算例 | 按桥型、初始损伤、破坏传播与后果检索历史案例，建立待验证的场景集合。案例字段不提供可直接标定触发阈值的同步传感器波形 <br>[研究档案](../BRIDGES.md#history) |
| **[6 米钢桁架振动基准](https://github.com/HuapingWan/Truss-Bridge-Model-Vibration-Benchmark-Dataset)**<br>数据与算例 | Q235 简支桁架模型。比较激振器与两轴车下 16 个结构状态的加速度或位移。数据下载位于仓库说明，仓库许可与外部数据使用条件分别核对 <br>[研究档案](../BRIDGES.md#q235) · 条款另核 · [许可](https://github.com/HuapingWan/Truss-Bridge-Model-Vibration-Benchmark-Dataset/blob/main/LICENSE) |
| **[Munich 试验桥样例](https://github.com/imcs-compsim/munich-bridge-data)**<br>数据与算例 · Python · MATLAB 依赖 | 复现一次加载试验的加速度、应变、力和倾角时程，用 Python 或 MATLAB 核对读数。仓库只含一组样例，完整数据另向作者申请 <br>[研究档案](../BRIDGES.md#munich) · [许可](https://github.com/imcs-compsim/munich-bridge-data/blob/main/LICENSE) |

---

[← 科研复现与工程交付](repro.md)　·　[回目录](../README.md#目录)　·　[巡检、管网与灾害数据 →](bench.md)
