[返回图谱](../README.md#目录)　·　[在线筛选](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=all&group=traffic)

# 交通荷载与应急调度

车流、道路中断、灾时可达性与资源调配　·　9 项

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

---

[← 空间分析与遥感](gis.md)　·　[回目录](../README.md#目录)　·　[物联网、告警与设备管理 →](iot.md)
