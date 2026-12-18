[返回图谱](../README.md#目录)　·　[在线筛选](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=all&group=placement)

# 布点与同步采集

模态可观测性、稀疏重构、时钟校验、数据回放与格式转换　·　17 项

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
| **[Galena Creek 监测系统](https://rosap.ntl.bts.gov/view/dot/64360)**<br>网页资料 | 查阅在役桥梁地震监测、辅助传感与事件报告的实桥布设案例。报告含传感器布置与安装说明，未将其视为可下载的地震实测波形集 <br>[研究档案](../BRIDGES.md#galena) |

---

[← 结构健康监测与模态](shm.md)　·　[回目录](../README.md#目录)　·　[传感器质量与异常 →](quality.md)
