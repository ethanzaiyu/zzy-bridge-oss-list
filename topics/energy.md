[返回图谱](../README.md#目录)　·　[在线筛选](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=all&group=energy)

# 压电俘能与低功耗硬件

机电耦合、整流储能、节点耗电与采集　·　12 项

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

---

[← 参数化 CAD 与工程制图](cad.md)　·　[回目录](../README.md#目录)　·　[BIM 与数字孪生 →](bim.md)
