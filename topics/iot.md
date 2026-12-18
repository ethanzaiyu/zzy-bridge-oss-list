[返回图谱](../README.md#目录)　·　[在线筛选](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=all&group=iot)

# 物联网、告警与设备管理

从边缘协议到时序存储、回放和看板　·　18 项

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

---

[← 交通荷载与应急调度](traffic.md)　·　[回目录](../README.md#目录)　·　[数值计算与统计 →](science.md)
