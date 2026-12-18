[返回图谱](../README.md#目录)　·　[在线筛选](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=all&group=mesh)

# 网格与仿真后处理

几何离散、单元组与结果场交换　·　9 项

| 资源与入口 | 科研用途与核查线索 |
| --- | --- |
| **[Gmsh](https://gmsh.info/)**<br>Python · 命令行 · 图形界面 | 网格剖分并标记支座、荷载面和材料分组 <br>[PyPI](https://pypi.org/project/gmsh/) · 功能对照 HyperMesh |
| **[pygmsh](https://github.com/nschloe/pygmsh)**<br>Python | 按桥梁几何参数批量生成 Gmsh 几何与网格 <br>[许可](https://github.com/nschloe/pygmsh/blob/main/LICENSE.txt) |
| **[meshio](https://github.com/nschloe/meshio)**<br>Python · 命令行 | 转换网格格式，在往返测试中检查物理组、单元序与单位 <br>[许可](https://github.com/nschloe/meshio/blob/main/LICENSE.txt) · [PyPI](https://pypi.org/project/meshio/) |
| **[Netgen](https://github.com/NGSolve/netgen)**<br>Python · 图形界面 | 从实体几何生成四面体网格，向 NGSolve 传递区域边界 <br>[许可](https://github.com/NGSolve/netgen/blob/master/LICENSE) |
| **[TetGen](https://wias-berlin.de/software/tetgen/)**<br>命令行 | 从闭合表面生成四面体，核查标记与狭缝质量 <br>条款另核 |
| **[PyVista](https://github.com/pyvista/pyvista)**<br>Python | 绘制应力云图、切片与变形动画，标明放大倍数 <br>[许可](https://github.com/pyvista/pyvista/blob/main/LICENSE) · [PyPI](https://pypi.org/project/pyvista/) · 功能对照 Tecplot |
| **[ParaView](https://www.paraview.org/)**<br>Python · 图形界面 · 命令行 | 用 pvpython 批量导出大规模流场、温度和位移图 <br>功能对照 Tecplot / EnSight |
| **[VTK](https://vtk.org/)**<br>Python · 开发库 | 构建等值面、流线和三维剖切处理管线 |
| **[PyMeshLab](https://github.com/cnr-isti-vclab/PyMeshLab)**<br>Python | 批量清洗扫描表面网格，记录简化对裂纹细节的损失 <br>[许可](https://github.com/cnr-isti-vclab/PyMeshLab/blob/main/LICENSE) |

---

[← 有限元与多物理场](fem.md)　·　[回目录](../README.md#目录)　·　[风工程与流固耦合 →](wind.md)
