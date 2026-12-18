[返回图谱](../README.md#目录)　·　[在线筛选](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=all&group=quality)

# 传感器质量与异常

断点、跳变、漂移、环境扰动与剩余寿命　·　16 项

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

---

[← 布点与同步采集](placement.md)　·　[回目录](../README.md#目录)　·　[疲劳与结构耐久 →](fatigue.md)
