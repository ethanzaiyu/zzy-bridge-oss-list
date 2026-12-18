[返回图谱](../README.md#目录)　·　[在线筛选](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=all&group=inspect)

# 无人机巡检与无损检测

裂缝、剥落、热像和地下探测　·　20 项

| 资源与入口 | 科研用途与核查线索 |
| --- | --- |
| **[scikit-image](https://github.com/scikit-image/scikit-image)**<br>Python | 对裂缝掩膜做骨架化和连通域分析，标定后估计宽度 <br>[许可](https://github.com/scikit-image/scikit-image/blob/main/LICENSE.txt) · [PyPI](https://pypi.org/project/scikit-image/) |
| **[Ultralytics YOLO](https://github.com/ultralytics/ultralytics)**<br>Python · 命令行 | 训练病害检测和分割基线，按桥和巡检批次拆分数据。部署时分别核查代码与权重。 <br>条款另核 · [许可](https://github.com/ultralytics/ultralytics/blob/main/LICENSE) |
| **[MMSegmentation](https://github.com/open-mmlab/mmsegmentation)**<br>Python | 在统一协议下比较桥面病害语义分割模型 <br>[许可](https://github.com/open-mmlab/mmsegmentation/blob/main/LICENSE) |
| **[segmentation-models-pytorch](https://github.com/qubvel-org/segmentation_models.pytorch)**<br>Python | 用 U-Net 等网络建立小样本裂缝分割对照 <br>[许可](https://github.com/qubvel-org/segmentation_models.pytorch/blob/main/LICENSE) |
| **[Segment Anything](https://github.com/facebookresearch/segment-anything)**<br>Python | 交互生成候选掩膜，保留专家修订记录与误分样本 <br>[许可](https://github.com/facebookresearch/segment-anything/blob/main/LICENSE) |
| **[SAM 2](https://github.com/facebookresearch/sam2)**<br>Python | 在巡检视频中传播提示掩膜，核查遮挡后的目标漂移 <br>[许可](https://github.com/facebookresearch/sam2/blob/main/LICENSE) |
| **[Albumentations](https://github.com/albumentations-team/albumentations)**<br>Python | 同步增强训练图像和标注，避免改变裂缝几何量测尺度。当前链接为归档仓库，升级前另核许可。 <br>**已归档** · [许可](https://github.com/albumentations-team/albumentations/blob/main/LICENSE) |
| **[CVAT](https://github.com/cvat-ai/cvat)**<br>服务 / API · 图形界面 | 管理检测框、分割和视频轨迹标注，组织双人复核 <br>[许可](https://github.com/cvat-ai/cvat/blob/develop/LICENSE) · 功能对照 Labelbox |
| **[Label Studio](https://github.com/HumanSignal/label-studio)**<br>服务 / API · 图形界面 | 统一图像、文本与时序事件标注，沉淀异常原因标签 <br>[许可](https://github.com/HumanSignal/label-studio/blob/develop/LICENSE) |
| **[FiftyOne](https://github.com/voxel51/fiftyone)**<br>Python · 图形界面 | 审查近重复图片、类别缺口和热点误检样本 <br>[许可](https://github.com/voxel51/fiftyone/blob/main/LICENSE) |
| **[Anomalib](https://github.com/open-edge-platform/anomalib)**<br>Python | 用正常外观样本建立异常热图，复核光照和锈迹干扰 <br>[许可](https://github.com/open-edge-platform/anomalib/blob/main/LICENSE) |
| **[FLIR Image Extractor](https://github.com/Nervengift/read_thermal.py)**<br>Python | 提取兼容热像中的辐射信息，核对发射率与反射温度 <br>[许可](https://github.com/Nervengift/read_thermal.py/blob/master/LICENSE) |
| **[gprMax](https://github.com/gprMax/gprMax)**<br>Python · 命令行 | 正演探地雷达回波，对比桥面板脱空、钢筋和介质变化 <br>[许可](https://github.com/gprMax/gprMax/blob/master/LICENSE) · 功能对照 GPR-SLICE 建模 |
| **[pyGIMLi](https://github.com/gimli-org/pyGIMLi)**<br>Python | 联合分析电阻率与地球物理剖面，评估地下空洞解释的非唯一性 <br>[许可](https://github.com/gimli-org/pyGIMLi/blob/main/LICENSE.md) |
| **[加铺层桥面板无损检测](https://rosap.ntl.bts.gov/view/dot/54794)**<br>网页资料 | 比较有加铺层的混凝土桥面板在实验室与现场条件下的检测方法适用性。FHWA-HRT-21-023 |
| **[无损检测与桥面板性能](https://rosap.ntl.bts.gov/view/dot/79833)**<br>网页资料 | 用加速试验中的多期检测结果考察病害指标与桥面板性能变化的对应关系。FHWA-HRT-25-029，试件研究须与实桥验证区分 |
| **[桥面养护与检测方法选择](https://rosap.ntl.bts.gov/view/dot/79051)**<br>网页资料 | 按桥面、铺装和劣化类型选择无损检测技术，梳理检测结果对养护判断的支持程度。FHWA-HRT-25-009 |
| **[SDNET2021](https://commons.und.edu/data/19/)**<br>数据与算例 | 五座在役桥面板的红外、探地雷达与冲击回波标注，用于跨桥脱层识别和多模态对照。保留桥号、空间分区与真值地图，避免同一位置的不同模态落入训练和测试两侧 <br>[研究档案](../BRIDGES.md#sdnet) |
| **[CHARISMA](https://github.com/TFHRCFASTNDElab/CHARISMA)**<br>Python | 查找桥面冲击回波、超声等无损检测示例，评估多源传感结果与基础设施模型的关联。各研究子项目的数据、脚本和依赖需分别核对 <br>[许可](https://github.com/TFHRCFASTNDElab/CHARISMA/blob/main/LICENSE) |
| **[冲击回波预处理数据](https://github.com/ehoxha91/impact_echo_datasets)**<br>数据与算例 | 比较 CCNY 未标注信号与 SDNET2021 预处理样本，检查裁剪和上采样对频谱的影响。CCNY 子集不带真值。不要把处理后的 SDNET2021 和原始样本当作独立外部验证集 <br>条款另核 |

---

[← 双目视觉与位移测量](vision.md)　·　[回目录](../README.md#目录)　·　[摄影测量与点云 →](cloud.md)
