<picture>
  <source media="(max-width: 600px)" srcset="assets/small.svg">
  <img src="assets/cover.svg" width="100%" alt="Bridge Atlas · 桥梁科研工具图谱">
</picture>

<p align="center">
  <strong>430 个独立入口</strong>　·　29 个方向　·　20 条实战路线
</p>
<p align="center">
  <a href="https://ethanzaiyu.github.io/zzy-bridge-oss-list/"><strong>打开在线图谱 ↗</strong></a> · <a href="#目录">全部资源</a> · <a href="BRIDGES.md">桥梁档案</a> · <a href="ROUTES.md">实战路线</a> · <a href="METHOD.md">核验说明</a>
</p>

从一根拉索的频率识别，到一座城市的管网与桥梁韧性。**点击资源名直达上游**。每个项目写明能解决的问题、使用方式和核查线索。

**[并排比较桥梁数据 ↗](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=bridges)** · [20 项优先试用](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=focus) · [按任务选工具](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=ways) · [数据基准](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=datasets)

**[下载离线版 HTML](https://raw.githubusercontent.com/ethanzaiyu/zzy-bridge-oss-list/main/index.html)**　·　[浏览 CSV](data/tools.csv)　·　[结构化数据](data/catalog.json)

> [在线版](https://ethanzaiyu.github.io/zzy-bridge-oss-list/)支持搜索、收藏、筛选替代软件、导出 CSV 和复制 Codex / Claude Code 试用任务。需离线使用时，在 [HTML 文件页](index.html) 点击下载图标并用浏览器打开。

## 桥梁监测专题

[查看 17 份档案](BRIDGES.md) · [布点核查表](data/field-template.csv) · [按布点与采集筛选](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=all&group=placement)

| 现在要回答的问题 | 先看哪些数据 | 关键区别 |
| --- | --- | --- |
| 加速度计数量与安装位置怎样区分？ | [Galena Creek 和 6 米钢桁架](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=bridges&left=galena&right=q235) | 实桥系统设计和模型试验通道需分开核对 |
| 能否在不同试次识别损伤？ | [Hell Bridge 和 Route 345](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=bridges&left=hell&right=rt345) | 激振、车辆通过、静载需分别标注 |
| 异常源于环境还是结构变化？ | [Vänersborg 和 KW51](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=bridges&left=van&right=kw51) | 经核实的断裂和计划内加固需要不同标签 |
| 这些数据能验证瞬时触发吗？ | [openLAB 和 FLOOD-SHAB](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=bridges&left=openload&right=flood) | 时程与半小时特征的时间分辨率不同 |

## 优先试用

| 研究任务 | 推荐起点 |
| --- | --- |
| 实桥监测 | [pyOMA2](https://github.com/dagghe/pyOMA2) · [SciPy](https://github.com/scipy/scipy) · [ruptures](https://github.com/deepcharles/ruptures) · [DuckDB](https://github.com/duckdb/duckdb) |
| 测点与采集 | [PySensors](https://github.com/dynamicslab/pysensors) · [OptiSens](https://github.com/scanteroch/OptiSens) · [PyMeasure](https://github.com/pymeasure/pymeasure) · [h5py](https://github.com/h5py/h5py) |
| 有限元与抗震 | [OpenSeesPy](https://github.com/zhuminjie/OpenSeesPy) · [opstool](https://github.com/yexiang92/opstool) · [Gmsh](https://gmsh.info/) · [PyVista](https://github.com/pyvista/pyvista) |
| 双目与巡检 | [OpenCV](https://github.com/opencv/opencv) · [OpenCorr](https://github.com/vincentjzy/OpenCorr) · [Open3D](https://github.com/isl-org/Open3D) |
| 压电与装置 | [SfePy](https://github.com/sfepy/sfepy) · [ngspice](https://ngspice.sourceforge.io/) · [build123d](https://github.com/build123d/build123d) |
| 生命线与火灾 | [WNTR](https://github.com/USEPA/WNTR) · [PySWMM](https://github.com/pyswmm/pyswmm) · [FDS](https://github.com/firemodels/fds) · [FDSReader](https://github.com/FireDynamics/fdsreader) |
| 论文与专利 | [ZZY Paper Review](https://github.com/ethanzaiyu/zzy-paper-review-JCR-1) · [Patent Drafting Skills](https://github.com/Xuzhen-Li/patent-drafting-skills) |

[进入实战路线 →](ROUTES.md)　按准备材料、操作步骤和验收条件组合使用。工具顺序仅供选型，数据接口需单独验证。

## 目录

点击方向跳到对应列表。GitHub 页面可用浏览器查找项目名。交互版可搜索 MIDAS、Abaqus、COMSOL、ArcGIS、MATLAB、Origin 等软件名，按具体功能筛选替代方案。

**结构与监测**　[结构健康监测与模态 19](#shm) · [布点与同步采集 17](#placement) · [传感器质量与异常 16](#quality) · [疲劳与结构耐久 9](#fatigue) · [桥梁结构与车桥耦合 17](#bridge) · [有限元与多物理场 15](#fem) · [网格与仿真后处理 9](#mesh) · [风工程与流固耦合 9](#wind)

**测量与装备**　[双目视觉与位移测量 13](#vision) · [无人机巡检与无损检测 20](#inspect) · [摄影测量与点云 16](#cloud) · [参数化 CAD 与工程制图 13](#cad) · [压电俘能与低功耗硬件 12](#energy) · [BIM 与数字孪生 19](#bim)

**城市与灾害**　[地震、岩土与区域韧性 15](#quake) · [供排水与内涝 17](#water) · [隧道火灾与疏散 7](#fire) · [空间分析与遥感 15](#gis) · [交通荷载与应急调度 9](#traffic) · [物联网、告警与设备管理 18](#iot)

**计算与成果**　[数值计算与统计 15](#science) · [反演、降阶与优化 24](#inverse) · [论文、专利与科研 Skills 13](#papers) · [文献、专利检索与文档解析 16](#library) · [学术绘图与成果输出 17](#write) · [本地 AI 与科研应用 17](#local) · [科研复现与工程交付 13](#repro)

**实测与基准**　[桥梁实测与结构基准 17](#data) · [巡检、管网与灾害数据 13](#bench)

> [!NOTE]
> 核对日期为 2026-12-18。355 个公开仓库经 GitHub 元数据核对，75 个网页已核对入口。开源工具、研究原型、数据及在线服务分列。公开访问不代表可自由再分发，代码、权重、数据及商业服务需分别看许可。

<a name="shm"></a>

## 01　结构健康监测与模态

加速度、应变、拉索与桥梁振动识别　·　19 项　·　[回目录 ↑](#目录)

| 资源与入口 | 科研用途与核查线索 |
| --- | --- |
| **[pyOMA2](https://github.com/dagghe/pyOMA2)**<br>Python | 从多通道环境振动识别频率、阻尼和振型，比较 FDD 与 SSI 稳定图 <br>[许可](https://github.com/dagghe/pyOMA2/blob/main/LICENSE) · [PyPI](https://pypi.org/project/pyoma-2/) · 功能对照 ARTeMIS |
| **[pyOMA](https://github.com/pyOMA-dev/pyOMA)**<br>Python | 处理多测次环境激励记录，复核参考测点与模态拼接 <br>[许可](https://github.com/pyOMA-dev/pyOMA/blob/master/LICENSE) · 功能对照 ARTeMIS |
| **[pyomac](https://github.com/ajansen-tub/pyomac)**<br>Python | 用协方差驱动子空间辨识交叉核对桥梁模态 <br>[许可](https://github.com/ajansen-tub/pyomac/blob/main/LICENSE) · [PyPI](https://pypi.org/project/pyomac/) |
| **[pyFRF](https://pypi.org/project/pyFRF/)**<br>Python | 从力锤输入与加速度输出估计频响和相干性 <br>[PyPI](https://pypi.org/project/pyFRF/) · 功能对照 LMS Test.Lab |
| **[pyEMA](https://pypi.org/project/pyEMA/)**<br>Python | 通过频响函数拟合试验模态，检查与环境激励结果的差别 <br>[PyPI](https://pypi.org/project/pyEMA/) |
| **[pyFBS](https://pypi.org/project/pyFBS/)**<br>Python | 在频域连接试验和数值子结构，复核接口方向与自由度 <br>[PyPI](https://pypi.org/project/pyFBS/) |
| **[sdynpy](https://github.com/sandialabs/sdynpy)**<br>Python | 整理振动试验几何、时程和模态，对照 MAC 与频响 <br>[许可](https://github.com/sandialabs/sdynpy/blob/main/LICENSE) |
| **[SciPy](https://github.com/scipy/scipy)**<br>Python | 滤波、Welch 功率谱与峰值识别，复核拉索频峰间距 <br>[许可](https://github.com/scipy/scipy/blob/main/LICENSE.txt) · [PyPI](https://pypi.org/project/scipy/) · 功能对照 MATLAB Signal Processing |
| **[ObsPy](https://github.com/obspy/obspy)**<br>Python | 读取 MiniSEED、校对地震事件时间窗与仪器响应 <br>[许可](https://github.com/obspy/obspy/blob/master/LICENSE.txt) · [PyPI](https://pypi.org/project/obspy/) |
| **[PyWavelets](https://github.com/PyWavelets/pywt)**<br>Python | 用连续小波追踪车辆过桥时的瞬态频带 <br>[许可](https://github.com/PyWavelets/pywt/blob/main/LICENSE) · [PyPI](https://pypi.org/project/pywavelets/) · 功能对照 MATLAB Wavelet |
| **[PyEMD](https://github.com/laszukdawid/PyEMD)**<br>Python | 对非平稳信号做经验模态分解，检查端点效应 <br>[许可](https://github.com/laszukdawid/PyEMD/blob/master/LICENSE.md) |
| **[librosa](https://github.com/librosa/librosa)**<br>Python | 提取冲击声的时频特征，先校对采样率与幅值归一化 <br>[许可](https://github.com/librosa/librosa/blob/main/LICENSE.md) |
| **[python-control](https://github.com/python-control/python-control)**<br>Python | 建立状态空间模型，比较阻尼器参数对结构响应的影响 <br>[许可](https://github.com/python-control/python-control/blob/main/LICENSE) · 功能对照 Simulink |
| **[FilterPy](https://github.com/rlabbe/filterpy)**<br>Python | 用卡尔曼滤波融合低频位移与高频加速度，记录噪声假设 <br>[许可](https://github.com/rlabbe/filterpy/blob/master/LICENSE) · [PyPI](https://pypi.org/project/filterpy/) |
| **[pyKalman](https://github.com/pykalman/pykalman)**<br>Python | 对含缺测的状态序列做平滑，区分在线估计与事后平滑 <br>[许可](https://github.com/pykalman/pykalman/blob/main/LICENSE) |
| **[RTKLIB](https://github.com/tomojitakasu/RTKLIB)**<br>命令行 · 图形界面 | 处理 GNSS 基线和定位结果，核查桥塔长期位移 <br>功能对照 Trimble Business Center |
| **[pyfar](https://github.com/pyfar/pyfar)**<br>Python | 处理声学扫频与脉冲响应，检查传递函数和反射时延，用于台架声振交叉试验 <br>[许可](https://github.com/pyfar/pyfar/blob/main/LICENSE) · [PyPI](https://pypi.org/project/pyfar/) |
| **[OpenModal](https://github.com/openmodal/OpenModal)**<br>Python · 图形界面 | 从几何、量测到振型动画复核实验模态分析流程。作者注明已停止活跃开发，复现旧项目时隔离环境 <br>[许可](https://github.com/openmodal/OpenModal/blob/master/LICENSE) |
| **[CAFDA-SHM](https://github.com/wittenberg/CAFDA-SHM_code)**<br>命令行 | 用 R 与 Quarto 复算 KW51 桥模态频率的协变量调整与函数型数据分析。核对 Mode06 对应关系，保留数据提取脚本、包版本和中间结果 <br>[许可](https://github.com/wittenberg/CAFDA-SHM_code/blob/main/LICENSE) |

<a name="placement"></a>

## 02　布点与同步采集

模态可观测性、稀疏重构、时钟校验、数据回放与格式转换　·　17 项　·　[回目录 ↑](#目录)

| 资源与入口 | 科研用途与核查线索 |
| --- | --- |
| **[PySensors](https://github.com/dynamicslab/pysensors)**<br>Python | 给定通道预算，分别按响应重构和状态分类选点。用未见过的工况比较跨中、支点和算法方案。安装包名为 python-sensors。仅在训练集选点与建基，不要提前使用测试桥数据 <br>[许可](https://github.com/dynamicslab/pysensors/blob/master/LICENSE) · [PyPI](https://pypi.org/project/python-sensors/) |
| **[ETH 模态布点工具](https://github.com/ETH-IBK-SMECH/Optimal-Sensor-Placement)**<br>MATLAB 依赖 | 用同一振型矩阵比较模态动能、有效独立和信息熵方法，检查近邻点扎堆与 MAC。MATLAB 研究代码，先看引用要求并另核再利用许可 <br>条款另核 |
| **[OptiSens](https://github.com/scanteroch/OptiSens)**<br>Python · MATLAB 依赖 | 用导波传播模型优化激励器与传感器位置，比较板件的损伤定位不确定性。适合超声导波研究。换材料、几何和边界后要重新建模 <br>[许可](https://github.com/scanteroch/OptiSens/blob/master/LICENSE) |
| **[PyMeasure](https://github.com/pymeasure/pymeasure)**<br>Python · 图形界面 | 组织台架仪器扫频、负载与重复试验，归档压电输出及仪器量程。核对具体仪器驱动与校准证书 <br>[许可](https://github.com/pymeasure/pymeasure/blob/master/LICENSE.txt) · [PyPI](https://pypi.org/project/pymeasure/) |
| **[liblsl](https://github.com/sccn/liblsl)**<br>开发库 | 为实验室异构采集设备建立带时间戳的数据流，用同一脉冲检查通道间时差。软件时间校正不能证明传感器实际同步精度 <br>[许可](https://github.com/sccn/liblsl/blob/dev/LICENSE) |
| **[pylsl](https://github.com/labstreaminglayer/pylsl)**<br>Python | 用 Python 对齐采样流和加载事件标记，保留源时间与接收时间。部分平台需单独安装 liblsl <br>[许可](https://github.com/labstreaminglayer/pylsl/blob/main/LICENSE) · [PyPI](https://pypi.org/project/pylsl/) |
| **[LabRecorder](https://github.com/labstreaminglayer/App-LabRecorder)**<br>图形界面 | 将多路 LSL 采样流和试验标记写入同一个 XDF 文件，供离线回放 <br>[许可](https://github.com/labstreaminglayer/App-LabRecorder/blob/master/LICENSE) |
| **[pyxdf](https://github.com/xdf-modules/pyxdf)**<br>Python | 读取 XDF 各通道时间戳、测值和元数据，比较校时前后丢帧与漂移 <br>[许可](https://github.com/xdf-modules/pyxdf/blob/main/LICENSE) · [PyPI](https://pypi.org/project/pyxdf/) |
| **[h5py](https://github.com/h5py/h5py)**<br>Python | 逐组查看 Hell Bridge 和 Route 345 的 HDF5 通道、属性及维度，分块读取长记录 <br>[许可](https://github.com/h5py/h5py/blob/master/LICENSE) · [PyPI](https://pypi.org/project/h5py/) |
| **[npTDMS](https://github.com/adamreeve/npTDMS)**<br>Python | 读入 NI 采集的 TDMS 文件，核对量程换算、起始时间、采样间隔与组名 <br>[许可](https://github.com/adamreeve/npTDMS/blob/master/COPYING) · [PyPI](https://pypi.org/project/nptdms/) |
| **[pyuff](https://github.com/ladisk/pyuff)**<br>Python | 用 UFF 交换模态试验数据，往返核对节点编号、自由度和频响函数 <br>[许可](https://github.com/ladisk/pyuff/blob/main/LICENSE) · [PyPI](https://pypi.org/project/pyuff/) |
| **[cantools](https://github.com/cantools/cantools)**<br>Python · 命令行 | 按 DBC 解码授权试验车辆的 CAN 记录，用轴速等通道与桥上响应配对 <br>[许可](https://github.com/cantools/cantools/blob/master/LICENSE) · [PyPI](https://pypi.org/project/cantools/) |
| **[rosbag2](https://github.com/ros2/rosbag2)**<br>命令行 · 开发库 | 记录与回放 ROS 2 巡检机器人相机、惯导和位姿消息，复核丢帧及消息顺序 <br>[许可](https://github.com/ros2/rosbag2/blob/rolling/LICENSE) |
| **[MCAP](https://github.com/foxglove/mcap)**<br>Python · 开发库 | 按时间与主题截取桥检机器人记录，把关键帧和惯导数据定位到同一事件窗口 <br>[许可](https://github.com/foxglove/mcap/blob/main/LICENSE) · [PyPI](https://pypi.org/project/mcap/) |
| **[LTBP 现场研究规程](https://rosap.ntl.bts.gov/view/dot/35722)**<br>网页资料 | 查构件编号、测量局部原点、冲击回波方法。专题附三个章节的 PDF 页码直达链接。FHWA-HRT-16-007，2016 年第 1 版。用于研究设计，实际项目另核适用规范 <br>[构件编号 P141](https://rosap.ntl.bts.gov/view/dot/35722/dot_35722_DS1.pdf#page=141) · [局部坐标 P147](https://rosap.ntl.bts.gov/view/dot/35722/dot_35722_DS1.pdf#page=147) · [冲击回波 P211](https://rosap.ntl.bts.gov/view/dot/35722/dot_35722_DS1.pdf#page=211) |
| **[康涅狄格州桥梁长期监测](https://rosap.ntl.bts.gov/view/dot/28410)**<br>网页资料 | 参照监测网络的长期运行经验，编写传感器数据格式、噪声与校验要求。第 7 卷为系统设计与数据规格研究报告 |
| **[Galena Creek 监测系统](https://rosap.ntl.bts.gov/view/dot/64360)**<br>网页资料 | 查阅在役桥梁地震监测、辅助传感与事件报告的实桥布设案例。报告含传感器布置与安装说明，未将其视为可下载的地震实测波形集 <br>[研究档案](BRIDGES.md#galena) |

<a name="quality"></a>

## 03　传感器质量与异常

断点、跳变、漂移、环境扰动与剩余寿命　·　16 项　·　[回目录 ↑](#目录)

| 资源与入口 | 科研用途与核查线索 |
| --- | --- |
| **[ruptures](https://github.com/deepcharles/ruptures)**<br>Python | 在历史序列中定位均值、方差或趋势变化，回查设备更换记录 <br>[许可](https://github.com/deepcharles/ruptures/blob/master/LICENSE) · [PyPI](https://pypi.org/project/ruptures/) |
| **[River](https://github.com/online-ml/river)**<br>Python | 在线跟踪数据分布漂移，比较季节变化与异常偏移 <br>[许可](https://github.com/online-ml/river/blob/main/LICENSE) · [PyPI](https://pypi.org/project/river/) |
| **[PyOD](https://github.com/yzhao062/pyod)**<br>Python | 对跨传感器特征做离群检测，分工况检查误报率 <br>[许可](https://github.com/yzhao062/pyod/blob/master/LICENSE) · [PyPI](https://pypi.org/project/pyod/) |
| **[tsfresh](https://github.com/blue-yonder/tsfresh)**<br>Python | 按传感器和时间窗提取振动统计量，筛选前隔离测试桥 <br>[许可](https://github.com/blue-yonder/tsfresh/blob/main/LICENSE.txt) · [PyPI](https://pypi.org/project/tsfresh/) |
| **[sktime](https://github.com/sktime/sktime)**<br>Python | 统一时序分类、预测和滚动验证，避免训练集泄漏 <br>[许可](https://github.com/sktime/sktime/blob/main/LICENSE) · [PyPI](https://pypi.org/project/sktime/) |
| **[Darts](https://github.com/unit8co/darts)**<br>Python | 比较多变量预测基线，建立温度与挠度的条件预测区间 <br>[许可](https://github.com/unit8co/darts/blob/master/LICENSE) · [PyPI](https://pypi.org/project/darts/) |
| **[STUMPY](https://github.com/stumpy-dev/stumpy)**<br>Python | 用矩阵剖面查找重复车致波形和异常片段 <br>[许可](https://github.com/stumpy-dev/stumpy/blob/main/LICENSE.txt) |
| **[aeon](https://github.com/aeon-toolkit/aeon)**<br>Python | 比较振动序列分类器，按桥梁和监测时段分组验证 <br>[许可](https://github.com/aeon-toolkit/aeon/blob/main/LICENSE) |
| **[tslearn](https://github.com/tslearn-team/tslearn)**<br>Python | 用动态时间规整对齐车致响应，核查是否扭曲真实时差 <br>[许可](https://github.com/tslearn-team/tslearn/blob/main/LICENSE) |
| **[PyPOTS](https://github.com/WenjieDu/PyPOTS)**<br>Python | 比较多变量缺失值插补，保留原始掩码和人工遮挡测试 <br>[许可](https://github.com/WenjieDu/PyPOTS/blob/main/LICENSE) |
| **[Merlion](https://github.com/salesforce/Merlion)**<br>Python | 统一比较预测与异常检测器，关注事件级误报和检测时延。已归档，适合复现实验。 <br>**已归档** · [许可](https://github.com/salesforce/Merlion/blob/main/LICENSE) |
| **[Pandera](https://github.com/unionai-oss/pandera)**<br>Python | 验收点位编号、时间戳、量纲与取值范围，隔离异常批次 <br>[许可](https://github.com/unionai-oss/pandera/blob/main/LICENSE.txt) |
| **[Great Expectations](https://github.com/fivetran/great_expectations)**<br>Python | 将采集完整率、重复记录等规则写成可复核的数据检查 <br>[许可](https://github.com/fivetran/great_expectations/blob/develop/LICENSE) |
| **[lifelines](https://github.com/CamDavidsonPilon/lifelines)**<br>Python | 对未失效设备保留删失标志，估计传感器服役寿命 <br>[许可](https://github.com/CamDavidsonPilon/lifelines/blob/master/LICENSE) |
| **[scikit-survival](https://github.com/sebp/scikit-survival)**<br>Python | 把设备批次、环境和维修特征纳入生存模型 <br>[许可](https://github.com/sebp/scikit-survival/blob/main/COPYING) · [PyPI](https://pypi.org/project/scikit-survival/) |
| **[resampy](https://github.com/bmcfee/resampy)**<br>Python | 将多采样率信号重采样至统一网格，用已知波形复核滤波衰减与边界误差。先检查原始时标和缺口。重采样无法还原缺失的高频成分 <br>[许可](https://github.com/bmcfee/resampy/blob/main/LICENSE.md) · [PyPI](https://pypi.org/project/resampy/) |

<a name="fatigue"></a>

## 04　疲劳与结构耐久

从应力时程到循环谱、损伤与可靠度　·　9 项　·　[回目录 ↑](#目录)

| 资源与入口 | 科研用途与核查线索 |
| --- | --- |
| **[rainflow](https://github.com/iamlikeme/rainflow)**<br>Python | 将应力或应变历程转成雨流循环，保留幅值与均值 <br>[许可](https://github.com/iamlikeme/rainflow/blob/main/LICENSE.txt) · [PyPI](https://pypi.org/project/rainflow/) |
| **[fatpack](https://github.com/Gunnstein/fatpack)**<br>Python | 分级应力循环并结合选定的 S–N 曲线估计疲劳损伤 <br>[许可](https://github.com/Gunnstein/fatpack/blob/master/LICENSE) · [PyPI](https://pypi.org/project/fatpack/) |
| **[pyLife](https://github.com/boschresearch/pylife)**<br>Python | 复核载荷谱、材料与寿命估算，记录曲线适用范围 <br>[许可](https://github.com/boschresearch/pylife/blob/develop/LICENSE) · [PyPI](https://pypi.org/project/pylife/) · 功能对照 nCode |
| **[py-fatigue](https://github.com/OWI-Lab/py_fatigue)**<br>Python | 对比疲劳循环计数与裂纹扩展模型，显式标出材料参数 <br>[许可](https://github.com/OWI-Lab/py_fatigue/blob/develop/LICENSE) |
| **[reliability](https://github.com/MatthewReid854/reliability)**<br>Python | 拟合失效时间分布，比较检修数据的删失处理 <br>[许可](https://github.com/MatthewReid854/reliability/blob/master/LICENSE) |
| **[OpenTURNS](https://github.com/openturns/openturns)**<br>Python | 计算小失效概率与可靠指标，做输入相关性敏感性分析 <br>[许可](https://github.com/openturns/openturns/blob/master/LICENSE) · 功能对照 @RISK |
| **[UQpy](https://github.com/SURGroup/UQpy)**<br>Python | 用抽样和代理模型传播荷载、材料及模型不确定性 <br>[许可](https://github.com/SURGroup/UQpy/blob/main/LICENSE) |
| **[Chaospy](https://github.com/jonathf/chaospy)**<br>Python | 用多项式混沌和数值积分估计响应分布 <br>[许可](https://github.com/jonathf/chaospy/blob/master/LICENSE.txt) |
| **[SALib](https://github.com/SALib/SALib)**<br>Python | 对索力、刚度、阻尼等参数做 Morris 筛选和 Sobol 分解 <br>[许可](https://github.com/SALib/SALib/blob/main/LICENSE.md) · [PyPI](https://pypi.org/project/SALib/) |

<a name="bridge"></a>

## 05　桥梁结构与车桥耦合

截面、桥面梁格、移动荷载与动力响应　·　17 项　·　[回目录 ↑](#目录)

| 资源与入口 | 科研用途与核查线索 |
| --- | --- |
| **[OpenSees](https://github.com/OpenSees/OpenSees)**<br>命令行 | 用 Tcl 建立纤维截面、支座及桩土非线性模型做时程分析。商用再分发和云端集成请先阅读 UC 条款。 <br>条款另核 · [许可](https://github.com/OpenSees/OpenSees/blob/master/COPYRIGHT) · [指南](https://opensees.github.io/OpenSeesDocumentation/developer/license.html) · 功能对照 MIDAS Civil / SAP2000 |
| **[OpenSeesPy](https://github.com/zhuminjie/OpenSeesPy)**<br>Python | 批量改变桥墩、拉索和支座参数，输出地震响应与包络。商用再分发和云端集成请先阅读 UC 条款。 <br>条款另核 · [许可](https://github.com/zhuminjie/OpenSeesPy/blob/openseespy/COPYRIGHT) · [PyPI](https://pypi.org/project/openseespy/) · [指南](https://openseespydoc.readthedocs.io/en/latest/) · 功能对照 MIDAS Civil / SAP2000 |
| **[opstool](https://github.com/yexiang92/opstool)**<br>Python | 组织 OpenSeesPy 模型、结果存储和响应动画 <br>[PyPI](https://pypi.org/project/opstool/) |
| **[opsvis](https://github.com/sewkokot/opsvis)**<br>Python | 快速检查 OpenSeesPy 构件局部轴、变形和内力图 <br>[许可](https://github.com/sewkokot/opsvis/blob/master/LICENSE) · [PyPI](https://pypi.org/project/opsvis/) |
| **[ospgrillage](https://github.com/ssp-research/ospgrillage)**<br>Python | 建立桥面梁格并布置移动车辆，提取横向分布和包络 <br>[许可](https://github.com/ssp-research/ospgrillage/blob/main/LICENSE.md) · [PyPI](https://pypi.org/project/ospgrillage/) · 功能对照 MIDAS Civil |
| **[PyCBA](https://github.com/ccaprani/pycba)**<br>Python | 用连续梁影响线筛选最不利车列位置，复核支反力 <br>[许可](https://github.com/ccaprani/pycba/blob/main/LICENSE) · [PyPI](https://pypi.org/project/pycba/) |
| **[PyNite](https://github.com/JWock82/Pynite)**<br>Python | 用三维杆系或板单元复核简化桥架和支架的静力响应 <br>[许可](https://github.com/JWock82/Pynite/blob/main/LICENSE) · [PyPI](https://pypi.org/project/pynitefea/) · 功能对照 SAP2000 |
| **[anaStruct](https://github.com/anastruct/anaStruct)**<br>Python | 快速建立平面框架，手算核对支座反力与弯矩 <br>[许可](https://github.com/anastruct/anaStruct/blob/master/LICENSE.txt) · [PyPI](https://pypi.org/project/anastruct/) |
| **[pyFrame3DD](https://github.com/NLRWindSystems/pyFrame3DD)**<br>Python | 分析空间梁系的静力和模态结果，检查节点、质量和局部轴 <br>[许可](https://github.com/NLRWindSystems/pyFrame3DD/blob/master/LICENSE.txt) |
| **[XC](https://github.com/xcfem/xc)**<br>Python | 参数化建立土木结构模型并组织构件验算 |
| **[sectionproperties](https://github.com/robbievanleeuwen/section-properties)**<br>Python | 计算异形桥梁截面的面积、惯性矩、扭转常数与应力 <br>[许可](https://github.com/robbievanleeuwen/section-properties/blob/master/LICENSE) · [PyPI](https://pypi.org/project/sectionproperties/) |
| **[concreteproperties](https://github.com/robbievanleeuwen/concrete-properties)**<br>Python | 分析钢筋混凝土截面的开裂、弯矩曲率和承载力 <br>[许可](https://github.com/robbievanleeuwen/concrete-properties/blob/master/LICENSE) · [PyPI](https://pypi.org/project/concreteproperties/) |
| **[structuralcodes](https://github.com/fib-international/structuralcodes)**<br>Python | 按实现的设计规范复算混凝土材料与截面响应，核对规范版本 <br>[许可](https://github.com/fib-international/structuralcodes/blob/main/LICENSE) |
| **[Project Chrono](https://github.com/projectchrono/chrono)**<br>命令行 · Python | 模拟车辆悬架与轮地接触，向桥面模型传递轮载 <br>[许可](https://github.com/projectchrono/chrono/blob/main/LICENSE) · 功能对照 ADAMS |
| **[MBDyn](https://www.mbdyn.org/)**<br>命令行 | 构建柔性多体动力系统，比较轮轴和悬架的动态传力 <br>功能对照 ADAMS |
| **[OpenSees VBI](https://github.com/MTalebi/OpenSees-VBI-Simulation)**<br>Python | 对照车桥相互作用的 Python 示例，复查车辆、桥梁和接触自由度 <br>[许可](https://github.com/MTalebi/OpenSees-VBI-Simulation/blob/main/LICENSE) |
| **[TTB-2D](https://github.com/DanielCanteroNTNU/TTB-2D)**<br>MATLAB 依赖 | 研究二维列车、轨道与桥梁耦合示例，运行前核对 MATLAB 依赖 <br>[许可](https://github.com/DanielCanteroNTNU/TTB-2D/blob/main/LICENSE) |

<a name="fem"></a>

## 06　有限元与多物理场

局部细节、接触、断裂与自定义偏微分方程　·　15 项　·　[回目录 ↑](#目录)

| 资源与入口 | 科研用途与核查线索 |
| --- | --- |
| **[CalculiX](https://www.calculix.de/)**<br>命令行 | 用实体单元检查支座接触、加劲肋和连接局部应力 <br>功能对照 Abaqus |
| **[Code_Aster](https://code-aster.org/)**<br>命令行 | 组织材料非线性、接触和热力耦合算例，对照试验边界 <br>功能对照 ANSYS / Abaqus |
| **[Elmer FEM](https://github.com/ElmerCSC/elmerfem)**<br>命令行 · 图形界面 | 用耦合场求解器分析热、弹性与电场响应 <br>[许可](https://github.com/ElmerCSC/elmerfem/blob/devel/LICENSE.md) · 功能对照 COMSOL |
| **[Kratos Multiphysics](https://github.com/KratosMultiphysics/Kratos)**<br>Python | 组合结构、接触和流体求解模块，构造自定义多物理问题 <br>功能对照 ANSYS |
| **[NGSolve](https://github.com/NGSolve/ngsolve)**<br>Python | 用弱式表达自定义结构和波动方程 <br>[许可](https://github.com/NGSolve/ngsolve/blob/master/LICENSE) · 功能对照 COMSOL |
| **[FEniCSx](https://github.com/FEniCS/dolfinx)**<br>Python | 用 DOLFINx 开发弱式求解器和损伤反演原型 <br>[许可](https://github.com/FEniCS/dolfinx/blob/main/COPYING) · 功能对照 COMSOL |
| **[MOOSE](https://github.com/idaholab/moose)**<br>命令行 | 用输入文件组合相场、热传导与固体力学模块 <br>[许可](https://github.com/idaholab/moose/blob/next/LICENSE) |
| **[MFEM](https://github.com/mfem/mfem)**<br>开发库 | 搭建高阶和并行有限元试验，比较网格与阶次误差 <br>[许可](https://github.com/mfem/mfem/blob/master/LICENSE) |
| **[PyMFEM](https://github.com/mfem/PyMFEM)**<br>Python | 在 Python 中调用 MFEM 的网格和有限元空间 <br>[许可](https://github.com/mfem/PyMFEM/blob/main/LICENSE) |
| **[FreeFEM](https://github.com/FreeFem/FreeFem-sources)**<br>命令行 | 用脚本快速验证弱式边界与多场耦合算例 <br>[许可](https://github.com/FreeFem/FreeFem-sources/blob/master/LICENSE.md) · 功能对照 COMSOL |
| **[SfePy](https://github.com/sfepy/sfepy)**<br>Python | 以压电弹性示例为起点核对材料矩阵、极化方向与电极边界 <br>[许可](https://github.com/sfepy/sfepy/blob/master/LICENSE) · 功能对照 COMSOL |
| **[GetFEM](https://github.com/getfem/getfem)**<br>Python | 组织多材料接触、摩擦约束和非线性方程组 <br>[许可](https://github.com/getfem/getfem/blob/master/COPYING) |
| **[Akantu](https://akantu.ch/)**<br>Python · 开发库 | 研究界面破坏、黏聚单元与裂纹扩展 |
| **[deal.II](https://github.com/dealii/dealii)**<br>开发库 | 开发自适应网格和分布式有限元研究程序 <br>[许可](https://github.com/dealii/dealii/blob/master/LICENSE.md) |
| **[JAX-FEM](https://github.com/deepmodeling/jax-fem)**<br>Python | 用自动微分求材料或刚度参数的灵敏度，先核对有限差分 <br>[许可](https://github.com/deepmodeling/jax-fem/blob/main/LICENSE) |

<a name="mesh"></a>

## 07　网格与仿真后处理

几何离散、单元组与结果场交换　·　9 项　·　[回目录 ↑](#目录)

| 资源与入口 | 科研用途与核查线索 |
| --- | --- |
| **[Gmsh](https://gmsh.info/)**<br>Python · 命令行 · 图形界面 | 网格剖分并标记支座、荷载面和材料分组 <br>[PyPI](https://pypi.org/project/gmsh/) · 功能对照 HyperMesh |
| **[pygmsh](https://github.com/nschloe/pygmsh)**<br>Python | 按桥梁几何参数批量生成 Gmsh 几何与网格 <br>[许可](https://github.com/nschloe/pygmsh/blob/main/LICENSE.txt) |
| **[meshio](https://github.com/nschloe/meshio)**<br>Python · 命令行 | 转换网格格式，在往返测试中检查物理组、单元序与单位 <br>[许可](https://github.com/nschloe/meshio/blob/main/LICENSE.txt) · [PyPI](https://pypi.org/project/meshio/) |
| **[Netgen](https://github.com/NGSolve/netgen)**<br>Python · 图形界面 | 从实体几何生成四面体网格，向 NGSolve 传递区域边界 <br>[许可](https://github.com/NGSolve/netgen/blob/master/LICENSE) |
| **[TetGen](https://wias-berlin.de/software/tetgen/)**<br>命令行 | 从闭合表面生成四面体，核查标记与狭缝质量 <br>条款另核 |
| **[PyVista](https://github.com/pyvista/pyvista)**<br>Python | 绘制应力云图、切片与变形动画，标明放大倍数 <br>[许可](https://github.com/pyvista/pyvista/blob/main/LICENSE) · [PyPI](https://pypi.org/project/pyvista/) · 功能对照 Tecplot |
| **[ParaView](https://www.paraview.org/)**<br>Python · 图形界面 · 命令行 | 用 pvpython 批量导出大规模流场、温度和位移图 <br>功能对照 Tecplot / EnSight |
| **[VTK](https://vtk.org/)**<br>Python · 开发库 | 构建等值面、流线和三维剖切处理管线 |
| **[PyMeshLab](https://github.com/cnr-isti-vclab/PyMeshLab)**<br>Python | 批量清洗扫描表面网格，记录简化对裂纹细节的损失 <br>[许可](https://github.com/cnr-isti-vclab/PyMeshLab/blob/main/LICENSE) |

<a name="wind"></a>

## 08　风工程与流固耦合

绕流、涡激响应、气动力与耦合迭代　·　9 项　·　[回目录 ↑](#目录)

| 资源与入口 | 科研用途与核查线索 |
| --- | --- |
| **[OpenFOAM](https://openfoam.org/)**<br>命令行 | 计算桥梁断面绕流和风压，做域尺寸与时间步检查 <br>功能对照 Fluent / STAR-CCM+ |
| **[SU2](https://github.com/su2code/SU2)**<br>命令行 | 计算外流场与气动形状灵敏度，复核阻力与升力系数 <br>[许可](https://github.com/su2code/SU2/blob/master/LICENSE.md) · 功能对照 Fluent |
| **[code_saturne](https://github.com/code-saturne/code_saturne)**<br>命令行 | 模拟复杂几何的湍流与热传递，对比局部通风方案 <br>[许可](https://github.com/code-saturne/code_saturne/blob/master/COPYING) · 功能对照 CFX |
| **[PyFR](https://github.com/PyFR/PyFR)**<br>命令行 | 用高阶离散研究非定常流动和旋涡结构 <br>[许可](https://github.com/PyFR/PyFR/blob/develop/LICENSE) |
| **[Nektar++](https://www.nektar.info/)**<br>命令行 | 以谱元法研究绕流稳定性和流动转捩 |
| **[Basilisk](https://basilisk.fr/)**<br>开发库 | 用自适应网格研究自由液面及波浪作用 |
| **[preCICE](https://github.com/precice/precice)**<br>Python · 开发库 | 在流体和结构网格间传递力与位移，检查界面守恒 <br>[许可](https://github.com/precice/precice/blob/develop/LICENSE) |
| **[OpenMDAO](https://github.com/OpenMDAO/OpenMDAO)**<br>Python | 联合调度气动、结构和成本子模型，做多学科优化 <br>[许可](https://github.com/OpenMDAO/OpenMDAO/blob/master/LICENSE.txt) |
| **[fluidfoam](https://github.com/fluiddyn/fluidfoam)**<br>Python | 读取 OpenFOAM 结果，提取测线和断面时程 <br>[许可](https://github.com/fluiddyn/fluidfoam/blob/master/LICENSE) |

<a name="vision"></a>

## 09　双目视觉与位移测量

桥面挠度、索振、尺度标定与运动分离　·　13 项　·　[回目录 ↑](#目录)

| 资源与入口 | 科研用途与核查线索 |
| --- | --- |
| **[OpenCV](https://github.com/opencv/opencv)**<br>Python · 开发库 | 双目标定、立体校正与光流追踪，用固定点核查相机漂移 <br>[许可](https://github.com/opencv/opencv/blob/5.x/LICENSE) · [PyPI](https://pypi.org/project/opencv-python/) · 功能对照 MATLAB Computer Vision |
| **[OpenCorr](https://github.com/vincentjzy/OpenCorr)**<br>开发库 | 用二维或立体数字图像相关追踪散斑与全场位移 <br>[许可](https://github.com/vincentjzy/OpenCorr/blob/main/LICENSE) · 功能对照 VIC-3D |
| **[DICe](https://github.com/dicengine/dice)**<br>命令行 · 图形界面 | 从图像序列估计全场位移与应变，检查子区大小与刚体误差 <br>[许可](https://github.com/dicengine/dice/blob/master/LICENSE) · 功能对照 VIC-2D |
| **[muDIC](https://github.com/PolymerGuy/muDIC)**<br>Python | 用可控变形图像验证 DIC 位移误差和空间分辨率 <br>[许可](https://github.com/PolymerGuy/muDIC/blob/master/LICENSE) |
| **[py2DIC](https://github.com/Geod-Geom/py2DIC)**<br>Python · 图形界面 | 评估二维相关窗口与位移场，核对离面运动的影响 |
| **[pyIDI](https://github.com/ladisk/pyidi)**<br>Python | 从高速摄影测量亚像素振动，和同步加速度谱比较 <br>[许可](https://github.com/ladisk/pyidi/blob/master/LICENSE) |
| **[Kalibr](https://github.com/ethz-asl/kalibr)**<br>命令行 | 估计多相机与惯性单元的空间和时间标定参数 <br>[许可](https://github.com/ethz-asl/kalibr/blob/master/LICENSE) |
| **[AprilTag](https://github.com/AprilRobotics/apriltag)**<br>开发库 | 以人工标靶追踪参考点姿态，布设前评估远距可见性 <br>[许可](https://github.com/AprilRobotics/apriltag/blob/master/LICENSE.md) |
| **[ArUco 标记教程](https://docs.opencv.org/4.x/d5/dae/tutorial_aruco_detection.html)**<br>Python | 用 OpenCV 方形标记辅助定位和位姿核查 |
| **[RAFT](https://github.com/princeton-vl/RAFT)**<br>Python | 比较稠密光流与传统特征跟踪，像素运动须标定后转位移 <br>[许可](https://github.com/princeton-vl/RAFT/blob/master/LICENSE) |
| **[FFmpeg](https://ffmpeg.org/)**<br>命令行 | 保留视频时间戳和原始帧序，制作事故调查逐帧副本 <br>功能对照 Premiere 批处理 |
| **[PyAV](https://github.com/PyAV-Org/PyAV)**<br>Python | 按显示时间戳解码变帧率视频，建立多机位事件时间轴 <br>[许可](https://github.com/PyAV-Org/PyAV/blob/master/LICENSE.txt) |
| **[PySceneDetect](https://github.com/Breakthrough/PySceneDetect)**<br>Python · 命令行 | 定位剪辑切换点，避免把切镜误作结构突变 <br>[许可](https://github.com/Breakthrough/PySceneDetect/blob/main/LICENSE) |

<a name="inspect"></a>

## 10　无人机巡检与无损检测

裂缝、剥落、热像和地下探测　·　20 项　·　[回目录 ↑](#目录)

| 资源与入口 | 科研用途与核查线索 |
| --- | --- |
| **[scikit-image](https://github.com/scikit-image/scikit-image)**<br>Python | 对裂缝掩膜做骨架化和连通域分析，标定后估计宽度 <br>[许可](https://github.com/scikit-image/scikit-image/blob/main/LICENSE.txt) · [PyPI](https://pypi.org/project/scikit-image/) |
| **[Ultralytics YOLO](https://github.com/ultralytics/ultralytics)**<br>Python · 命令行 | 训练病害检测和分割基线，按桥和巡检批次拆分数据。部署时分别核查代码与权重。 <br>条款另核 · [许可](https://github.com/ultralytics/ultralytics/blob/main/LICENSE) |
| **[MMSegmentation](https://github.com/open-mmlab/mmsegmentation)**<br>Python | 在统一协议下比较桥面病害语义分割模型 <br>[许可](https://github.com/open-mmlab/mmsegmentation/blob/main/LICENSE) |
| **[segmentation-models-pytorch](https://github.com/qubvel-org/segmentation_models.pytorch)**<br>Python | 用 U-Net 等网络建立小样本裂缝分割对照 <br>[许可](https://github.com/qubvel-org/segmentation_models.pytorch/blob/main/LICENSE) |
| **[Segment Anything](https://github.com/facebookresearch/segment-anything)**<br>Python | 交互生成候选掩膜，保留专家修订记录与误分样本 <br>[许可](https://github.com/facebookresearch/segment-anything/blob/main/LICENSE) |
| **[SAM 2](https://github.com/facebookresearch/sam2)**<br>Python | 在巡检视频中传播提示掩膜，核查遮挡后的目标漂移 <br>[许可](https://github.com/facebookresearch/sam2/blob/main/LICENSE) |
| **[Albumentations](https://github.com/albumentations-team/albumentations)**<br>Python | 同步增强训练图像和标注，避免改变裂缝几何量测尺度。当前链接为归档仓库，升级前另核许可。 <br>**已归档** · [许可](https://github.com/albumentations-team/albumentations/blob/main/LICENSE) |
| **[CVAT](https://github.com/cvat-ai/cvat)**<br>服务 / API · 图形界面 | 管理检测框、分割和视频轨迹标注，组织双人复核 <br>[许可](https://github.com/cvat-ai/cvat/blob/develop/LICENSE) · 功能对照 Labelbox |
| **[Label Studio](https://github.com/HumanSignal/label-studio)**<br>服务 / API · 图形界面 | 统一图像、文本与时序事件标注，沉淀异常原因标签 <br>[许可](https://github.com/HumanSignal/label-studio/blob/develop/LICENSE) |
| **[FiftyOne](https://github.com/voxel51/fiftyone)**<br>Python · 图形界面 | 审查近重复图片、类别缺口和热点误检样本 <br>[许可](https://github.com/voxel51/fiftyone/blob/main/LICENSE) |
| **[Anomalib](https://github.com/open-edge-platform/anomalib)**<br>Python | 用正常外观样本建立异常热图，复核光照和锈迹干扰 <br>[许可](https://github.com/open-edge-platform/anomalib/blob/main/LICENSE) |
| **[FLIR Image Extractor](https://github.com/Nervengift/read_thermal.py)**<br>Python | 提取兼容热像中的辐射信息，核对发射率与反射温度 <br>[许可](https://github.com/Nervengift/read_thermal.py/blob/master/LICENSE) |
| **[gprMax](https://github.com/gprMax/gprMax)**<br>Python · 命令行 | 正演探地雷达回波，对比桥面板脱空、钢筋和介质变化 <br>[许可](https://github.com/gprMax/gprMax/blob/master/LICENSE) · 功能对照 GPR-SLICE 建模 |
| **[pyGIMLi](https://github.com/gimli-org/pyGIMLi)**<br>Python | 联合分析电阻率与地球物理剖面，评估地下空洞解释的非唯一性 <br>[许可](https://github.com/gimli-org/pyGIMLi/blob/main/LICENSE.md) |
| **[加铺层桥面板无损检测](https://rosap.ntl.bts.gov/view/dot/54794)**<br>网页资料 | 比较有加铺层的混凝土桥面板在实验室与现场条件下的检测方法适用性。FHWA-HRT-21-023 |
| **[无损检测与桥面板性能](https://rosap.ntl.bts.gov/view/dot/79833)**<br>网页资料 | 用加速试验中的多期检测结果考察病害指标与桥面板性能变化的对应关系。FHWA-HRT-25-029，试件研究须与实桥验证区分 |
| **[桥面养护与检测方法选择](https://rosap.ntl.bts.gov/view/dot/79051)**<br>网页资料 | 按桥面、铺装和劣化类型选择无损检测技术，梳理检测结果对养护判断的支持程度。FHWA-HRT-25-009 |
| **[SDNET2021](https://commons.und.edu/data/19/)**<br>数据与算例 | 五座在役桥面板的红外、探地雷达与冲击回波标注，用于跨桥脱层识别和多模态对照。保留桥号、空间分区与真值地图，避免同一位置的不同模态落入训练和测试两侧 <br>[研究档案](BRIDGES.md#sdnet) |
| **[CHARISMA](https://github.com/TFHRCFASTNDElab/CHARISMA)**<br>Python | 查找桥面冲击回波、超声等无损检测示例，评估多源传感结果与基础设施模型的关联。各研究子项目的数据、脚本和依赖需分别核对 <br>[许可](https://github.com/TFHRCFASTNDElab/CHARISMA/blob/main/LICENSE) |
| **[冲击回波预处理数据](https://github.com/ehoxha91/impact_echo_datasets)**<br>数据与算例 | 比较 CCNY 未标注信号与 SDNET2021 预处理样本，检查裁剪和上采样对频谱的影响。CCNY 子集不带真值。不要把处理后的 SDNET2021 和原始样本当作独立外部验证集 <br>条款另核 |

<a name="cloud"></a>

## 11　摄影测量与点云

航测、实景重建、扫描配准与构件分割　·　16 项　·　[回目录 ↑](#目录)

| 资源与入口 | 科研用途与核查线索 |
| --- | --- |
| **[COLMAP](https://github.com/colmap/colmap)**<br>命令行 · 图形界面 | 重建多视图相机位姿与稠密点云，留独立控制点验收 <br>[许可](https://github.com/colmap/colmap/blob/main/LICENSE) · 功能对照 Metashape |
| **[PyCOLMAP](https://colmap.github.io/pycolmap/)**<br>Python | 批量读取重建模型并统计重投影残差和观测轨迹 |
| **[GLOMAP](https://github.com/colmap/glomap)**<br>命令行 | 复现全局运动恢复试验，对照 COLMAP 的全局重建流程。独立仓库已归档，现行功能请看 COLMAP。 <br>**已归档** · [许可](https://github.com/colmap/glomap/blob/main/LICENSE) |
| **[AliceVision](https://github.com/alicevision/AliceVision)**<br>命令行 | 调度相机求解、深度图和网格重建各阶段 <br>[许可](https://github.com/alicevision/AliceVision/blob/develop/COPYING.md) |
| **[Meshroom](https://github.com/alicevision/Meshroom)**<br>图形界面 · 命令行 | 图形化组织多视重建管线，固定每个节点的参数 <br>[许可](https://github.com/alicevision/Meshroom/blob/develop/COPYING.md) · 功能对照 Metashape |
| **[OpenMVG](https://github.com/openMVG/openMVG)**<br>命令行 | 实验特征匹配、几何验证和稀疏重建策略 <br>[许可](https://github.com/openMVG/openMVG/blob/develop/LICENSE) |
| **[OpenMVS](https://github.com/cdcseacave/openMVS)**<br>命令行 | 在已知相机位姿上稠密化点云，生成网格和纹理 <br>[许可](https://github.com/cdcseacave/openMVS/blob/develop/LICENSE) |
| **[OpenDroneMap](https://github.com/OpenDroneMap/ODM)**<br>命令行 | 生成航测正射影像、地表模型与点云，检查航线覆盖 <br>[许可](https://github.com/OpenDroneMap/ODM/blob/master/LICENSE) · 功能对照 Pix4D |
| **[WebODM](https://github.com/WebODM/WebODM)**<br>服务 / API · 图形界面 | 用网页管理航测批次、控制点和结果产品 <br>[许可](https://github.com/WebODM/WebODM/blob/master/LICENSE.md) · 功能对照 Pix4D |
| **[MicMac](https://github.com/micmacIGN/micmac)**<br>命令行 | 进行摄影测量空三和稠密匹配，复核像控点与坐标系 <br>[许可](https://github.com/micmacIGN/micmac/blob/master/LICENSE.md) |
| **[Open3D](https://github.com/isl-org/Open3D)**<br>Python | 多期扫描去噪与 ICP 配准，留稳定构件量化对齐误差 <br>[许可](https://github.com/isl-org/Open3D/blob/main/LICENSE) · [PyPI](https://pypi.org/project/open3d/) · 功能对照 Geomagic |
| **[PDAL](https://github.com/PDAL/PDAL)**<br>命令行 | 按区域裁切、筛选和转换大规模 LAS 或 LAZ 点云 <br>[许可](https://github.com/PDAL/PDAL/blob/master/LICENSE.txt) |
| **[laspy](https://github.com/laspy/laspy)**<br>Python | 按块读取激光点属性与坐标尺度，保留点分类码 <br>[许可](https://github.com/laspy/laspy/blob/master/LICENSE.txt) |
| **[PCL](https://github.com/PointCloudLibrary/pcl)**<br>开发库 | 开发实时点云滤波、几何分割与特征匹配 <br>[许可](https://github.com/PointCloudLibrary/pcl/blob/master/LICENSE.txt) |
| **[CloudCompare](https://github.com/CloudCompare/CloudCompare)**<br>图形界面 · 命令行 | 开展断面提取与多期点云距离对比，报告配准不确定性 <br>功能对照 Geomagic |
| **[PyntCloud](https://github.com/daavoo/pyntcloud)**<br>Python | 将小型点云按属性表分组，计算邻域与体素特征 <br>[许可](https://github.com/daavoo/pyntcloud/blob/main/LICENSE.md) |

<a name="cad"></a>

## 12　参数化 CAD 与工程制图

支座、俘能装置、专利结构及装配　·　13 项　·　[回目录 ↑](#目录)

| 资源与入口 | 科研用途与核查线索 |
| --- | --- |
| **[build123d](https://github.com/build123d/build123d)**<br>Python | 用 Python 生成支座和压电梁参数族，批量导出 STEP <br>[许可](https://github.com/build123d/build123d/blob/main/LICENSE) · [PyPI](https://pypi.org/project/build123d/) · 功能对照 SolidWorks |
| **[CadQuery](https://github.com/CadQuery/cadquery)**<br>Python | 参数化设计支架、螺孔和装配体，检查尺寸约束 <br>[许可](https://github.com/CadQuery/cadquery/blob/master/LICENSE) · [PyPI](https://pypi.org/project/cadquery/) · 功能对照 SolidWorks |
| **[FreeCAD](https://github.com/FreeCAD/FreeCAD)**<br>Python · 图形界面 | 组织装配、工程图和 BIM 构件，以宏复用建模步骤 <br>[许可](https://github.com/FreeCAD/FreeCAD/blob/main/LICENSE) · 功能对照 Inventor / SolidWorks / Revit |
| **[pythonOCC](https://github.com/tpaviot/pythonocc-core)**<br>Python | 直接访问 Open CASCADE 实体拓扑，检查曲面和边界 <br>[许可](https://github.com/tpaviot/pythonocc-core/blob/master/LICENSE) |
| **[OpenSCAD](https://github.com/openscad/openscad)**<br>命令行 · 图形界面 | 用可版本管理的脚本生成传感器外壳和安装夹具 <br>[许可](https://github.com/openscad/openscad/blob/master/COPYING) |
| **[SALOME GEOM](https://github.com/SalomePlatform/geom)**<br>Python · 图形界面 | 在 SALOME 平台为实体分区、创建边界组并衔接有限元前处理 <br>[许可](https://github.com/SalomePlatform/geom/blob/master/COPYING) · 功能对照 SpaceClaim |
| **[COMPAS](https://github.com/compas-dev/compas)**<br>Python | 以网络和网格组织参数化桥梁几何与结构数据 <br>[许可](https://github.com/compas-dev/compas/blob/main/LICENSE) |
| **[compas_fea](https://github.com/compas-dev/compas_fea)**<br>Python | 在 COMPAS 模型与多种求解器之间映射结构对象。已归档，锁定依赖后复现。 <br>**已归档** · [许可](https://github.com/compas-dev/compas_fea/blob/main/LICENSE) |
| **[ezdxf](https://github.com/mozman/ezdxf)**<br>Python | 从 DXF 图层读取轴线、编号与尺寸，校对竣工图信息 <br>[许可](https://github.com/mozman/ezdxf/blob/master/LICENSE) · [PyPI](https://pypi.org/project/ezdxf/) · 功能对照 AutoCAD 批处理 |
| **[LibreCAD](https://github.com/LibreCAD/LibreCAD)**<br>图形界面 | 编辑二维构造图和专利附图，逐层检查线型与比例 <br>[许可](https://github.com/LibreCAD/LibreCAD/blob/master/LICENSE) · 功能对照 AutoCAD 二维 |
| **[Blender](https://github.com/blender/blender)**<br>Python · 图形界面 · 命令行 | 用 bpy 生成桥梁构件分解图和工况动画，标明模拟结果 <br>[许可](https://github.com/blender/blender/blob/main/COPYING) · 功能对照 3ds Max |
| **[build123d-mcp](https://github.com/pzfreo/build123d-mcp)**<br>Skills / MCP | 让编程助手调用参数化建模工具，先核对导出路径与几何尺寸 <br>[许可](https://github.com/pzfreo/build123d-mcp/blob/main/LICENSE) |
| **[FreeCAD MCP](https://github.com/neka-nat/freecad-mcp)**<br>Skills / MCP | 在隔离副本上试用对话式建模，限制脚本执行权限 <br>[许可](https://github.com/neka-nat/freecad-mcp/blob/main/LICENSE) |

<a name="energy"></a>

## 13　压电俘能与低功耗硬件

机电耦合、整流储能、节点耗电与采集　·　12 项　·　[回目录 ↑](#目录)

| 资源与入口 | 科研用途与核查线索 |
| --- | --- |
| **[SfePy 压电示例](https://sfepy.org/doc/examples/multi_physics-piezo_elastodynamic.html)**<br>Python | 从动态机电耦合方程出发，对照短路和开路电极边界 |
| **[KiCad](https://gitlab.com/kicad/code/kicad)**<br>命令行 · 图形界面 | 绘制整流、储能和采集节点 PCB，做电气与布线规则检查 <br>功能对照 Altium Designer |
| **[ngspice](https://ngspice.sourceforge.io/)**<br>命令行 | 模拟压电等效源带整流和储能负载时的瞬态能量收支 <br>功能对照 PSpice |
| **[PySpice](https://github.com/PySpice-org/PySpice)**<br>Python | 批量改变等效电容、负载和激励频率，对比输出功率曲线 <br>[许可](https://github.com/PySpice-org/PySpice/blob/master/LICENSE.txt) · [PyPI](https://pypi.org/project/pyspice/) |
| **[Qucs-S](https://github.com/ra3xdh/qucs_s)**<br>图形界面 | 图形化搭建电路并调用 SPICE 后端，核对启动瞬态 <br>[许可](https://github.com/ra3xdh/qucs_s/blob/current/COPYING) · 功能对照 Multisim |
| **[Xyce](https://github.com/Xyce/Xyce)**<br>命令行 | 并行求解电路参数扫描，比较不同整流拓扑 <br>[许可](https://github.com/Xyce/Xyce/blob/master/COPYING) |
| **[PyBaMM](https://github.com/pybamm-team/PyBaMM)**<br>Python | 用电池模型追踪循环工况下的电压和荷电状态，需实测标定 <br>[许可](https://github.com/pybamm-team/PyBaMM/blob/main/LICENSE.txt) |
| **[Zephyr](https://github.com/zephyrproject-rtos/zephyr)**<br>命令行 | 构建低功耗传感节点固件，明确睡眠与唤醒阶段 <br>[许可](https://github.com/zephyrproject-rtos/zephyr/blob/main/LICENSE) |
| **[PlatformIO Core](https://github.com/platformio/platformio-core)**<br>命令行 | 固定嵌入式编译配置，批量构建不同节点固件 <br>[许可](https://github.com/platformio/platformio-core/blob/develop/LICENSE) |
| **[sigrok](https://sigrok.org/)**<br>命令行 · 图形界面 | 对兼容设备采集数字时序并解码通信协议 |
| **[pySerial](https://github.com/pyserial/pyserial)**<br>Python | 记录串口数据和接收时刻，区分采样时钟与到达时刻 <br>[许可](https://github.com/pyserial/pyserial/blob/master/LICENSE.txt) · [PyPI](https://pypi.org/project/pyserial/) |
| **[PyVISA](https://github.com/pyvisa/pyvisa)**<br>Python | 自动采集示波器与台式仪表读数，核对仪器和后端支持 <br>[许可](https://github.com/pyvisa/pyvisa/blob/main/LICENSE) · [PyPI](https://pypi.org/project/pyvisa/) |

<a name="bim"></a>

## 14　BIM 与数字孪生

构件编码、IFC 质检、状态映射及三维交互　·　19 项　·　[回目录 ↑](#目录)

| 资源与入口 | 科研用途与核查线索 |
| --- | --- |
| **[IfcOpenShell](https://github.com/IfcOpenShell/IfcOpenShell)**<br>Python | 读取桥梁 IFC 构件、几何和属性，建立构件与传感器关联 <br>[许可](https://github.com/IfcOpenShell/IfcOpenShell/blob/v0.9.0/COPYING) · [指南](https://docs.ifcopenshell.org/) |
| **[IfcConvert](https://docs.ifcopenshell.org/ifcconvert.html)**<br>命令行 | 将 IFC 批量转换到轻量几何格式，核对单位和坐标 |
| **[IfcTester](https://docs.ifcopenshell.org/ifctester.html)**<br>Python · 命令行 | 用 IDS 核查构件编码、必填属性和交付要求 |
| **[IfcCSV](https://docs.ifcopenshell.org/ifccsv.html)**<br>Python · 命令行 | 导出 IFC 属性表，在副本上测试批量回填 |
| **[IfcClash](https://docs.ifcopenshell.org/ifcclash.html)**<br>Python · 命令行 | 对指定构件组做碰撞检查，复核容差和净空 |
| **[Bonsai](https://bonsaibim.org/)**<br>图形界面 | 在 Blender 中编辑原生 IFC，检查构件层级与属性 <br>功能对照 Revit |
| **[Speckle](https://github.com/specklesystems/speckle-server)**<br>服务 / API | 组织跨应用模型交换和版本协作，保留对象映射 <br>[许可](https://github.com/specklesystems/speckle-server/blob/main/LICENSE) |
| **[web-ifc](https://github.com/ThatOpen/engine_web-ifc)**<br>开发库 | 在浏览器中读取 IFC 几何与属性 <br>[许可](https://github.com/ThatOpen/engine_web-ifc/blob/main/LICENSE.md) |
| **[That Open Components](https://github.com/ThatOpen/engine_components)**<br>开发库 | 组合构件选择、剖切和属性查询等 BIM 浏览功能 <br>[许可](https://github.com/ThatOpen/engine_components/blob/main/LICENSE.md) |
| **[xeokit SDK](https://github.com/xeokit/xeokit-sdk)**<br>开发库 | 构建网页轻量化 BIM 模型浏览与批注，交付前核对授权 <br>条款另核 · [许可](https://github.com/xeokit/xeokit-sdk/blob/master/LICENSE) |
| **[BIMserver](https://github.com/opensourceBIM/BIMserver)**<br>服务 / API | 管理 IFC 模型版本和服务端查询 <br>[许可](https://github.com/opensourceBIM/BIMserver/blob/master/LICENSE) |
| **[Eclipse Ditto](https://github.com/eclipse-ditto/ditto)**<br>服务 / API | 用数字孪生状态映射设备属性、最新值和控制接口 <br>[许可](https://github.com/eclipse-ditto/ditto/blob/main/LICENSE) · 功能对照 Azure Digital Twins |
| **[Eclipse Hono](https://github.com/eclipse-hono/hono)**<br>服务 / API | 通过协议适配接入设备并向后端传递遥测 <br>[许可](https://github.com/eclipse-hono/hono/blob/master/LICENSE) |
| **[OpenTwins](https://github.com/ertis-research/opentwins)**<br>服务 / API | 参考设备孪生与仿真服务的集成结构，核对所依赖组件版本 <br>[许可](https://github.com/ertis-research/opentwins/blob/main/LICENSE) |
| **[iTwin.js](https://github.com/iTwin/itwinjs-core)**<br>开发库 | 开发工程模型查看与交互，区分 SDK 代码和云服务条款 <br>条款另核 · [许可](https://github.com/iTwin/itwinjs-core/blob/master/LICENSE.md) |
| **[Orion-LD](https://github.com/FIWARE/context.Orion-LD)**<br>服务 / API | 用 NGSI-LD 管理桥梁、道路、传感器和事件的上下文关系 <br>[许可](https://github.com/FIWARE/context.Orion-LD/blob/develop/LICENSE) |
| **[Three.js](https://github.com/mrdoob/three.js)**<br>开发库 | 开发浏览器三维构件交互与传感器状态叠加 <br>[许可](https://github.com/mrdoob/three.js/blob/dev/LICENSE) |
| **[Potree](https://github.com/potree/potree)**<br>开发库 | 分层加载大规模实景点云，支持现场断面与距离查看 <br>[许可](https://github.com/potree/potree/blob/develop/LICENSE) |
| **[OpenUSD](https://github.com/PixarAnimationStudios/OpenUSD)**<br>Python · 开发库 | 以分层场景组合桥体、设备和事件动画，保留坐标变换 <br>[许可](https://github.com/PixarAnimationStudios/OpenUSD/blob/dev/LICENSE.txt) |

<a name="quake"></a>

## 15　地震、岩土与区域韧性

地震动、场地反应、构件易损性与功能恢复　·　15 项　·　[回目录 ↑](#目录)

| 资源与入口 | 科研用途与核查线索 |
| --- | --- |
| **[OpenQuake](https://github.com/gem/oq-engine)**<br>Python · 命令行 | 构造区域地震危险性与风险分析，明确暴露和易损性模型 <br>[许可](https://github.com/gem/oq-engine/blob/master/LICENSE) |
| **[eqsig](https://github.com/eng-tools/eqsig)**<br>Python | 从强震动记录计算反应谱、强度指标与持续时间 <br>[许可](https://github.com/eng-tools/eqsig/blob/master/LICENSE) |
| **[gmprocess](https://pypi.org/project/gmprocess/)**<br>Python · 命令行 | 整理强震记录并跟踪处理步骤，旧 GitHub 仓库已转移，现指向发行包 <br>[PyPI](https://pypi.org/project/gmprocess/) |
| **[Pyrocko](https://github.com/pyrocko/pyrocko)**<br>Python | 浏览和处理地震波形，关联台站、事件与时间窗 <br>[许可](https://github.com/pyrocko/pyrocko/blob/master/LICENSE.md) |
| **[SeisBench](https://github.com/seisbench/seisbench)**<br>Python | 比较地震波到时拾取模型，复核台站和噪声域差异 <br>[许可](https://github.com/seisbench/seisbench/blob/main/LICENSE) |
| **[PySeismoSoil](https://github.com/Caltech-geoquake/PySeismoSoil)**<br>Python | 模拟一维场地反应，比较基岩输入与地表响应 <br>[许可](https://github.com/Caltech-geoquake/PySeismoSoil/blob/main/LICENSE) |
| **[liquepy](https://github.com/eng-tools/liquepy)**<br>Python | 整理 CPT 和地震动信息，研究液化评价参数的敏感性 <br>[许可](https://github.com/eng-tools/liquepy/blob/master/LICENSE) |
| **[geotecha](https://github.com/rtrwalker/geotecha)**<br>Python | 复核土层固结及排水边界，评估沉降时程 <br>[许可](https://github.com/rtrwalker/geotecha/blob/master/LICENSE.txt) |
| **[Pelicun](https://github.com/NHERI-SimCenter/pelicun)**<br>Python | 把工程需求参数映射到损伤与后果，分开记录自定义桥梁易损性 <br>[许可](https://github.com/NHERI-SimCenter/pelicun/blob/master/LICENSE) |
| **[BRAILS](https://github.com/NHERI-SimCenter/BRAILS)**<br>Python | 从公开数据组织区域资产清单，核查建筑模型与桥梁的差异 <br>[许可](https://github.com/NHERI-SimCenter/BRAILS/blob/master/LICENSE) |
| **[EE-UQ](https://github.com/NHERI-SimCenter/EE-UQ)**<br>图形界面 | 试验地震输入和结构参数不确定性，组织批次响应 <br>[许可](https://github.com/NHERI-SimCenter/EE-UQ/blob/master/LICENSE) |
| **[R2D](https://github.com/NHERI-SimCenter/R2DTool)**<br>图形界面 | 组织区域灾害情景、资产响应与损失空间分布 <br>[许可](https://github.com/NHERI-SimCenter/R2DTool/blob/master/LICENSE) |
| **[quoFEM](https://github.com/NHERI-SimCenter/quoFEM)**<br>图形界面 | 为已有有限元程序配置参数校准、可靠度和不确定性分析 <br>[许可](https://github.com/NHERI-SimCenter/quoFEM/blob/master/LICENSE) |
| **[pyIncore](https://github.com/IN-CORE/pyincore)**<br>Python · 服务 / API | 研究多基础设施损伤与恢复，使用平台数据前核对授权 <br>[许可](https://github.com/IN-CORE/pyincore/blob/develop/LICENSE) |
| **[CLIMADA](https://github.com/CLIMADA-project/climada_python)**<br>Python | 组合气象灾害、暴露和影响函数，比较适应措施 <br>[许可](https://github.com/CLIMADA-project/climada_python/blob/main/LICENSE) |

<a name="water"></a>

## 16　供排水与内涝

管网拓扑、水力工况、漏损与积水演算　·　17 项　·　[回目录 ↑](#目录)

| 资源与入口 | 科研用途与核查线索 |
| --- | --- |
| **[WNTR](https://github.com/USEPA/WNTR)**<br>Python | 生成供水管网破损与供水不足情景，比较节点服务恢复。水力情景无法单独预测路面塌陷。 <br>[许可](https://github.com/USEPA/WNTR/blob/main/LICENSE.md) · [PyPI](https://pypi.org/project/wntr/) |
| **[EPANET](https://github.com/OpenWaterAnalytics/EPANET)**<br>命令行 · 开发库 | 计算有压供水管网压力、流量与水质演化。有压供水，勿直接套作重力排水。 <br>[许可](https://github.com/OpenWaterAnalytics/EPANET/blob/dev/LICENSE) · [指南](https://www.epa.gov/water-research/epanet) · 功能对照 WaterGEMS |
| **[EPyT](https://github.com/OpenWaterAnalytics/EPyT)**<br>Python | 在 Python 中批量操作 EPANET 输入和输出 <br>[许可](https://github.com/OpenWaterAnalytics/EPyT/blob/dev/LICENSE.md) |
| **[SWMM](https://github.com/USEPA/Stormwater-Management-Model)**<br>命令行 · 开发库 | 建立子汇水区、雨水管渠和节点模型，核算超载与溢流 <br>[指南](https://www.epa.gov/water-research/storm-water-management-model-swmm) · 功能对照 InfoWorks ICM 管网 |
| **[PySWMM](https://github.com/pyswmm/pyswmm)**<br>Python | 按时间步采集管段流量与节点水位，比较泵闸调度情景 <br>[许可](https://github.com/pyswmm/pyswmm/blob/main/LICENSE.txt) · [PyPI](https://pypi.org/project/pyswmm/) |
| **[swmmio](https://github.com/pyswmm/swmmio)**<br>Python | 检查 SWMM 输入文件、制图并比较管网方案 <br>[许可](https://github.com/pyswmm/swmmio/blob/master/LICENSE) |
| **[swmm-api](https://pypi.org/project/swmm-api/)**<br>Python | 读写 SWMM 的 INP、报告和二进制结果文件 <br>[PyPI](https://pypi.org/project/swmm-api/) |
| **[SWMManywhere](https://github.com/ImperialCollegeLondon/SWMManywhere)**<br>Python | 在资料不足时试建合成排水网络，单独标记推断参数 <br>[许可](https://github.com/ImperialCollegeLondon/SWMManywhere/blob/main/LICENSE) |
| **[pandapipes](https://github.com/e2nIEE/pandapipes)**<br>Python | 模拟燃气和热力等管网稳态工况，核对介质模型 <br>[许可](https://github.com/e2nIEE/pandapipes/blob/develop/LICENSE) |
| **[pandapower](https://github.com/e2nIEE/pandapower)**<br>Python | 计算供电拓扑与潮流，联动研究泵站失电情景 <br>[许可](https://github.com/e2nIEE/pandapower/blob/develop/LICENSE) |
| **[HydroMT](https://github.com/Deltares/hydromt)**<br>Python · 命令行 | 将高程、河网、降雨等整理到水文计算网格 <br>[许可](https://github.com/Deltares/hydromt/blob/main/LICENSE) |
| **[SFINCS](https://github.com/Deltares/SFINCS)**<br>命令行 | 模拟地表洪水淹没范围，核查高程基准与边界水位 <br>[许可](https://github.com/Deltares/SFINCS/blob/main/LICENSE) · 功能对照 MIKE 21 |
| **[ANUGA](https://github.com/anuga-community/anuga_core)**<br>Python | 用浅水模型研究漫流路径和局地淹没深度 <br>[许可](https://github.com/anuga-community/anuga_core/blob/main/LICENSE.txt) |
| **[TELEMAC-MASCARET](https://www.opentelemac.org/)**<br>命令行 | 研究桥位河段二维或三维水流与输沙，校核糙率和断面 |
| **[xarray](https://github.com/pydata/xarray)**<br>Python | 按时间与网格坐标管理降雨、水深、温度等多维数据 <br>[许可](https://github.com/pydata/xarray/blob/main/LICENSE) |
| **[pysheds](https://github.com/pysheds/pysheds)**<br>Python | 从高程栅格提取汇流方向与集水区，核查涵洞和人工排水 <br>[许可](https://github.com/pysheds/pysheds/blob/master/LICENSE) |
| **[WhiteboxTools](https://github.com/jblindsay/whitebox-tools)**<br>命令行 | 处理激光高程和地形水文指标，复核洼地填平的影响 <br>[许可](https://github.com/jblindsay/whitebox-tools/blob/master/LICENSE.txt) |

<a name="fire"></a>

## 17　隧道火灾与疏散

烟气、通风、能见度与人员通行　·　7 项　·　[回目录 ↑](#目录)

| 资源与入口 | 科研用途与核查线索 |
| --- | --- |
| **[FDS](https://github.com/firemodels/fds)**<br>命令行 | 组织隧道热释放率和通风工况，检查网格与测点定义 <br>[许可](https://github.com/firemodels/fds/blob/master/LICENSE.md) · 功能对照 PyroSim 求解环节 |
| **[Smokeview](https://github.com/firemodels/smv)**<br>图形界面 | 读取 FDS 切片、等值面和烟气动画，核对物理量和色标 <br>[许可](https://github.com/firemodels/smv/blob/master/LICENSE.md) |
| **[FDSReader](https://github.com/FireDynamics/fdsreader)**<br>Python | 从 FDS 输出抽取温度、能见度与探头时程，先查版本兼容 <br>[许可](https://github.com/FireDynamics/fdsreader/blob/master/LICENSE) · [PyPI](https://pypi.org/project/fdsreader/) |
| **[CFAST](https://github.com/firemodels/cfast)**<br>命令行 | 以分区火灾模型筛选隔室工况，评估长隧道应用边界 <br>[许可](https://github.com/firemodels/cfast/blob/master/LICENSE.md) · [指南](https://www.nist.gov/services-resources/software/cfast) |
| **[JuPedSim](https://github.com/PedestrianDynamics/jupedsim)**<br>Python | 仿真人员轨迹和出口通行，比较瓶颈与可用路径 <br>[许可](https://github.com/PedestrianDynamics/jupedsim/blob/master/LICENSE) · 功能对照 Pathfinder 行人运动 |
| **[PedPy](https://github.com/PedestrianDynamics/PedPy)**<br>Python | 按统一测量区从轨迹计算人群速度、密度和流率 <br>[许可](https://github.com/PedestrianDynamics/PedPy/blob/main/LICENSE) |
| **[pyFDS-Evac](https://github.com/PedestrianDynamics/pyFDS-Evac)**<br>Python | 评估疏散计算与验证算例，核对人员轨迹和出口时间定义 <br>[许可](https://github.com/PedestrianDynamics/pyFDS-Evac/blob/main/LICENSE) |

<a name="gis"></a>

## 18　空间分析与遥感

坐标、形变、道路与地下管线空间关联　·　15 项　·　[回目录 ↑](#目录)

| 资源与入口 | 科研用途与核查线索 |
| --- | --- |
| **[QGIS](https://github.com/qgis/QGIS)**<br>Python · 图形界面 | 叠加井点、管线、桥梁和事件，使用 PyQGIS 批量制图 <br>[许可](https://github.com/qgis/QGIS/blob/master/COPYING) · 功能对照 ArcGIS |
| **[GDAL](https://github.com/OSGeo/gdal)**<br>命令行 · Python | 转换栅格和矢量格式，统一裁切范围与空间参考 <br>[许可](https://gdal.org/en/stable/license.html) · 功能对照 ArcGIS 批处理 |
| **[GeoPandas](https://github.com/geopandas/geopandas)**<br>Python | 将桥梁、监测点与事件做空间连接，统计影响范围 <br>[许可](https://github.com/geopandas/geopandas/blob/main/LICENSE.txt) · [PyPI](https://pypi.org/project/geopandas/) |
| **[Shapely](https://github.com/shapely/shapely)**<br>Python | 检查管线相交、自交、邻近关系与二维几何合法性 <br>[许可](https://github.com/shapely/shapely/blob/main/LICENSE.txt) |
| **[Fiona](https://github.com/Toblerity/Fiona)**<br>Python | 按要素读写矢量文件，保留字段编码和坐标参考 <br>[许可](https://github.com/Toblerity/Fiona/blob/main/LICENSE.txt) |
| **[pyproj](https://github.com/pyproj4/pyproj)**<br>Python | 显式转换坐标轴顺序和参考系，保留原坐标 <br>[许可](https://github.com/pyproj4/pyproj/blob/main/LICENSE) · [PyPI](https://pypi.org/project/pyproj/) |
| **[Rasterio](https://github.com/rasterio/rasterio)**<br>Python | 按窗口抽取地面高程和淹没深度，识别无效值 <br>[许可](https://github.com/rasterio/rasterio/blob/main/LICENSE.txt) |
| **[PostGIS](https://github.com/postgis/postgis)**<br>服务 / API | 为空间资产建立索引，查询事件周边的桥梁、管线和道路 <br>[许可](https://github.com/postgis/postgis/blob/master/COPYING) |
| **[GRASS GIS](https://github.com/OSGeo/grass)**<br>命令行 · Python · 图形界面 | 开展栅格地形、水文和视域批处理 <br>[许可](https://github.com/OSGeo/grass/blob/main/COPYING) · 功能对照 ArcGIS Spatial Analyst |
| **[CesiumJS](https://github.com/CesiumGS/cesium)**<br>开发库 | 在三维地球上组织桥梁、地形、灾害和时间变化图层 <br>[许可](https://github.com/CesiumGS/cesium/blob/main/LICENSE.md) |
| **[MapLibre GL JS](https://github.com/maplibre/maplibre-gl-js)**<br>开发库 | 用矢量瓦片显示设施状态、道路事件和分区统计 <br>[许可](https://github.com/maplibre/maplibre-gl-js/blob/main/LICENSE.txt) |
| **[iTowns](https://github.com/iTowns/itowns)**<br>开发库 | 展示多源地理数据、三维城市模型和地形 <br>[许可](https://github.com/iTowns/itowns/blob/master/LICENSE.md) |
| **[MintPy](https://github.com/insarlab/MintPy)**<br>Python | 处理 InSAR 时间序列，区分视线向位移与竖向沉降 <br>[许可](https://github.com/insarlab/MintPy/blob/main/LICENSE) |
| **[ISCE2](https://github.com/isce-framework/isce2)**<br>Python · 命令行 | 处理雷达干涉影像，核对轨道、地形和相干性 <br>[许可](https://github.com/isce-framework/isce2/blob/main/LICENSE) |
| **[GeoServer](https://github.com/geoserver/geoserver)**<br>服务 / API | 发布 WMS 与 WFS 图层，为内网地图提供统一入口 <br>[许可](https://github.com/geoserver/geoserver/blob/main/LICENSE.md) |

<a name="traffic"></a>

## 19　交通荷载与应急调度

车流、道路中断、灾时可达性与资源调配　·　9 项　·　[回目录 ↑](#目录)

| 资源与入口 | 科研用途与核查线索 |
| --- | --- |
| **[SUMO](https://github.com/eclipse-sumo/sumo)**<br>命令行 · Python | 仿真交通流与过桥车队，提取车速、间距和到达时刻 <br>[许可](https://github.com/eclipse-sumo/sumo/blob/main/LICENSE) · 功能对照 VISSIM |
| **[MATSim](https://github.com/matsim-org/matsim-libs)**<br>开发库 | 评估网络中断后出行选择与区域交通需求重分配 |
| **[NetworkX](https://github.com/networkx/networkx)**<br>Python | 计算桥梁中断对路网连通和绕行距离的影响 <br>[许可](https://github.com/networkx/networkx/blob/main/LICENSE.txt) · [PyPI](https://pypi.org/project/networkx/) |
| **[OSMnx](https://github.com/gboeing/osmnx)**<br>Python | 构建道路有向图，检查桥隧分层、单向和道路等级 <br>[许可](https://github.com/gboeing/osmnx/blob/main/LICENSE.txt) |
| **[OSRM](https://github.com/Project-OSRM/osrm-backend)**<br>命令行 · 服务 / API | 在本地计算路径和时间矩阵，比较抢修队到场时间 <br>[许可](https://github.com/Project-OSRM/osrm-backend/blob/master/LICENSE.TXT) |
| **[Valhalla](https://github.com/valhalla/valhalla)**<br>命令行 · 服务 / API | 构建多模式路线与可达圈，比较断路前后的服务范围 <br>[许可](https://github.com/valhalla/valhalla/blob/master/COPYING) |
| **[OR-Tools](https://github.com/google/or-tools)**<br>Python | 为抢修车辆和巡检任务建立容量、时窗与路径约束 <br>[许可](https://github.com/google/or-tools/blob/main/LICENSE) · 功能对照 CPLEX 部分优化 |
| **[SimPy](https://simpy.readthedocs.io/)**<br>Python | 模拟抢修排队、备件到货与作业资源占用过程 |
| **[TrackEval](https://github.com/JonathonLuiten/TrackEval)**<br>Python | 量化车辆追踪漏检和身份切换，为车流统计验收 <br>[许可](https://github.com/JonathonLuiten/TrackEval/blob/master/LICENSE) |

<a name="iot"></a>

## 20　物联网、告警与设备管理

从边缘协议到时序存储、回放和看板　·　18 项　·　[回目录 ↑](#目录)

| 资源与入口 | 科研用途与核查线索 |
| --- | --- |
| **[Mosquitto](https://github.com/eclipse-mosquitto/mosquitto)**<br>服务 / API · 命令行 | 搭建本地 MQTT 消息代理，按站点规划主题和访问边界 <br>[许可](https://github.com/eclipse-mosquitto/mosquitto/blob/master/LICENSE.txt) |
| **[Paho MQTT](https://github.com/eclipse-paho/paho.mqtt.python)**<br>Python | 接收传感器消息，记录设备序号、重传与到达时间 <br>[许可](https://github.com/eclipse-paho/paho.mqtt.python/blob/master/LICENSE.txt) · [PyPI](https://pypi.org/project/paho-mqtt/) |
| **[PyModbus](https://github.com/pymodbus-dev/pymodbus)**<br>Python | 在授权试验台读取寄存器，核对字节序与换算系数 <br>[许可](https://github.com/pymodbus-dev/pymodbus/blob/dev/LICENSE) · [PyPI](https://pypi.org/project/pymodbus/) |
| **[asyncua](https://github.com/FreeOpcUa/opcua-asyncio)**<br>Python | 通过 OPC UA 接入授权设备，保留质量码与源时间戳 <br>[许可](https://github.com/FreeOpcUa/opcua-asyncio/blob/master/COPYING) |
| **[ThingsBoard CE](https://github.com/thingsboard/thingsboard)**<br>服务 / API · 图形界面 | 管理设备档案、规则链和监测看板，选用前核对当前许可条件。上游已列使用条件，部署前按版本核对规模和用途。 <br>条款另核 · [许可](https://github.com/thingsboard/thingsboard/blob/master/LICENSE) |
| **[Node-RED](https://github.com/node-red/node-red)**<br>服务 / API · 图形界面 | 搭建采集、清洗和告警原型，分开原始与修正数据 <br>[许可](https://github.com/node-red/node-red/blob/main/LICENSE) |
| **[Apache Kafka](https://github.com/apache/kafka)**<br>服务 / API | 为高频采集提供分区日志与回放，按设备规划有序性 <br>[许可](https://github.com/apache/kafka/blob/trunk/LICENSE) |
| **[Apache Flink](https://github.com/apache/flink)**<br>服务 / API | 按事件时间开窗处理迟到数据，记录补算规则 <br>[许可](https://github.com/apache/flink/blob/master/LICENSE) |
| **[Telegraf](https://github.com/influxdata/telegraf)**<br>命令行 | 汇集主机与设备指标，转换成统一采集字段 <br>[许可](https://github.com/influxdata/telegraf/blob/master/LICENSE) |
| **[InfluxDB](https://github.com/influxdata/influxdb)**<br>服务 / API | 存储传感器时间序列，选型时核对不同版本的查询接口 <br>条款另核 · [许可](https://github.com/influxdata/influxdb/blob/main/LICENSE-MIT) |
| **[TimescaleDB](https://github.com/timescale/timescaledb)**<br>服务 / API | 用 PostgreSQL 组织时序分区和聚合，区分扩展许可 <br>条款另核 · [许可](https://github.com/timescale/timescaledb/blob/main/LICENSE) |
| **[Apache IoTDB](https://github.com/apache/iotdb)**<br>服务 / API | 按设备层次管理高频测点，评估压缩与降采样 <br>[许可](https://github.com/apache/iotdb/blob/master/LICENSE) |
| **[TDengine](https://github.com/taosdata/TDengine)**<br>服务 / API | 按设备标签组织时序记录，核查部署版本与企业功能 <br>条款另核 · [许可](https://github.com/taosdata/TDengine/blob/main/LICENSE) |
| **[VictoriaMetrics](https://github.com/VictoriaMetrics/VictoriaMetrics)**<br>服务 / API | 汇总系统健康指标，观察写入延迟和积压 <br>[许可](https://github.com/VictoriaMetrics/VictoriaMetrics/blob/master/LICENSE) |
| **[Prometheus](https://github.com/prometheus/prometheus)**<br>服务 / API | 采集服务可用率、丢包等运行指标并定义报警条件 <br>[许可](https://github.com/prometheus/prometheus/blob/main/LICENSE) |
| **[Alertmanager](https://github.com/prometheus/alertmanager)**<br>服务 / API | 配置报警分组、抑制与静默，复核恢复通知 <br>[许可](https://github.com/prometheus/alertmanager/blob/main/LICENSE) |
| **[Grafana](https://github.com/grafana/grafana)**<br>服务 / API · 图形界面 | 把实测、标记值与维修记录放到同一时间轴，核查告警依据 <br>条款另核 · [许可](https://github.com/grafana/grafana/blob/main/LICENSE) · 功能对照 Power BI 看板 |
| **[Camber](https://github.com/vukovicvl/camber)**<br>图形界面 · 服务 / API | 导入桥梁多通道 CSV，管理资产与传感器，查看时频图、阈值状态和地图。原名 BridgeQ。先用内置样例测试，平台阈值功能不代表工程预警已经验证 <br>[许可](https://github.com/vukovicvl/camber/blob/main/LICENSE) |

<a name="science"></a>

## 21　数值计算与统计

时序清洗、统计建模与开源数值环境　·　15 项　·　[回目录 ↑](#目录)

| 资源与入口 | 科研用途与核查线索 |
| --- | --- |
| **[NumPy](https://github.com/numpy/numpy)**<br>Python | 统一振动矩阵维度、精度和线性代数求解 <br>[许可](https://github.com/numpy/numpy/blob/main/LICENSE.txt) · [PyPI](https://pypi.org/project/numpy/) · 功能对照 MATLAB 数组计算 |
| **[pandas](https://github.com/pandas-dev/pandas)**<br>Python | 按时间戳对齐多源观测，追踪重采样前后的缺测率 <br>[许可](https://github.com/pandas-dev/pandas/blob/main/LICENSE) · [PyPI](https://pypi.org/project/pandas/) · 功能对照 Excel 数据整理 |
| **[Polars](https://github.com/pola-rs/polars)**<br>Python | 对大批传感器文件延迟扫描和分组聚合 <br>[许可](https://github.com/pola-rs/polars/blob/main/LICENSE) · [PyPI](https://pypi.org/project/polars/) |
| **[DuckDB](https://github.com/duckdb/duckdb)**<br>Python · 命令行 | 直接用 SQL 联查 Parquet、CSV 与运维事件台账 <br>[许可](https://github.com/duckdb/duckdb/blob/main/LICENSE) · [PyPI](https://pypi.org/project/duckdb/) |
| **[Apache Arrow](https://github.com/apache/arrow)**<br>Python · 开发库 | 用列式结构交换多语言监测数据，保留时间与类型元数据 <br>[许可](https://github.com/apache/arrow/blob/main/LICENSE.txt) · [PyPI](https://pypi.org/project/pyarrow/) |
| **[Dask](https://github.com/dask/dask)**<br>Python | 分块处理超出内存的传感器阵列，测试任务切分开销 <br>[许可](https://github.com/dask/dask/blob/main/LICENSE.txt) |
| **[SymPy](https://github.com/sympy/sympy)**<br>Python | 符号推导振动方程、求导和边界极限 <br>[许可](https://github.com/sympy/sympy/blob/master/LICENSE) · 功能对照 Mathematica |
| **[statsmodels](https://github.com/statsmodels/statsmodels)**<br>Python | 拟合含季节项的回归，检查残差自相关与置信区间 <br>[许可](https://github.com/statsmodels/statsmodels/blob/main/LICENSE.txt) · [PyPI](https://pypi.org/project/statsmodels/) · 功能对照 SPSS / Stata |
| **[scikit-learn](https://github.com/scikit-learn/scikit-learn)**<br>Python | 建立回归和分类基线，按设备或桥梁分组交叉验证 <br>[许可](https://github.com/scikit-learn/scikit-learn/blob/main/COPYING) · [PyPI](https://pypi.org/project/scikit-learn/) |
| **[PyMC](https://github.com/pymc-devs/pymc)**<br>Python | 用分层贝叶斯模型估计桥间差异和参数后验 <br>[许可](https://github.com/pymc-devs/pymc/blob/main/LICENSE) · [PyPI](https://pypi.org/project/pymc/) |
| **[NumPyro](https://github.com/pyro-ppl/numpyro)**<br>Python | 用 JAX 加速概率推断，检查多链收敛与有效样本量 <br>[许可](https://github.com/pyro-ppl/numpyro/blob/master/LICENSE.md) |
| **[ArviZ](https://github.com/arviz-devs/arviz)**<br>Python | 比较后验分布、预测检验与采样诊断 <br>[许可](https://github.com/arviz-devs/arviz/blob/main/LICENSE) |
| **[GNU Octave](https://octave.org/)**<br>命令行 · 图形界面 | 迁移矩阵与数值脚本，逐项检查专有函数和工具箱依赖 <br>功能对照 MATLAB |
| **[R](https://www.r-project.org/)**<br>命令行 · 图形界面 | 复核统计检验、回归和生存分析，固定包版本 <br>功能对照 SPSS / SAS |
| **[Julia](https://github.com/JuliaLang/julia)**<br>命令行 | 编写高性能科学计算与微分方程原型，保留环境清单 <br>[许可](https://github.com/JuliaLang/julia/blob/master/LICENSE.md) · 功能对照 MATLAB |

<a name="inverse"></a>

## 22　反演、降阶与优化

参数识别、科学机器学习与模型校准　·　24 项　·　[回目录 ↑](#目录)

| 资源与入口 | 科研用途与核查线索 |
| --- | --- |
| **[JAX](https://github.com/jax-ml/jax)**<br>Python | 对可微物理方程求导，比较自动微分与数值差分 <br>[许可](https://github.com/jax-ml/jax/blob/main/LICENSE) |
| **[PyTorch](https://github.com/pytorch/pytorch)**<br>Python | 训练病害识别和序列模型，按桥梁与时间分离数据 <br>[许可](https://github.com/pytorch/pytorch/blob/main/LICENSE) |
| **[TensorFlow](https://github.com/tensorflow/tensorflow)**<br>Python | 训练并转换边缘推理所需的神经网络 <br>[许可](https://github.com/tensorflow/tensorflow/blob/master/LICENSE) |
| **[PyTorch Geometric](https://github.com/pyg-team/pytorch_geometric)**<br>Python | 用桥梁拓扑或管网连接构建图学习任务，保留方向和边权 <br>[许可](https://github.com/pyg-team/pytorch_geometric/blob/master/LICENSE) |
| **[DeepXDE](https://github.com/lululxvi/deepxde)**<br>Python | 验证物理信息神经网络的方程残差、边界和观测误差 <br>[许可](https://github.com/lululxvi/deepxde/blob/master/LICENSE) |
| **[PhysicsNeMo](https://github.com/NVIDIA/physicsnemo)**<br>Python | 训练物理场代理模型，用独立工况检验外推误差 <br>[许可](https://github.com/NVIDIA/physicsnemo/blob/main/LICENSE.txt) |
| **[pyMOR](https://github.com/pymor/pymor)**<br>Python | 对重复求解的参数化方程构造降阶基底 <br>[许可](https://github.com/pymor/pymor/blob/main/LICENSE.txt) |
| **[PyDMD](https://github.com/PyDMD/PyDMD)**<br>Python | 从时空快照提取动态模态，对照试验频率和衰减率 <br>[许可](https://github.com/PyDMD/PyDMD/blob/master/LICENSE) · [PyPI](https://pypi.org/project/pydmd/) |
| **[EZyRB](https://github.com/mathLab/EZyRB)**<br>Python | 以高保真快照训练非侵入式降阶模型 <br>[许可](https://github.com/mathLab/EZyRB/blob/master/LICENSE.rst) |
| **[RBniCS](https://github.com/RBniCS/RBniCS)**<br>Python | 试验有限元投影降阶，注意与经典 FEniCS 环境的兼容性 <br>[许可](https://github.com/RBniCS/RBniCS/blob/master/COPYING) |
| **[SMT](https://github.com/SMTorg/smt)**<br>Python | 以有限元样本建立 Kriging 等代理，报告留出点误差 <br>[许可](https://github.com/SMTorg/smt/blob/master/LICENSE.txt) |
| **[GPyTorch](https://github.com/cornellius-gp/gpytorch)**<br>Python | 用高斯过程建模温度与响应关系，输出不确定性区间 <br>[许可](https://github.com/cornellius-gp/gpytorch/blob/main/LICENSE) |
| **[BoTorch](https://github.com/meta-pytorch/botorch)**<br>Python | 为高成本结构仿真挑选下一组试算参数 <br>[许可](https://github.com/meta-pytorch/botorch/blob/main/LICENSE) |
| **[pymoo](https://github.com/the-dual-space/pymoo)**<br>Python | 比较俘能效率、体积和应力约束的 Pareto 前沿 <br>[许可](https://github.com/the-dual-space/pymoo/blob/main/LICENSE) · [PyPI](https://pypi.org/project/pymoo/) · 功能对照 Isight 优化 |
| **[Optuna](https://github.com/optuna/optuna)**<br>Python | 管理超参数搜索、重复试验与提前终止，隔离最终测试集 <br>[许可](https://github.com/optuna/optuna/blob/master/LICENSE) · [PyPI](https://pypi.org/project/optuna/) |
| **[CVXPY](https://github.com/cvxpy/cvxpy)**<br>Python | 表达传感器权重和资源分配中的凸优化问题 <br>[许可](https://github.com/cvxpy/cvxpy/blob/master/LICENSE) · 功能对照 CVX |
| **[Pyomo](https://github.com/Pyomo/pyomo)**<br>Python | 建立巡检排程与整数优化模型，单独选择求解器 <br>[许可](https://github.com/Pyomo/pyomo/blob/main/LICENSE.md) |
| **[HiGHS](https://github.com/ERGO-Code/HiGHS)**<br>Python · 命令行 | 求解线性和混合整数规划，记录最优性间隙 <br>[许可](https://github.com/ERGO-Code/HiGHS/blob/master/LICENSE.txt) · 功能对照 Gurobi 部分模型 |
| **[CasADi](https://github.com/casadi/casadi)**<br>Python | 建立系统辨识和最优控制问题，检查离散化误差 <br>[许可](https://github.com/casadi/casadi/blob/main/LICENSE.txt) |
| **[OpenModelica](https://github.com/OpenModelica/OpenModelica)**<br>图形界面 · 命令行 | 组合机械、电气与热系统模型，检查功率平衡 <br>功能对照 Dymola / Simulink |
| **[PySINDy](https://github.com/dynamicslab/pysindy)**<br>Python | 从响应序列辨识稀疏动力学方程，用留出激励检查外推误差和微分噪声 <br>[许可](https://github.com/dynamicslab/pysindy/blob/main/LICENSE) · [PyPI](https://pypi.org/project/pysindy/) |
| **[emcee](https://github.com/dfm/emcee)**<br>Python | 用集合采样估计支座刚度、阻尼等参数的联合后验，检查链混合与参数相关性 <br>[许可](https://github.com/dfm/emcee/blob/main/LICENSE) · [PyPI](https://pypi.org/project/emcee/) |
| **[PINTS](https://github.com/pints-team/pints)**<br>Python | 把动力响应模型和测量误差模型分开，比较时序反演中不同噪声假设的影响 <br>[许可](https://github.com/pints-team/pints/blob/main/LICENSE.md) · [PyPI](https://pypi.org/project/pints/) |
| **[StructuralIdentifiability.jl](https://github.com/SciML/StructuralIdentifiability.jl)**<br>开发库 | 对简化常微分方程模型检查参数的结构可辨识性，再决定是否增加观测量。Julia 工具。理论可辨识性需与噪声、采样约束下的估计精度分开报告 <br>[许可](https://github.com/SciML/StructuralIdentifiability.jl/blob/master/LICENSE.md) |

<a name="papers"></a>

## 23　论文、专利与科研 Skills

任务清单、论文预审和交底质量控制　·　13 项　·　[回目录 ↑](#目录)

| 资源与入口 | 科研用途与核查线索 |
| --- | --- |
| **[ZZY Paper Review](https://github.com/ethanzaiyu/zzy-paper-review-JCR-1)**<br>Skills / MCP | 复算关键结果、逐处核查引文，对照原稿与回复信复核返修。仓库公开，复用和分发需另核授权。 <br>条款另核 |
| **[Patent Drafting Skills](https://github.com/Xuzhen-Li/patent-drafting-skills)**<br>Skills / MCP | 从方案整理技术交底和权利要求草稿，复核附图编号与实现依据。以公开案例试用，未公开交底材料留在授权环境。 <br>[许可](https://github.com/Xuzhen-Li/patent-drafting-skills/blob/main/LICENSE) |
| **[RE-paper-writing](https://github.com/Research-Equality/RE-paper-writing)**<br>Skills / MCP | 规划论文结构和证据需求，逐条核实生成内容与来源 <br>[许可](https://github.com/Research-Equality/RE-paper-writing/blob/main/LICENSE) |
| **[Scientific Agent Skills](https://github.com/K-Dense-AI/scientific-agent-skills)**<br>Skills / MCP | 按任务挑选统计、计算与文献模块，逐个核对外部服务和依赖 <br>[许可](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/LICENSE.md) |
| **[Scholar Kit](https://github.com/yy/scholar-kit)**<br>Skills / MCP | 组织引用、LaTeX 与数学检查，保留人工复核记录 <br>[许可](https://github.com/yy/scholar-kit/blob/main/LICENSE) |
| **[Nature Paper Skills](https://github.com/Boom5426/Nature-Paper-Skills)**<br>Skills / MCP | 练习稿件叙事和返修组织，具体稿约以目标期刊为准 <br>[许可](https://github.com/Boom5426/Nature-Paper-Skills/blob/main/LICENSE) |
| **[Academic Paper Writing Skill](https://github.com/nkyeah/academic-paper-writing-skill)**<br>Skills / MCP | 试读写作工作流，用公开片段检查结构和事实保持 <br>[许可](https://github.com/nkyeah/academic-paper-writing-skill/blob/main/LICENSE) |
| **[Awesome Paper Research Skills](https://github.com/fengmo11/awesome-paper-research-skills)**<br>Skills / MCP | 按研究阶段筛选论文技能，安装前回到原项目 <br>[许可](https://github.com/fengmo11/awesome-paper-research-skills/blob/main/LICENSE) |
| **[Research Agent Skills](https://github.com/KalarisLabs/research-agent-skills)**<br>Skills / MCP | 选择检索与证据整理任务，核对每项技能的输入和输出 <br>[许可](https://github.com/KalarisLabs/research-agent-skills/blob/main/LICENSE) |
| **[Claude Sciencing](https://github.com/dsatory/claude-sciencing)**<br>Skills / MCP | 借鉴文献记录和可追溯工作方式，原项目偏生命科学 <br>[许可](https://github.com/dsatory/claude-sciencing/blob/main/LICENSE) |
| **[Anthropic Skills](https://github.com/anthropics/skills)**<br>Skills / MCP | 参考文档生成与技能组织方式，逐个子目录检查授权。不同子目录许可可能不同。 <br>条款另核 |
| **[OpenAI Plugins](https://github.com/openai/plugins)**<br>Skills / MCP | 查阅 Codex 插件与技能示例，原 OpenAI Skills 项目已提示迁移 <br>条款另核 |
| **[Agent Skills](https://github.com/agentskills/agentskills)**<br>Skills / MCP | 查阅技能文件规范与验证工具，便于维护实验室工作流 <br>[许可](https://github.com/agentskills/agentskills/blob/main/LICENSE) |

<a name="library"></a>

## 24　文献、专利检索与文档解析

文献管理、PDF 解析、元数据与专利查新辅助　·　16 项　·　[回目录 ↑](#目录)

| 资源与入口 | 科研用途与核查线索 |
| --- | --- |
| **[Zotero](https://github.com/zotero/zotero)**<br>图形界面 | 组织文献、附件和引注，按项目维护可追溯条目 <br>[许可](https://www.zotero.org/support/licensing) · 功能对照 EndNote |
| **[Better BibTeX](https://github.com/retorquere/zotero-better-bibtex)**<br>图形界面 | 为 Zotero 固定引用键，自动导出 BibTeX 文献库 <br>[许可](https://github.com/retorquere/zotero-better-bibtex/blob/master/LICENSE) |
| **[JabRef](https://github.com/JabRef/jabref)**<br>图形界面 | 检查 BibTeX 字段、重复条目与附件路径 <br>[许可](https://github.com/JabRef/jabref/blob/main/LICENSE) · 功能对照 EndNote |
| **[Docling](https://github.com/docling-project/docling)**<br>Python · 命令行 | 把复杂 PDF 和表格转为结构化文本，保留页码以便回查 <br>[许可](https://github.com/docling-project/docling/blob/main/LICENSE) · [PyPI](https://pypi.org/project/docling/) |
| **[MinerU](https://github.com/opendatalab/MinerU)**<br>Python · 命令行 | 解析多栏论文与公式，抽查图表、上下标和特殊单位。含附加条件。 <br>条款另核 · [许可](https://github.com/opendatalab/MinerU/blob/master/LICENSE.md) |
| **[GROBID](https://github.com/grobidOrg/grobid)**<br>服务 / API | 从论文中提取标题、作者、参考文献和正文 TEI <br>[许可](https://github.com/grobidOrg/grobid/blob/master/LICENSE) |
| **[MarkItDown](https://github.com/microsoft/markitdown)**<br>Python · 命令行 | 将办公文档转换为可检索的 Markdown，原始版式另存 <br>[许可](https://github.com/microsoft/markitdown/blob/main/LICENSE) |
| **[OCRmyPDF](https://github.com/ocrmypdf/OCRmyPDF)**<br>命令行 | 为扫描件生成可搜索文本层，保留原始影像 <br>[许可](https://github.com/ocrmypdf/OCRmyPDF/blob/main/LICENSE) |
| **[Tesseract](https://github.com/tesseract-ocr/tesseract)**<br>命令行 | 离线识别标牌与扫描表格，抽查数字和单位 <br>[许可](https://github.com/tesseract-ocr/tesseract/blob/main/LICENSE) |
| **[PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR)**<br>Python | 处理中文图纸和表格文字，单独评估小字号与旋转标注 <br>[许可](https://github.com/PaddlePaddle/PaddleOCR/blob/main/LICENSE) |
| **[pdfplumber](https://github.com/jsvine/pdfplumber)**<br>Python | 从有文本层的 PDF 按坐标提取表格和字符 <br>[许可](https://github.com/jsvine/pdfplumber/blob/stable/LICENSE.txt) |
| **[OpenAlex](https://openalex.org/)**<br>服务 / API | 查找相关工作与引文关系，下载和 API 配额按平台说明 |
| **[Crossref](https://www.crossref.org/)**<br>服务 / API | 核验 DOI、期刊和题录，文献是否支持主张仍须读原文 |
| **[OpenCitations](https://opencitations.net/)**<br>服务 / API | 按标识符获取可用引用关系，记录覆盖范围 |
| **[Espacenet](https://www.epo.org/en/searching-for-patents/technical/espacenet)**<br>图形界面 | 查阅专利族与分类号，核对权利要求与公开日 |
| **[WIPO PATENTSCOPE](https://patentscope.wipo.int/)**<br>图形界面 | 按关键词、申请人及分类号交叉查阅公开专利文献。页面依赖浏览器脚本，可能需要登录。 |

<a name="write"></a>

## 25　学术绘图与成果输出

论文图件、技术交底书与可复现报告　·　17 项　·　[回目录 ↑](#目录)

| 资源与入口 | 科研用途与核查线索 |
| --- | --- |
| **[Matplotlib](https://github.com/matplotlib/matplotlib)**<br>Python | 按期刊栏宽绘制载荷、频谱与误差图，导出矢量图 <br>[PyPI](https://pypi.org/project/matplotlib/) · 功能对照 Origin |
| **[SciencePlots](https://github.com/garrettj403/SciencePlots)**<br>Python | 统一 Matplotlib 图形样式，检查字体和 LaTeX 依赖 <br>[许可](https://github.com/garrettj403/SciencePlots/blob/master/LICENSE) · [PyPI](https://pypi.org/project/scienceplots/) |
| **[Seaborn](https://github.com/mwaskom/seaborn)**<br>Python | 展示温度分组、残差分布和传感器关联 <br>[许可](https://github.com/mwaskom/seaborn/blob/master/LICENSE.md) · [PyPI](https://pypi.org/project/seaborn/) · 功能对照 Origin |
| **[Plotly](https://github.com/plotly/plotly.py)**<br>Python | 绘制支持缩放与悬浮读数的长时序交互图 <br>[许可](https://github.com/plotly/plotly.py/blob/main/LICENSE.txt) · [PyPI](https://pypi.org/project/plotly/) |
| **[Inkscape](https://gitlab.com/inkscape/inkscape)**<br>图形界面 · 命令行 | 编辑论文矢量插图和专利黑白附图，保留文字与图层 <br>功能对照 Illustrator |
| **[Graphviz](https://graphviz.org/)**<br>命令行 | 从文本批量生成管网拓扑、计算依赖与关系图 <br>功能对照 Visio |
| **[Mermaid](https://github.com/mermaid-js/mermaid)**<br>开发库 | 在 Markdown 中维护可对照版本的时序和流程图 <br>[许可](https://github.com/mermaid-js/mermaid/blob/develop/LICENSE) |
| **[D2](https://github.com/d2lang/d2)**<br>命令行 | 按文本定义导出科研系统架构图与流程图 <br>[许可](https://github.com/d2lang/d2/blob/master/LICENSE.txt) |
| **[diagrams.net](https://github.com/jgraph/drawio)**<br>图形界面 | 绘制监测系统、实验连接和技术交底示意图 <br>[许可](https://github.com/jgraph/drawio/blob/dev/LICENSE) · 功能对照 Visio |
| **[CeTZ](https://github.com/cetz-package/cetz)**<br>开发库 | 在 Typst 中编写参数化几何图和尺寸标注 <br>[许可](https://github.com/cetz-package/cetz/blob/master/LICENSE) |
| **[Pandoc](https://github.com/jgm/pandoc)**<br>命令行 | 批量转换 Markdown、DOCX 与 LaTeX，检查引注及公式 <br>[许可](https://github.com/jgm/pandoc/blob/main/COPYING.md) |
| **[Typst](https://github.com/typst/typst)**<br>命令行 | 以可复用模板编译公式、技术报告和专利附页 <br>[许可](https://github.com/typst/typst/blob/main/LICENSE) |
| **[Quarto](https://github.com/quarto-dev/quarto-cli)**<br>命令行 | 把数据、代码和图表组织为可重新生成的科研报告 <br>[许可](https://github.com/quarto-dev/quarto-cli/blob/main/COPYING.md) |
| **[python-docx](https://github.com/python-openxml/python-docx)**<br>Python | 从结构化结果生成 Word 表格与交底文档，校对样式 <br>[许可](https://github.com/python-openxml/python-docx/blob/master/LICENSE) · [PyPI](https://pypi.org/project/python-docx/) · 功能对照 Word 批处理 |
| **[openpyxl](https://openpyxl.readthedocs.io/)**<br>Python | 读写 XLSX 监测台账和审稿整改表，公式计算另行验证 <br>[PyPI](https://pypi.org/project/openpyxl/) |
| **[PptxGenJS](https://github.com/gitbrent/PptxGenJS)**<br>开发库 | 批量生成可编辑的汇报页与图表，检查母版和文字溢出 <br>[许可](https://github.com/gitbrent/PptxGenJS/blob/master/LICENSE) |
| **[LibreOffice](https://www.libreoffice.org/)**<br>图形界面 · 命令行 | 在 Linux 上批量导出办公文档为 PDF，检查缺字与分页 <br>功能对照 Microsoft Office |

<a name="local"></a>

## 26　本地 AI 与科研应用

离线推理、知识库、算法服务与看板　·　17 项　·　[回目录 ↑](#目录)

| 资源与入口 | 科研用途与核查线索 |
| --- | --- |
| **[llama.cpp](https://github.com/ggml-org/llama.cpp)**<br>命令行 | 运行量化本地模型，记录上下文长度、吞吐与内存占用 <br>[许可](https://github.com/ggml-org/llama.cpp/blob/master/LICENSE) |
| **[MLX LM](https://github.com/ml-explore/mlx-lm)**<br>Python · 命令行 | 在 Apple Silicon 运行语言模型，评估统一内存与量化误差 <br>[许可](https://github.com/ml-explore/mlx-lm/blob/main/LICENSE) |
| **[vLLM](https://github.com/vllm-project/vllm)**<br>服务 / API · 命令行 | 在兼容 GPU 环境部署模型服务，测并发延迟和显存峰值 <br>[许可](https://github.com/vllm-project/vllm/blob/main/LICENSE) |
| **[SGLang](https://github.com/sgl-project/sglang)**<br>服务 / API · 命令行 | 组织推理服务与结构化输出测试，比较不同批次的吞吐 <br>[许可](https://github.com/sgl-project/sglang/blob/main/LICENSE) |
| **[Ollama](https://github.com/ollama/ollama)**<br>服务 / API · 命令行 | 管理本地推理模型并提供 API，模型权重另核许可 <br>[许可](https://github.com/ollama/ollama/blob/main/LICENSE) |
| **[Open WebUI](https://github.com/open-webui/open-webui)**<br>服务 / API · 图形界面 | 搭建内网对话入口，核查品牌条款与数据出站设置。核对品牌与部署条件。 <br>条款另核 · [许可](https://github.com/open-webui/open-webui/blob/main/LICENSE) · [指南](https://docs.openwebui.com/license/) |
| **[Qdrant](https://github.com/qdrant/qdrant)**<br>服务 / API | 存储规范和论文片段向量，按版本与文档类型过滤 <br>[许可](https://github.com/qdrant/qdrant/blob/master/LICENSE) |
| **[FAISS](https://github.com/facebookresearch/faiss)**<br>Python | 比较本地相似检索的准确率、内存和召回速度 <br>[许可](https://github.com/facebookresearch/faiss/blob/main/LICENSE) |
| **[RAGFlow](https://github.com/infiniflow/ragflow)**<br>服务 / API · 图形界面 | 组织文档分块与检索问答，抽样核对引用原页 <br>[许可](https://github.com/infiniflow/ragflow/blob/main/LICENSE) |
| **[LlamaIndex](https://github.com/run-llama/llama_index)**<br>Python | 搭建可回查的本地论文索引，记录切分和检索参数 <br>[许可](https://github.com/run-llama/llama_index/blob/main/LICENSE) |
| **[LangGraph](https://github.com/langchain-ai/langgraph)**<br>Python | 把资料提取、计算、复核编排成有人工确认点的流程 <br>[许可](https://github.com/langchain-ai/langgraph/blob/main/LICENSE) |
| **[DSPy](https://github.com/stanfordnlp/dspy)**<br>Python | 用固定评测集优化问答流程，留独立测试集 <br>[许可](https://github.com/stanfordnlp/dspy/blob/main/LICENSE) |
| **[FastAPI](https://github.com/fastapi/fastapi)**<br>Python | 将已验证的频率识别或传感器质检程序封装为接口 <br>[许可](https://github.com/fastapi/fastapi/blob/master/LICENSE) · [PyPI](https://pypi.org/project/fastapi/) |
| **[Streamlit](https://github.com/streamlit/streamlit)**<br>Python | 快速搭建科研原型和数据筛选页面 <br>[许可](https://github.com/streamlit/streamlit/blob/develop/LICENSE) · [PyPI](https://pypi.org/project/streamlit/) |
| **[Gradio](https://github.com/gradio-app/gradio)**<br>Python | 制作模型输入输出对照界面，私有数据禁用公开分享 <br>[许可](https://github.com/gradio-app/gradio/blob/main/LICENSE) |
| **[Dash](https://github.com/plotly/dash)**<br>Python | 构建桥梁测点联动与多时间窗比较看板 <br>[许可](https://github.com/plotly/dash/blob/dev/LICENSE) · [PyPI](https://pypi.org/project/dash/) |
| **[Panel](https://github.com/holoviz/panel)**<br>Python | 将 Python 图表、参数与计算结果组合为交互应用 <br>[许可](https://github.com/holoviz/panel/blob/main/LICENSE.txt) |

<a name="repro"></a>

## 27　科研复现与工程交付

依赖隔离、算例管理、回归测试与部署　·　13 项　·　[回目录 ↑](#目录)

| 资源与入口 | 科研用途与核查线索 |
| --- | --- |
| **[uv](https://github.com/astral-sh/uv)**<br>命令行 | 锁定每个科研项目的 Python 版本与第三方依赖 <br>[许可](https://github.com/astral-sh/uv/blob/main/LICENSE-MIT) |
| **[DVC](https://github.com/treeverse/dvc)**<br>命令行 | 为大规模传感器数据和模型记录版本与校验信息 <br>[许可](https://github.com/treeverse/dvc/blob/main/LICENSE) |
| **[Snakemake](https://github.com/snakemake/snakemake)**<br>命令行 | 按文件依赖调度预处理、仿真与出图，支持失败后续跑 <br>[许可](https://github.com/snakemake/snakemake/blob/main/LICENSE.md) |
| **[MLflow](https://github.com/mlflow/mlflow)**<br>Python | 追踪参数、指标、模型和算例产物，便于对照历史试验 <br>[许可](https://github.com/mlflow/mlflow/blob/master/LICENSE.txt) |
| **[JupyterLab](https://github.com/jupyterlab/jupyterlab)**<br>图形界面 | 组织可交互计算笔记，交付前从空内核顺序重跑 <br>[许可](https://github.com/jupyterlab/jupyterlab/blob/main/LICENSE) |
| **[Papermill](https://github.com/nteract/papermill)**<br>Python · 命令行 | 对桥号、时间与工况参数批量执行笔记本 <br>[许可](https://github.com/nteract/papermill/blob/main/LICENSE) |
| **[pytest](https://github.com/pytest-dev/pytest)**<br>命令行 | 将手算梁、标准信号和边界条件写成回归测试 <br>[许可](https://github.com/pytest-dev/pytest/blob/main/LICENSE) |
| **[Hypothesis](https://github.com/HypothesisWorks/hypothesis)**<br>Python | 用属性测试覆盖单位换算、空输入和极端传感器值 <br>[许可](https://github.com/HypothesisWorks/hypothesis/blob/master/LICENSE.txt) |
| **[Playwright](https://github.com/microsoft/playwright)**<br>Python · 命令行 | 自动检查监测平台筛选、导出和图表交互 <br>[许可](https://github.com/microsoft/playwright/blob/main/LICENSE) |
| **[Ruff](https://github.com/astral-sh/ruff)**<br>命令行 | 批量检查与格式化科研 Python 脚本 <br>[许可](https://github.com/astral-sh/ruff/blob/main/LICENSE) |
| **[Podman](https://github.com/podman-container-tools/podman)**<br>命令行 | 在独立容器内复现实验环境，限制挂载与写入 <br>[许可](https://github.com/podman-container-tools/podman/blob/main/LICENSE) |
| **[Apptainer](https://github.com/apptainer/apptainer)**<br>命令行 | 在共享 Linux 与高性能计算集群上携带求解器环境 <br>[许可](https://github.com/apptainer/apptainer/blob/main/LICENSE.md) |
| **[git-annex](https://git-annex.branchable.com/)**<br>命令行 | 跨工作站跟踪大文件副本和可用性，分开存放代码与原始记录 |

<a name="data"></a>

## 28　桥梁实测与结构基准

多桥、多工况和有限元模型，区分真实、试验与合成　·　17 项　·　[回目录 ↑](#目录)

| 资源与入口 | 科研用途与核查线索 |
| --- | --- |
| **[KW51 铁路桥监测](https://zenodo.org/records/3745914)**<br>数据与算例 | 实桥监测。按加固前、施工期与加固后切分，比较环境影响与模态变化 <br>[研究档案](BRIDGES.md#kw51) |
| **[KW51 有限元模型](https://zenodo.org/records/17366772)**<br>数据与算例 · MATLAB 依赖 | 数值模型。和同桥实测记录配对，先核查求解器格式、测点及坐标。含蓝图、列车准静力与模态示例，原脚本依赖 MATLAB 与 Stabil。仿真和同桥观测须分栏 |
| **[Hell Bridge 试验场](https://zenodo.org/records/14632942)**<br>数据与算例 | 受控试验。按施加损伤阶段留出，检查损伤识别对工况的敏感性。v4 附 100 Hz HDF5、布点图及结构图。足尺退役试验桥已经迁至新基础 <br>[研究档案](BRIDGES.md#hell) |
| **[钢纵梁桥静动载试验](https://zenodo.org/records/15497673)**<br>数据与算例 | 受控试验。用静载响应交叉检查环境振动识别出的变化。Route 345 请用 v2。作者已修正 v1 将多个场景应变错误取自同一场景的问题 <br>[研究档案](BRIDGES.md#rt345) |
| **[Bergsøysund 浮桥](https://zenodo.org/records/8051201)**<br>数据与算例 | 实桥监测。按风浪条件分层分析环境与结构响应的关系。发布文件为 2 Hz 与 10 Hz，风浪和浮托边界与陆上桥梁不同 <br>[研究档案](BRIDGES.md#berg) |
| **[Gjemnessund 桥](https://zenodo.org/records/5979695)**<br>数据与算例 | 实桥监测。对齐长期风况与加速度，用不同时期检验稳定性。发布文件为 2 Hz 与 10 Hz，不能替代 200 Hz 原采样记录 <br>[研究档案](BRIDGES.md#gjem) |
| **[瑞典钢桥监测](https://zenodo.org/records/8300495)**<br>数据与算例 | Vänersborg 铁路开启桥。按 64 次开桥事件比较已确认断裂前、中、后的信号 <br>[研究档案](BRIDGES.md#van) |
| **[混凝土箱梁桥荷载试验](https://zenodo.org/records/18860209)**<br>数据与算例 | 荷载试验与监测。先区分已知荷载和运营事件再作对照 <br>[研究档案](BRIDGES.md#box) |
| **[FHWA NBI](https://www.fhwa.dot.gov/bridge/nbi/ascii.cfm)**<br>数据与算例 | 桥梁资产清单。按年度核对字段定义与编码变化，研究桥龄和状态分布 |
| **[Z24 桥试验](https://bwk.kuleuven.be/bwm/z24)**<br>数据与算例 | 瑞士斜交预应力混凝土箱梁桥。对照长期温变与拆除前的分阶段损伤试验。KU Leuven 限非商业研究，需登记、致谢并引用相关论文，不得转交第三方 <br>[研究档案](BRIDGES.md#z24) · 条款另核 · [许可](https://bwk.kuleuven.be/bwm/z24) |
| **[openLAB 损伤加载](https://zenodo.org/records/18546379)**<br>数据与算例 | 对比不同损伤阶段的激振与振动速度，按轨道车辆位置区分通过事件 <br>[研究档案](BRIDGES.md#openload) |
| **[openLAB 混凝土硬化](https://zenodo.org/records/12735389)**<br>数据与算例 | 跟踪施工期温度和加速度，研究早龄期混凝土动力特性演变。公开上传部分为 49 天，不能按整个施工期连续数据使用 <br>[研究档案](BRIDGES.md#early) |
| **[FLOOD-SHAB 斜拉桥](https://zenodo.org/records/20443860)**<br>数据与算例 | 对齐水文事件、索力和模态指标，识别环境扰动和缺测。约半小时一条特征记录，不含原始加速度时程。水位是上游代理量 <br>[研究档案](BRIDGES.md#flood) |
| **[钢桁架缩尺试验](https://zenodo.org/records/15658671)**<br>数据与算例 | 根据缩尺试件的应变与位移比较不同构件缺失后的传力变化。属于实验室数据，外推前核查相似准则、支承和加载条件 <br>[研究档案](BRIDGES.md#truss) |
| **[桁架桥连续倒塌案例库](https://zenodo.org/records/8154618)**<br>数据与算例 | 按桥型、初始损伤、破坏传播与后果检索历史案例，建立待验证的场景集合。案例字段不提供可直接标定触发阈值的同步传感器波形 <br>[研究档案](BRIDGES.md#history) |
| **[6 米钢桁架振动基准](https://github.com/HuapingWan/Truss-Bridge-Model-Vibration-Benchmark-Dataset)**<br>数据与算例 | Q235 简支桁架模型。比较激振器与两轴车下 16 个结构状态的加速度或位移。数据下载位于仓库说明，仓库许可与外部数据使用条件分别核对 <br>[研究档案](BRIDGES.md#q235) · 条款另核 · [许可](https://github.com/HuapingWan/Truss-Bridge-Model-Vibration-Benchmark-Dataset/blob/main/LICENSE) |
| **[Munich 试验桥样例](https://github.com/imcs-compsim/munich-bridge-data)**<br>数据与算例 · Python · MATLAB 依赖 | 复现一次加载试验的加速度、应变、力和倾角时程，用 Python 或 MATLAB 核对读数。仓库只含一组样例，完整数据另向作者申请 <br>[研究档案](BRIDGES.md#munich) · [许可](https://github.com/imcs-compsim/munich-bridge-data/blob/main/LICENSE) |

<a name="bench"></a>

## 29　巡检、管网与灾害数据

病害图像、点云与跨领域复现实例　·　13 项　·　[回目录 ↑](#目录)

| 资源与入口 | 科研用途与核查线索 |
| --- | --- |
| **[CODEBRIM](https://zenodo.org/records/2620293)**<br>数据与算例 | 混凝土桥梁多标签病害图像，训练前核对标注粒度与许可 |
| **[SegCODEBRIM](https://zenodo.org/records/10071534)**<br>数据与算例 | 源于 CODEBRIM 的裂缝分割标注，勿将两者当独立外测 |
| **[dacl10k Toolkit](https://github.com/phiyodr/dacl10k-toolkit)**<br>Python | 按上游说明取得桥检数据并复用标注与评估工具 |
| **[Bridge Crack Dataset](https://zenodo.org/records/17905739)**<br>数据与算例 | 桥梁裂缝图像。按原始来源分组，避免邻近裁片跨集合 |
| **[FIND 裂缝融合图像](https://zenodo.org/records/6383044)**<br>数据与算例 | 比较融合图像对裂缝识别的增益，核查原图与衍生图对应关系 |
| **[桥梁无人机激光点云](https://zenodo.org/records/18531104)**<br>数据与算例 | 航测点云。检查遮挡与密度对构件提取的影响 |
| **[桥梁合成三维点云](https://zenodo.org/records/18593422)**<br>数据与算例 | 合成数据。仅用于预训练或算法测试，单列真实点云上的结果 |
| **[BattLeDIM](https://zenodo.org/records/4017659)**<br>数据与算例 | 供水漏损仿真基准。比较泄漏定位偏差、误报与首次检出延迟 |
| **[BattLeDIM 评测程序](https://zenodo.org/records/6962143)**<br>数据与算例 | 固定版本的评测代码与数据生成器，检查与所选数据的对应关系 |
| **[SWMM 排水与入渗池模型](https://zenodo.org/records/19606749)**<br>数据与算例 | 模型文件。复核降雨、入渗边界和节点积水，勿作本地实测 |
| **[USGS 地震目录](https://earthquake.usgs.gov/earthquakes/search/)**<br>数据与算例 | 检索地震事件时间、位置与震级，注意目录不提供桥址实测响应 |
| **[PEER NGA-West2](https://ngawest2.berkeley.edu/)**<br>数据与算例 | 按场地和震源参数选强震记录，下载需遵守账户及使用条款 <br>条款另核 |
| **[Firemodels EXP](https://github.com/firemodels/exp)**<br>数据与算例 | 对照火灾试验测点和 FDS 模拟结果，检查仪器位置与时间对齐 <br>[许可](https://github.com/firemodels/exp/blob/master/LICENSE.md) |

---

[回到目录](#目录) · [核验与维护](METHOD.md) · [实战路线](ROUTES.md)
