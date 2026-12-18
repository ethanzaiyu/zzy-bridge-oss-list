# 研究路线

[首页](README.md) · [按任务搜索](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=ways) · [全部工具](data/tools.csv)

展开一个任务即可查看输入、步骤和验收条件。

<a name="r1"></a>
<details>
<summary><strong>01　实桥模态与拉索索力</strong></summary>

[SciPy](https://github.com/scipy/scipy) · [pyOMA2](https://github.com/dagghe/pyOMA2) · [pyOMA](https://github.com/pyOMA-dev/pyOMA) · [FilterPy](https://github.com/rlabbe/filterpy) · [KW51 铁路桥监测](https://zenodo.org/records/3745914)

- **准备**　现场时间戳、测点方向、索长与线密度，记录温度和张拉状态。
- **步骤**　先核对时钟和采样率，按环境分层提取频谱，用两种辨识方法复查频率和振型。拉索另核边界、垂度和弯曲刚度。
- **验收**　交付稳定图、模态配对和不确定性。KW51 练习桥梁模态，索力必须另与同索张拉或标定记录对照。

[在图谱打开此路线 ↗](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=ways&route=1) · [回到顶部](#研究路线)

</details>

<a name="r2"></a>
<details>
<summary><strong>02　传感器漂移与设备寿命</strong></summary>

[DuckDB](https://github.com/duckdb/duckdb) · [Pandera](https://github.com/unionai-oss/pandera) · [ruptures](https://github.com/deepcharles/ruptures) · [River](https://github.com/online-ml/river) · [lifelines](https://github.com/CamDavidsonPilon/lifelines) · [Grafana](https://github.com/grafana/grafana)

- **准备**　原始值、采集时间、设备序号、安装与维修工单、天气及同类点位。
- **步骤**　检查掉线、重复与跳变，再用同类点位和温度作对照。区分传感器拆换、真实事件与环境响应，单独存放修正序列。
- **验收**　按设备留出已知故障，报告每设备日误报、检出延迟和漏报。保留未失效设备的删失信息。

[在图谱打开此路线 ↗](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=ways&route=2) · [回到顶部](#研究路线)

</details>

<a name="r3"></a>
<details>
<summary><strong>03　双目视觉测挠度</strong></summary>

[PyAV](https://github.com/PyAV-Org/PyAV) · [OpenCV](https://github.com/opencv/opencv) · [AprilTag](https://github.com/AprilRobotics/apriltag) · [OpenCorr](https://github.com/vincentjzy/OpenCorr) · [PyVista](https://github.com/pyvista/pyvista)

- **准备**　同步左右视频、标定板、已知长度、静止参考点和独立位移计。
- **步骤**　先核对帧时间，再做内外参标定和极线校正。跟踪桥面和参考点，三角化后三维坐标转到桥梁坐标系。
- **验收**　报告重投影误差、静止段漂移、毫米级绝对误差和相位差。按距离与光照分别列出失效片段。

[在图谱打开此路线 ↗](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=ways&route=3) · [回到顶部](#研究路线)

</details>

<a name="r4"></a>
<details>
<summary><strong>04　无人机巡检与桥面无损检测</strong></summary>

[OpenDroneMap](https://github.com/OpenDroneMap/ODM) · [Open3D](https://github.com/isl-org/Open3D) · [CVAT](https://github.com/cvat-ai/cvat) · [scikit-image](https://github.com/scikit-image/scikit-image) · [gprMax](https://github.com/gprMax/gprMax) · [CODEBRIM](https://zenodo.org/records/2620293)

- **准备**　带位置与时间的原图、标尺、航线、构件编号及现场复核记录。
- **步骤**　先重建和配准，再按构件标注，用独立桥梁验证病害识别。热像和雷达按可用条件另作对照，仿真回波单列。
- **验收**　交付病害坐标、可检尺寸与漏检样本。可见裂缝及内部脱空分开验收，不能仅靠照片认定内部缺陷。

[在图谱打开此路线 ↗](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=ways&route=4) · [回到顶部](#研究路线)

</details>

<a name="r5"></a>
<details>
<summary><strong>05　压电俘能与自供电节点</strong></summary>

[build123d](https://github.com/build123d/build123d) · [Gmsh](https://gmsh.info/) · [SfePy 压电示例](https://sfepy.org/doc/examples/multi_physics-piezo_elastodynamic.html) · [ngspice](https://ngspice.sourceforge.io/) · [PyVISA](https://github.com/pyvisa/pyvisa) · [pymoo](https://github.com/the-dual-space/pymoo)

- **准备**　梁体几何、压电材料方向、激励时程、整流电路、储能电压与节点占空比。
- **步骤**　对照开路与带载工况，再将等效源接入整流储能电路。实测同步电压电流，按同一工作周期积分能量。
- **验收**　给出母线可用能量、负载能耗、启动与最低电压。峰值功率不能证明持续供电，实测和仿真分列。

[在图谱打开此路线 ↗](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=ways&route=5) · [回到顶部](#研究路线)

</details>

<a name="r6"></a>
<details>
<summary><strong>06　桥梁抗震与路网韧性</strong></summary>

[OpenQuake](https://github.com/gem/oq-engine) · [eqsig](https://github.com/eng-tools/eqsig) · [OpenSeesPy](https://github.com/zhuminjie/OpenSeesPy) · [Pelicun](https://github.com/NHERI-SimCenter/pelicun) · [NetworkX](https://github.com/networkx/networkx) · [pyIncore](https://github.com/IN-CORE/pyincore)

- **准备**　桥梁清单、场地与地震动记录、桥墩支座模型、路网和修复时间假设。
- **步骤**　统一加速度单位和场地条件，批量求响应，用适配桥型的易损性关系估算通行能力，再模拟绕行与修复。
- **验收**　同时提交单桥响应复核、损伤概率、路网可达率和恢复曲线。单独做脆弱性与抢修顺序敏感性分析。

[在图谱打开此路线 ↗](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=ways&route=6) · [回到顶部](#研究路线)

</details>

<a name="r7"></a>
<details>
<summary><strong>07　车桥耦合与疲劳评估</strong></summary>

[SUMO](https://github.com/eclipse-sumo/sumo) · [PyCBA](https://github.com/ccaprani/pycba) · [ospgrillage](https://github.com/ssp-research/ospgrillage) · [OpenSees VBI](https://github.com/MTalebi/OpenSees-VBI-Simulation) · [rainflow](https://github.com/iamlikeme/rainflow) · [pyLife](https://github.com/boschresearch/pylife)

- **准备**　车辆轴重、轴距与速度，桥面不平度，构件截面和应变片方向。
- **步骤**　先用移动静载核对影响线，逐步加入车体动力和路面激励。校对实测应力时程后提取雨流循环。
- **验收**　核对反力平衡、动态放大、循环矩阵与疲劳曲线适用性。单独列出超载和缺测对结果的影响。

[在图谱打开此路线 ↗](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=ways&route=7) · [回到顶部](#研究路线)

</details>

<a name="r8"></a>
<details>
<summary><strong>08　抗风与风致振动</strong></summary>

[Gmsh](https://gmsh.info/) · [OpenFOAM](https://openfoam.org/) · [preCICE](https://github.com/precice/precice) · [ParaView](https://www.paraview.org/) · [Gjemnessund 桥](https://zenodo.org/records/5979695)

- **准备**　桥面断面、来流条件、结构频率与阻尼，同步风速和加速度。
- **步骤**　先验证静态三分力与网格敏感性，再耦合位移和气动力。用公开实桥记录练习分风向统计。
- **验收**　报告无量纲系数、关键频率、耦合收敛和独立风洞或实桥对照，不把算例结果直接当作设计值。

[在图谱打开此路线 ↗](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=ways&route=8) · [回到顶部](#研究路线)

</details>

<a name="r9"></a>
<details>
<summary><strong>09　排水管网与道路积水</strong></summary>

[QGIS](https://github.com/qgis/QGIS) · [GeoPandas](https://github.com/geopandas/geopandas) · [SWMM](https://github.com/USEPA/Stormwater-Management-Model) · [PySWMM](https://github.com/pyswmm/pyswmm) · [SFINCS](https://github.com/Deltares/SFINCS) · [PostGIS](https://github.com/postgis/postgis)

- **准备**　井号及上下游关系、管底高程、管径与断面、地形、降雨和实测液位。
- **步骤**　先查孤立管段、错接和高程基准，分场次校准管网。把溢流过程映射到地表模型，显式记录交换方式。
- **验收**　分别验收管网连续性误差、峰值、峰现时间、淹没深度与范围。用未参与校准的降雨场次复核。

[在图谱打开此路线 ↗](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=ways&route=9) · [回到顶部](#研究路线)

</details>

<a name="r10"></a>
<details>
<summary><strong>10　供水漏损与路面塌陷排查</strong></summary>

[EPANET](https://github.com/OpenWaterAnalytics/EPANET) · [WNTR](https://github.com/USEPA/WNTR) · [BattLeDIM](https://zenodo.org/records/4017659) · [pyGIMLi](https://github.com/gimli-org/pyGIMLi) · [gprMax](https://github.com/gprMax/gprMax) · [QGIS](https://github.com/qgis/QGIS)

- **准备**　压力、流量、阀门、管材与管龄、土层和道路变形观测。
- **步骤**　用水力模型筛查漏损候选段，再与雷达、物探和工单证据空间匹配。将渗流、土体流失与地表变形分开论证。
- **验收**　分别报告漏点定位偏差和独立开挖或检测结果。漏损概率不能直接换算成塌陷概率。

[在图谱打开此路线 ↗](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=ways&route=10) · [回到顶部](#研究路线)

</details>

<a name="r11"></a>
<details>
<summary><strong>11　隧道火灾与疏散</strong></summary>

[FDS](https://github.com/firemodels/fds) · [Smokeview](https://github.com/firemodels/smv) · [FDSReader](https://github.com/FireDynamics/fdsreader) · [JuPedSim](https://github.com/PedestrianDynamics/jupedsim) · [PedPy](https://github.com/PedestrianDynamics/PedPy) · [Firemodels EXP](https://github.com/firemodels/exp)

- **准备**　隧道断面、通风边界、设计火源、测点、人员初始分布与试验依据。
- **步骤**　独立运行烟气和疏散算例，按相同空间基准和时钟映射能见度、温度与轨迹。明确数据接口和插值假设。
- **验收**　检查网格与时间步敏感性、探头时程和出口通行量。使用项目批准的适用判据，由专业人员复核。

[在图谱打开此路线 ↗](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=ways&route=11) · [回到顶部](#研究路线)

</details>

<a name="r12"></a>
<details>
<summary><strong>12　事故视频证据时间轴</strong></summary>

[FFmpeg](https://ffmpeg.org/) · [PyAV](https://github.com/PyAV-Org/PyAV) · [PySceneDetect](https://github.com/Breakthrough/PySceneDetect) · [OpenCV](https://github.com/opencv/opencv) · [QGIS](https://github.com/qgis/QGIS)

- **准备**　获准处理的原始视频、时钟偏差、监测记录与现场测量。
- **步骤**　原文件只读，记录哈希和显示时间戳。通过共享事件同步机位，把观察、推断和无法辨认的区间分开。
- **验收**　每个关键事件保留原视频、帧时间、位置与同步误差。无几何与时间标定时不报告精确速度或长度。

[在图谱打开此路线 ↗](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=ways&route=12) · [回到顶部](#研究路线)

</details>

<a name="r13"></a>
<details>
<summary><strong>13　桥梁孪生与监测看板</strong></summary>

[IfcOpenShell](https://github.com/IfcOpenShell/IfcOpenShell) · [IfcTester](https://docs.ifcopenshell.org/ifctester.html) · [Mosquitto](https://github.com/eclipse-mosquitto/mosquitto) · [Apache IoTDB](https://github.com/apache/iotdb) · [Grafana](https://github.com/grafana/grafana) · [CesiumJS](https://github.com/CesiumGS/cesium)

- **准备**　IFC 模型、构件编码、点位编码、坐标系统与设备台账。
- **步骤**　先映射构件与点位，再接入模拟遥测，验证时间戳、缺测标记和历史回放。模型交换和坐标转换单独验收。
- **验收**　随机抽取构件核查对应传感器，演练离线、乱序和复位。没有新数据时必须显示过期状态。

[在图谱打开此路线 ↗](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=ways&route=13) · [回到顶部](#研究路线)

</details>

<a name="r14"></a>
<details>
<summary><strong>14　论文预审与证据复算</strong></summary>

[Zotero](https://github.com/zotero/zotero) · [GROBID](https://github.com/grobidOrg/grobid) · [Crossref](https://www.crossref.org/) · [ZZY Paper Review](https://github.com/ethanzaiyu/zzy-paper-review-JCR-1) · [Quarto](https://github.com/quarto-dev/quarto-cli)

- **准备**　获准使用的论文、参考文献、原始数据和可公开的对照研究。
- **步骤**　拆分结论、引文和数据主张，逐句核实来源。独立重算主要结果，区分读过代码、运行原程序与汇总复算。
- **验收**　交付原文位置、依据、最低修改和验收条件。题录命中只证明记录存在，保密稿严禁擅自外发。

[在图谱打开此路线 ↗](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=ways&route=14) · [回到顶部](#研究路线)

</details>

<a name="r15"></a>
<details>
<summary><strong>15　发明专利交底与附图</strong></summary>

[WIPO PATENTSCOPE](https://patentscope.wipo.int/) · [Espacenet](https://www.epo.org/en/searching-for-patents/technical/espacenet) · [Patent Drafting Skills](https://github.com/Xuzhen-Li/patent-drafting-skills) · [build123d](https://github.com/build123d/build123d) · [Inkscape](https://gitlab.com/inkscape/inkscape) · [python-docx](https://github.com/python-openxml/python-docx)

- **准备**　技术问题、已公开对照、真实结构尺寸、验证记录与具有使用权的模板。
- **步骤**　先用公开术语核对专利族和权利要求。参数化绘制部件与装配，逐项对照技术效果和实施例依据。
- **验收**　核对图号、部件号、权利要求与实施例。缺失的实测项列为待验证，保留仿真条件与实测来源。

[在图谱打开此路线 ↗](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=ways&route=15) · [回到顶部](#研究路线)

</details>

<a name="r16"></a>
<details>
<summary><strong>16　本地科研知识库与交付</strong></summary>

[Docling](https://github.com/docling-project/docling) · [Qdrant](https://github.com/qdrant/qdrant) · [llama.cpp](https://github.com/ggml-org/llama.cpp) · [MLX LM](https://github.com/ml-explore/mlx-lm) · [FastAPI](https://github.com/fastapi/fastapi) · [Podman](https://github.com/podman-container-tools/podman)

- **准备**　授权技术报告、论文、规范版本、硬件清单和独立评测题。
- **步骤**　离线分块并保存页码与来源。Apple Silicon 可选 MLX LM，其他工作站按硬件选后端。接口与依赖隔离部署。
- **验收**　检查引用能否回到原页、旧版误用、未命中时的拒答、延迟和内存峰值。容器路线按操作系统选择。

[在图谱打开此路线 ↗](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=ways&route=16) · [回到顶部](#研究路线)

</details>

<a name="r17"></a>
<details>
<summary><strong>17　报警器选点与盲测</strong></summary>

[Hell Bridge 试验场](https://zenodo.org/records/14632942) · [钢纵梁桥静动载试验](https://zenodo.org/records/15497673) · [h5py](https://github.com/h5py/h5py) · [PySensors](https://github.com/dynamicslab/pysensors) · [ETH 模态布点工具](https://github.com/ETH-IBK-SMECH/Optimal-Sensor-Placement) · [瑞典钢桥监测](https://zenodo.org/records/8300495)

- **准备**　先明确是检测局部异常、追踪整体模态还是验证事件触发。准备桥型、支承、通道图、同步误差、独立事件标签、测点预算及可安装区。
- **步骤**　先按桥、日期或独立加载场次留出盲测集，再在训练集内选点。相同预算比较人工、均匀和算法布点，逐点模拟失效。用独立标注划分有效负例和不确定时间段。
- **验收**　分别报告重构误差、事件漏检数、每有效监测日的误报数、触发时差和失效后退化。没有独立事件时刻就不估提前量。受控损伤不能算作实际垮塌检出。

[在图谱打开此路线 ↗](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=ways&route=17) · [回到顶部](#研究路线)

</details>

<a name="r18"></a>
<details>
<summary><strong>18　多源采集与时间对齐</strong></summary>

[PyMeasure](https://github.com/pymeasure/pymeasure) · [pylsl](https://github.com/labstreaminglayer/pylsl) · [LabRecorder](https://github.com/labstreaminglayer/App-LabRecorder) · [pyxdf](https://github.com/xdf-modules/pyxdf) · [npTDMS](https://github.com/adamreeve/npTDMS) · [SciPy](https://github.com/scipy/scipy)

- **准备**　准备通道表、源时钟、触发接线图、量程、采样率、时区和公共脉冲记录。对 XDF 与 TDMS 分别使用对应读取器。
- **步骤**　保留原始时间戳，先查重复、缺口、乱序和饱和，再用共同事件估计各设备时间偏移及漂移。重采样前检查抗混叠滤波，另存处理参数和有效区间。
- **验收**　用未参与校正的同步脉冲复核残差，按通道给出偏差分布、丢样数和时钟重启记录。时间不确定度大于待比较时差时，不推断响应先后。

[在图谱打开此路线 ↗](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=ways&route=18) · [回到顶部](#研究路线)

</details>

<a name="r19"></a>
<details>
<summary><strong>19　多源检测与桥面脱层复核</strong></summary>

[SDNET2021](https://commons.und.edu/data/19/) · [冲击回波预处理数据](https://github.com/ehoxha91/impact_echo_datasets) · [CHARISMA](https://github.com/TFHRCFASTNDElab/CHARISMA) · [LTBP 现场研究规程](https://rosap.ntl.bts.gov/view/dot/35722) · [加铺层桥面板无损检测](https://rosap.ntl.bts.gov/view/dot/54794) · [桥面养护与检测方法选择](https://rosap.ntl.bts.gov/view/dot/79051)

- **准备**　准备桥面坐标系、检测网格、现场真值来源和修补范围，保留桥号、时间和测试方法。
- **步骤**　先统一红外图、雷达剖面和冲击回波测点的空间定位。留出整座桥，在其余桥上分别训练单模态和融合模型。对预处理数据按原桥号与位置查重。
- **验收**　逐桥给出混淆矩阵、不同深度的漏检和定位偏差。单列坐标对不齐与缺测区域。若加铺层与训练样本条件不同，另行验证。

[在图谱打开此路线 ↗](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=ways&route=19) · [回到顶部](#研究路线)

</details>

<a name="r20"></a>
<details>
<summary><strong>20　地震触发与事后研判记录</strong></summary>

[Galena Creek 监测系统](https://rosap.ntl.bts.gov/view/dot/64360) · [康涅狄格州桥梁长期监测](https://rosap.ntl.bts.gov/view/dot/28410) · [LTBP 现场研究规程](https://rosap.ntl.bts.gov/view/dot/35722) · [PEER NGA-West2](https://ngawest2.berkeley.edu/) · [OpenSeesPy](https://github.com/zhuminjie/OpenSeesPy) · [Camber](https://github.com/vukovicvl/camber)

- **准备**　准备构件和测轴映射、支座和基础资料、台站信息、触发日志与授权范围。公开报告仅用作系统设计参考。
- **步骤**　区分自由场地震输入、结构响应和平台事件。先通过独立记录检查时钟、量程和方向，用明确标注的仿真演练数据接入，再用已知事件复核报告。
- **验收**　报告本地触发、网关接收和平台显示的时间差，逐项说明数据质量、未覆盖测点和模型假设。自动报告供专业复核，不自动给出通行结论。

[在图谱打开此路线 ↗](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=ways&route=20) · [回到顶部](#研究路线)

</details>
