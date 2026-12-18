[返回图谱](../README.md#目录)　·　[在线筛选](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=all&group=cloud)

# 摄影测量与点云

航测、实景重建、扫描配准与构件分割　·　16 项

| 资源与入口 | 科研用途与核查线索 |
| --- | --- |
| **[COLMAP](https://github.com/colmap/colmap)**<br>命令行 · 图形界面 | 重建多视图相机位姿与稠密点云，留独立控制点验收 <br>[许可](https://github.com/colmap/colmap/blob/main/LICENSE) · 功能对照 Metashape |
| **[PyCOLMAP](https://colmap.github.io/pycolmap/)**<br>Python | 批量读取重建模型并统计重投影残差和观测轨迹 |
| **[GLOMAP](https://github.com/colmap/glomap)**<br>命令行 | 复现全局运动恢复试验，对照 COLMAP 的全局重建流程。独立仓库已归档，现行功能请看 COLMAP。 <br>**已归档** · [许可](https://github.com/colmap/glomap/blob/main/LICENSE) |
| **[AliceVision](https://github.com/alicevision/AliceVision)**<br>命令行 | 调度相机求解、深度图和网格重建各阶段 <br>[许可](https://github.com/alicevision/AliceVision/blob/develop/COPYING.md) |
| **[Meshroom](https://github.com/alicevision/Meshroom)**<br>图形界面 · 命令行 | 图形化组织多视重建管线，固定每个节点的参数 <br>[许可](https://github.com/alicevision/Meshroom/blob/develop/COPYING.md) · 功能对照 Metashape |
| **[OpenMVG](https://github.com/openMVG/openMVG)**<br>命令行 | 实验特征匹配、几何验证和稀疏重建策略 <br>[许可](https://github.com/openMVG/openMVG/blob/develop/LICENSE) |
| **[OpenMVS](https://github.com/cdcseacave/openMVS)**<br>命令行 | 在已知相机位姿上稠密化点云，生成网格和纹理 <br>[许可](https://github.com/cdcseacave/openMVS/blob/develop/LICENSE) |
| **[OpenDroneMap](https://github.com/OpenDroneMap/ODM)**<br>命令行 | 生成航测正射影像、地表模型与点云，检查航线覆盖 <br>[许可](https://github.com/OpenDroneMap/ODM/blob/master/LICENSE) · 功能对照 Pix4D |
| **[WebODM](https://github.com/WebODM/WebODM)**<br>服务 / API · 图形界面 | 用网页管理航测批次、控制点和结果产品 <br>[许可](https://github.com/WebODM/WebODM/blob/master/LICENSE.md) · 功能对照 Pix4D |
| **[MicMac](https://github.com/micmacIGN/micmac)**<br>命令行 | 进行摄影测量空三和稠密匹配，复核像控点与坐标系 <br>[许可](https://github.com/micmacIGN/micmac/blob/master/LICENSE.md) |
| **[Open3D](https://github.com/isl-org/Open3D)**<br>Python | 多期扫描去噪与 ICP 配准，留稳定构件量化对齐误差 <br>[许可](https://github.com/isl-org/Open3D/blob/main/LICENSE) · [PyPI](https://pypi.org/project/open3d/) · 功能对照 Geomagic |
| **[PDAL](https://github.com/PDAL/PDAL)**<br>命令行 | 按区域裁切、筛选和转换大规模 LAS 或 LAZ 点云 <br>[许可](https://github.com/PDAL/PDAL/blob/master/LICENSE.txt) |
| **[laspy](https://github.com/laspy/laspy)**<br>Python | 按块读取激光点属性与坐标尺度，保留点分类码 <br>[许可](https://github.com/laspy/laspy/blob/master/LICENSE.txt) |
| **[PCL](https://github.com/PointCloudLibrary/pcl)**<br>开发库 | 开发实时点云滤波、几何分割与特征匹配 <br>[许可](https://github.com/PointCloudLibrary/pcl/blob/master/LICENSE.txt) |
| **[CloudCompare](https://github.com/CloudCompare/CloudCompare)**<br>图形界面 · 命令行 | 开展断面提取与多期点云距离对比，报告配准不确定性 <br>功能对照 Geomagic |
| **[PyntCloud](https://github.com/daavoo/pyntcloud)**<br>Python | 将小型点云按属性表分组，计算邻域与体素特征 <br>[许可](https://github.com/daavoo/pyntcloud/blob/main/LICENSE.md) |

---

[← 无人机巡检与无损检测](inspect.md)　·　[回目录](../README.md#目录)　·　[参数化 CAD 与工程制图 →](cad.md)
