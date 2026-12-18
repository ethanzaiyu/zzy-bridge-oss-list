[返回图谱](../README.md#目录)　·　[在线筛选](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=all&group=bridge)

# 桥梁结构与车桥耦合

截面、桥面梁格、移动荷载与动力响应　·　17 项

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

---

[← 疲劳与结构耐久](fatigue.md)　·　[回目录](../README.md#目录)　·　[有限元与多物理场 →](fem.md)
