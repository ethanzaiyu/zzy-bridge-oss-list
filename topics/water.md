[返回图谱](../README.md#目录)　·　[在线筛选](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=all&group=water)

# 供排水与内涝

管网拓扑、水力工况、漏损与积水演算　·　17 项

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

---

[← 地震、岩土与区域韧性](quake.md)　·　[回目录](../README.md#目录)　·　[隧道火灾与疏散 →](fire.md)
