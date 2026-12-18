[返回图谱](../README.md#目录)　·　[在线筛选](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=all&group=fire)

# 隧道火灾与疏散

烟气、通风、能见度与人员通行　·　7 项

| 资源与入口 | 科研用途与核查线索 |
| --- | --- |
| **[FDS](https://github.com/firemodels/fds)**<br>命令行 | 组织隧道热释放率和通风工况，检查网格与测点定义 <br>[许可](https://github.com/firemodels/fds/blob/master/LICENSE.md) · 功能对照 PyroSim 求解环节 |
| **[Smokeview](https://github.com/firemodels/smv)**<br>图形界面 | 读取 FDS 切片、等值面和烟气动画，核对物理量和色标 <br>[许可](https://github.com/firemodels/smv/blob/master/LICENSE.md) |
| **[FDSReader](https://github.com/FireDynamics/fdsreader)**<br>Python | 从 FDS 输出抽取温度、能见度与探头时程，先查版本兼容。该版本要求 Python 3.10 或更高。对照已知几何与定点测值检查后处理，勿把软件修复视为模型验证。 <br>[许可](https://github.com/FireDynamics/fdsreader/blob/v1.14.0/LICENSE.LESSER) · [PyPI](https://pypi.org/project/fdsreader/) · 2026-12-18 更新 · [1.14.0](https://github.com/FireDynamics/fdsreader/pull/145) · [指南](https://pypi.org/project/fdsreader/1.14.0/) |
| **[CFAST](https://github.com/firemodels/cfast)**<br>命令行 | 以分区火灾模型筛选隔室工况，评估长隧道应用边界 <br>[许可](https://github.com/firemodels/cfast/blob/master/LICENSE.md) · [指南](https://www.nist.gov/services-resources/software/cfast) |
| **[JuPedSim](https://github.com/PedestrianDynamics/jupedsim)**<br>Python | 仿真人员轨迹和出口通行，比较瓶颈与可用路径 <br>[许可](https://github.com/PedestrianDynamics/jupedsim/blob/master/LICENSE) · 功能对照 Pathfinder 行人运动 |
| **[PedPy](https://github.com/PedestrianDynamics/PedPy)**<br>Python | 按统一测量区从轨迹计算人群速度、密度和流率 <br>[许可](https://github.com/PedestrianDynamics/PedPy/blob/main/LICENSE) |
| **[pyFDS-Evac](https://github.com/PedestrianDynamics/pyFDS-Evac)**<br>Python | 评估疏散计算与验证算例，核对人员轨迹和出口时间定义 <br>[许可](https://github.com/PedestrianDynamics/pyFDS-Evac/blob/main/LICENSE) |

---

[← 供排水与内涝](water.md)　·　[回目录](../README.md#目录)　·　[空间分析与遥感 →](gis.md)
