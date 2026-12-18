[返回图谱](../README.md#目录)　·　[在线筛选](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=all&group=bench)

# 巡检、管网与灾害数据

病害图像、点云与跨领域复现实例　·　13 项

| 资源与入口 | 科研用途与核查线索 |
| --- | --- |
| **[CODEBRIM](https://zenodo.org/records/2620293)**<br>数据与算例 | 混凝土桥梁多标签病害图像，训练前核对标注粒度与许可 |
| **[SegCODEBRIM](https://zenodo.org/records/10071534)**<br>数据与算例 | 源于 CODEBRIM 的裂缝分割标注，勿将两者当独立外测 |
| **[dacl10k Toolkit](https://github.com/phiyodr/dacl10k-toolkit)**<br>Python | 按上游说明取得桥检数据并复用标注与评估工具 |
| **[Bridge Crack Dataset](https://zenodo.org/records/17905739)**<br>数据与算例 | 桥梁裂缝图像。按原始来源分组，避免邻近裁片跨集合 |
| **[FIND 裂缝融合图像](https://zenodo.org/records/6383044)**<br>数据与算例 | 比较融合图像对裂缝识别的增益，核查原图与衍生图对应关系 |
| **[桥梁无人机激光点云](https://zenodo.org/records/18531104)**<br>数据与算例 | 航测点云。检查遮挡与密度对构件提取的影响 |
| **[桥梁合成三维点云](https://zenodo.org/records/18593422)**<br>数据与算例 | 合成数据。仅用于预训练或算法测试，单列真实点云上的结果 |
| **[BattLeDIM](https://zenodo.org/records/4017659)**<br>数据与算例 | 供水漏损仿真基准。比较泄漏定位偏差、误报与首次检出延迟 |
| **[BattLeDIM 评测程序](https://zenodo.org/records/6962143)**<br>数据与算例 | 固定版本的评测代码与数据生成器，检查与所选数据的对应关系 |
| **[SWMM 排水与入渗池模型](https://zenodo.org/records/19606749)**<br>数据与算例 | 模型文件。复核降雨、入渗边界和节点积水，勿作本地实测 |
| **[USGS 地震目录](https://earthquake.usgs.gov/earthquakes/search/)**<br>数据与算例 | 检索地震事件时间、位置与震级，注意目录不提供桥址实测响应 |
| **[PEER NGA-West2](https://ngawest2.berkeley.edu/)**<br>数据与算例 | 按场地和震源参数选强震记录，下载需遵守账户及使用条款 <br>条款另核 |
| **[Firemodels EXP](https://github.com/firemodels/exp)**<br>数据与算例 | 对照火灾试验测点和 FDS 模拟结果，检查仪器位置与时间对齐 <br>[许可](https://github.com/firemodels/exp/blob/master/LICENSE.md) |

---

[← 桥梁实测与结构基准](data.md)　·　[回目录](../README.md#目录)　·　[结构健康监测与模态 →](shm.md)
