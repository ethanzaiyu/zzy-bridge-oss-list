[返回图谱](../README.md#目录)　·　[在线筛选](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=all&group=gis)

# 空间分析与遥感

坐标、形变、道路与地下管线空间关联　·　15 项

| 资源与入口 | 科研用途与核查线索 |
| --- | --- |
| **[QGIS](https://github.com/qgis/QGIS)**<br>Python · 图形界面 | 叠加井点、管线、桥梁和事件，使用 PyQGIS 批量制图 <br>[许可](https://github.com/qgis/QGIS/blob/master/COPYING) · 功能对照 ArcGIS |
| **[GDAL](https://github.com/OSGeo/gdal)**<br>命令行 · Python | 转换栅格和矢量格式，统一裁切范围与空间参考 <br>[许可](https://gdal.org/en/stable/license.html) · 功能对照 ArcGIS 批处理 |
| **[GeoPandas](https://github.com/geopandas/geopandas)**<br>Python | 将桥梁、监测点与事件做空间连接，统计影响范围 <br>[许可](https://github.com/geopandas/geopandas/blob/main/LICENSE.txt) · [PyPI](https://pypi.org/project/geopandas/) |
| **[Shapely](https://github.com/shapely/shapely)**<br>Python | 检查管线相交、自交、邻近关系与二维几何合法性 <br>[许可](https://github.com/shapely/shapely/blob/main/LICENSE.txt) |
| **[Fiona](https://github.com/Toblerity/Fiona)**<br>Python | 按要素读写矢量文件，保留字段编码和坐标参考 <br>[许可](https://github.com/Toblerity/Fiona/blob/main/LICENSE.txt) |
| **[pyproj](https://github.com/pyproj4/pyproj)**<br>Python | 显式转换坐标轴顺序和参考系，保留原坐标 <br>[许可](https://github.com/pyproj4/pyproj/blob/main/LICENSE) · [PyPI](https://pypi.org/project/pyproj/) |
| **[Rasterio](https://github.com/rasterio/rasterio)**<br>Python | 按窗口抽取地面高程和淹没深度，识别无效值 <br>[许可](https://github.com/rasterio/rasterio/blob/main/LICENSE.txt) |
| **[PostGIS](https://github.com/postgis/postgis)**<br>服务 / API | 为空间资产建立索引，查询事件周边的桥梁、管线和道路 <br>[许可](https://github.com/postgis/postgis/blob/master/COPYING) |
| **[GRASS GIS](https://github.com/OSGeo/grass)**<br>命令行 · Python · 图形界面 | 开展栅格地形、水文和视域批处理 <br>[许可](https://github.com/OSGeo/grass/blob/main/COPYING) · 功能对照 ArcGIS Spatial Analyst |
| **[CesiumJS](https://github.com/CesiumGS/cesium)**<br>开发库 | 在三维地球上组织桥梁、地形、灾害和时间变化图层 <br>[许可](https://github.com/CesiumGS/cesium/blob/main/LICENSE.md) |
| **[MapLibre GL JS](https://github.com/maplibre/maplibre-gl-js)**<br>开发库 | 用矢量瓦片显示设施状态、道路事件和分区统计 <br>[许可](https://github.com/maplibre/maplibre-gl-js/blob/main/LICENSE.txt) |
| **[iTowns](https://github.com/iTowns/itowns)**<br>开发库 | 展示多源地理数据、三维城市模型和地形 <br>[许可](https://github.com/iTowns/itowns/blob/master/LICENSE.md) |
| **[MintPy](https://github.com/insarlab/MintPy)**<br>Python | 处理 InSAR 时间序列，区分视线向位移与竖向沉降 <br>[许可](https://github.com/insarlab/MintPy/blob/main/LICENSE) |
| **[ISCE2](https://github.com/isce-framework/isce2)**<br>Python · 命令行 | 处理雷达干涉影像，核对轨道、地形和相干性 <br>[许可](https://github.com/isce-framework/isce2/blob/main/LICENSE) |
| **[GeoServer](https://github.com/geoserver/geoserver)**<br>服务 / API | 发布 WMS 与 WFS 图层，为内网地图提供统一入口 <br>[许可](https://github.com/geoserver/geoserver/blob/main/LICENSE.md) |

---

[← 隧道火灾与疏散](fire.md)　·　[回目录](../README.md#目录)　·　[交通荷载与应急调度 →](traffic.md)
