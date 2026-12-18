[返回图谱](../README.md#目录)　·　[在线筛选](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=all&group=inverse)

# 反演、降阶与优化

参数识别、科学机器学习与模型校准　·　24 项

| 资源与入口 | 科研用途与核查线索 |
| --- | --- |
| **[JAX](https://github.com/jax-ml/jax)**<br>Python | 对可微物理方程求导，比较自动微分与数值差分 <br>[许可](https://github.com/jax-ml/jax/blob/main/LICENSE) |
| **[PyTorch](https://github.com/pytorch/pytorch)**<br>Python | 训练病害识别和序列模型，按桥梁与时间分离数据 <br>[许可](https://github.com/pytorch/pytorch/blob/main/LICENSE) |
| **[TensorFlow](https://github.com/tensorflow/tensorflow)**<br>Python | 训练并转换边缘推理所需的神经网络 <br>[许可](https://github.com/tensorflow/tensorflow/blob/master/LICENSE) |
| **[PyTorch Geometric](https://github.com/pyg-team/pytorch_geometric)**<br>Python | 用桥梁拓扑或管网连接构建图学习任务，保留方向和边权 <br>[许可](https://github.com/pyg-team/pytorch_geometric/blob/master/LICENSE) |
| **[DeepXDE](https://github.com/lululxvi/deepxde)**<br>Python | 验证物理信息神经网络的方程残差、边界和观测误差 <br>[许可](https://github.com/lululxvi/deepxde/blob/master/LICENSE) |
| **[PhysicsNeMo](https://github.com/NVIDIA/physicsnemo)**<br>Python | 训练物理场代理模型，用独立工况检验外推误差 <br>[许可](https://github.com/NVIDIA/physicsnemo/blob/main/LICENSE.txt) |
| **[pyMOR](https://github.com/pymor/pymor)**<br>Python | 对重复求解的参数化方程构造降阶基底 <br>[许可](https://github.com/pymor/pymor/blob/main/LICENSE.txt) |
| **[PyDMD](https://github.com/PyDMD/PyDMD)**<br>Python | 从时空快照提取动态模态，对照试验频率和衰减率 <br>[许可](https://github.com/PyDMD/PyDMD/blob/master/LICENSE) · [PyPI](https://pypi.org/project/pydmd/) |
| **[EZyRB](https://github.com/mathLab/EZyRB)**<br>Python | 以高保真快照训练非侵入式降阶模型 <br>[许可](https://github.com/mathLab/EZyRB/blob/master/LICENSE.rst) |
| **[RBniCS](https://github.com/RBniCS/RBniCS)**<br>Python | 试验有限元投影降阶，注意与经典 FEniCS 环境的兼容性 <br>[许可](https://github.com/RBniCS/RBniCS/blob/master/COPYING) |
| **[SMT](https://github.com/SMTorg/smt)**<br>Python | 以有限元样本建立 Kriging 等代理，报告留出点误差 <br>[许可](https://github.com/SMTorg/smt/blob/master/LICENSE.txt) |
| **[GPyTorch](https://github.com/cornellius-gp/gpytorch)**<br>Python | 用高斯过程建模温度与响应关系，输出不确定性区间 <br>[许可](https://github.com/cornellius-gp/gpytorch/blob/main/LICENSE) |
| **[BoTorch](https://github.com/meta-pytorch/botorch)**<br>Python | 为高成本结构仿真挑选下一组试算参数 <br>[许可](https://github.com/meta-pytorch/botorch/blob/main/LICENSE) |
| **[pymoo](https://github.com/the-dual-space/pymoo)**<br>Python | 比较俘能效率、体积和应力约束的 Pareto 前沿 <br>[许可](https://github.com/the-dual-space/pymoo/blob/main/LICENSE) · [PyPI](https://pypi.org/project/pymoo/) · 功能对照 Isight 优化 |
| **[Optuna](https://github.com/optuna/optuna)**<br>Python | 管理超参数搜索、重复试验与提前终止，隔离最终测试集 <br>[许可](https://github.com/optuna/optuna/blob/master/LICENSE) · [PyPI](https://pypi.org/project/optuna/) |
| **[CVXPY](https://github.com/cvxpy/cvxpy)**<br>Python | 表达传感器权重和资源分配中的凸优化问题 <br>[许可](https://github.com/cvxpy/cvxpy/blob/master/LICENSE) · 功能对照 CVX |
| **[Pyomo](https://github.com/Pyomo/pyomo)**<br>Python | 建立巡检排程与整数优化模型，单独选择求解器 <br>[许可](https://github.com/Pyomo/pyomo/blob/main/LICENSE.md) |
| **[HiGHS](https://github.com/ERGO-Code/HiGHS)**<br>Python · 命令行 | 求解线性和混合整数规划，记录最优性间隙 <br>[许可](https://github.com/ERGO-Code/HiGHS/blob/master/LICENSE.txt) · 功能对照 Gurobi 部分模型 |
| **[CasADi](https://github.com/casadi/casadi)**<br>Python | 建立系统辨识和最优控制问题，检查离散化误差 <br>[许可](https://github.com/casadi/casadi/blob/main/LICENSE.txt) |
| **[OpenModelica](https://github.com/OpenModelica/OpenModelica)**<br>图形界面 · 命令行 | 组合机械、电气与热系统模型，检查功率平衡 <br>功能对照 Dymola / Simulink |
| **[PySINDy](https://github.com/dynamicslab/pysindy)**<br>Python | 从响应序列辨识稀疏动力学方程，用留出激励检查外推误差和微分噪声 <br>[许可](https://github.com/dynamicslab/pysindy/blob/main/LICENSE) · [PyPI](https://pypi.org/project/pysindy/) |
| **[emcee](https://github.com/dfm/emcee)**<br>Python | 用集合采样估计支座刚度、阻尼等参数的联合后验，检查链混合与参数相关性 <br>[许可](https://github.com/dfm/emcee/blob/main/LICENSE) · [PyPI](https://pypi.org/project/emcee/) |
| **[PINTS](https://github.com/pints-team/pints)**<br>Python | 把动力响应模型和测量误差模型分开，比较时序反演中不同噪声假设的影响 <br>[许可](https://github.com/pints-team/pints/blob/main/LICENSE.md) · [PyPI](https://pypi.org/project/pints/) |
| **[StructuralIdentifiability.jl](https://github.com/SciML/StructuralIdentifiability.jl)**<br>开发库 | 对简化常微分方程模型检查参数的结构可辨识性，再决定是否增加观测量。Julia 工具。理论可辨识性需与噪声、采样约束下的估计精度分开报告 <br>[许可](https://github.com/SciML/StructuralIdentifiability.jl/blob/master/LICENSE.md) |

---

[← 数值计算与统计](science.md)　·　[回目录](../README.md#目录)　·　[论文、专利与科研 Skills →](papers.md)
