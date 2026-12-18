[返回图谱](../README.md#目录)　·　[在线筛选](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=all&group=wind)

# 风工程与流固耦合

绕流、涡激响应、气动力与耦合迭代　·　9 项

| 资源与入口 | 科研用途与核查线索 |
| --- | --- |
| **[OpenFOAM](https://openfoam.org/)**<br>命令行 | 计算桥梁断面绕流和风压，做域尺寸与时间步检查 <br>功能对照 Fluent / STAR-CCM+ |
| **[SU2](https://github.com/su2code/SU2)**<br>命令行 | 计算外流场与气动形状灵敏度，复核阻力与升力系数 <br>[许可](https://github.com/su2code/SU2/blob/master/LICENSE.md) · 功能对照 Fluent |
| **[code_saturne](https://github.com/code-saturne/code_saturne)**<br>命令行 | 模拟复杂几何的湍流与热传递，对比局部通风方案 <br>[许可](https://github.com/code-saturne/code_saturne/blob/master/COPYING) · 功能对照 CFX |
| **[PyFR](https://github.com/PyFR/PyFR)**<br>命令行 | 用高阶离散研究非定常流动和旋涡结构 <br>[许可](https://github.com/PyFR/PyFR/blob/develop/LICENSE) |
| **[Nektar++](https://www.nektar.info/)**<br>命令行 | 以谱元法研究绕流稳定性和流动转捩 |
| **[Basilisk](https://basilisk.fr/)**<br>开发库 | 用自适应网格研究自由液面及波浪作用 |
| **[preCICE](https://github.com/precice/precice)**<br>Python · 开发库 | 在流体和结构网格间传递力与位移，检查界面守恒 <br>[许可](https://github.com/precice/precice/blob/develop/LICENSE) |
| **[OpenMDAO](https://github.com/OpenMDAO/OpenMDAO)**<br>Python | 联合调度气动、结构和成本子模型，做多学科优化 <br>[许可](https://github.com/OpenMDAO/OpenMDAO/blob/master/LICENSE.txt) |
| **[fluidfoam](https://github.com/fluiddyn/fluidfoam)**<br>Python | 读取 OpenFOAM 结果，提取测线和断面时程 <br>[许可](https://github.com/fluiddyn/fluidfoam/blob/master/LICENSE) |

---

[← 网格与仿真后处理](mesh.md)　·　[回目录](../README.md#目录)　·　[双目视觉与位移测量 →](vision.md)
