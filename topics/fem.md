[返回图谱](../README.md#目录)　·　[在线筛选](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=all&group=fem)

# 有限元与多物理场

局部细节、接触、断裂与自定义偏微分方程　·　15 项

| 资源与入口 | 科研用途与核查线索 |
| --- | --- |
| **[CalculiX](https://www.calculix.de/)**<br>命令行 | 用实体单元检查支座接触、加劲肋和连接局部应力 <br>功能对照 Abaqus |
| **[Code_Aster](https://code-aster.org/)**<br>命令行 | 组织材料非线性、接触和热力耦合算例，对照试验边界 <br>功能对照 ANSYS / Abaqus |
| **[Elmer FEM](https://github.com/ElmerCSC/elmerfem)**<br>命令行 · 图形界面 | 用耦合场求解器分析热、弹性与电场响应 <br>[许可](https://github.com/ElmerCSC/elmerfem/blob/devel/LICENSE.md) · 功能对照 COMSOL |
| **[Kratos Multiphysics](https://github.com/KratosMultiphysics/Kratos)**<br>Python | 组合结构、接触和流体求解模块，构造自定义多物理问题 <br>功能对照 ANSYS |
| **[NGSolve](https://github.com/NGSolve/ngsolve)**<br>Python | 用弱式表达自定义结构和波动方程 <br>[许可](https://github.com/NGSolve/ngsolve/blob/master/LICENSE) · 功能对照 COMSOL |
| **[FEniCSx](https://github.com/FEniCS/dolfinx)**<br>Python | 用 DOLFINx 开发弱式求解器和损伤反演原型 <br>[许可](https://github.com/FEniCS/dolfinx/blob/main/COPYING) · 功能对照 COMSOL |
| **[MOOSE](https://github.com/idaholab/moose)**<br>命令行 | 用输入文件组合相场、热传导与固体力学模块 <br>[许可](https://github.com/idaholab/moose/blob/next/LICENSE) |
| **[MFEM](https://github.com/mfem/mfem)**<br>开发库 | 搭建高阶和并行有限元试验，比较网格与阶次误差 <br>[许可](https://github.com/mfem/mfem/blob/master/LICENSE) |
| **[PyMFEM](https://github.com/mfem/PyMFEM)**<br>Python | 在 Python 中调用 MFEM 的网格和有限元空间 <br>[许可](https://github.com/mfem/PyMFEM/blob/main/LICENSE) |
| **[FreeFEM](https://github.com/FreeFem/FreeFem-sources)**<br>命令行 | 用脚本快速验证弱式边界与多场耦合算例 <br>[许可](https://github.com/FreeFem/FreeFem-sources/blob/master/LICENSE.md) · 功能对照 COMSOL |
| **[SfePy](https://github.com/sfepy/sfepy)**<br>Python | 以压电弹性示例为起点核对材料矩阵、极化方向与电极边界 <br>[许可](https://github.com/sfepy/sfepy/blob/master/LICENSE) · 功能对照 COMSOL |
| **[GetFEM](https://github.com/getfem/getfem)**<br>Python | 组织多材料接触、摩擦约束和非线性方程组 <br>[许可](https://github.com/getfem/getfem/blob/master/COPYING) |
| **[Akantu](https://akantu.ch/)**<br>Python · 开发库 | 研究界面破坏、黏聚单元与裂纹扩展 |
| **[deal.II](https://github.com/dealii/dealii)**<br>开发库 | 开发自适应网格和分布式有限元研究程序 <br>[许可](https://github.com/dealii/dealii/blob/master/LICENSE.md) |
| **[JAX-FEM](https://github.com/deepmodeling/jax-fem)**<br>Python | 用自动微分求材料或刚度参数的灵敏度，先核对有限差分 <br>[许可](https://github.com/deepmodeling/jax-fem/blob/main/LICENSE) |

---

[← 桥梁结构与车桥耦合](bridge.md)　·　[回目录](../README.md#目录)　·　[网格与仿真后处理 →](mesh.md)
