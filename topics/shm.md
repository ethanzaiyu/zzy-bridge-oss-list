[返回图谱](../README.md#目录)　·　[在线筛选](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=all&group=shm)

# 结构健康监测与模态

加速度、应变、拉索与桥梁振动识别　·　19 项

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

---

[← 巡检、管网与灾害数据](bench.md)　·　[回目录](../README.md#目录)　·　[布点与同步采集 →](placement.md)
