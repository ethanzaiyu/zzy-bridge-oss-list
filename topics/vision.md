[返回图谱](../README.md#目录)　·　[在线筛选](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=all&group=vision)

# 双目视觉与位移测量

桥面挠度、索振、尺度标定与运动分离　·　13 项

| 资源与入口 | 科研用途与核查线索 |
| --- | --- |
| **[OpenCV](https://github.com/opencv/opencv)**<br>Python · 开发库 | 双目标定、立体校正与光流追踪，用固定点核查相机漂移 <br>[许可](https://github.com/opencv/opencv/blob/5.x/LICENSE) · [PyPI](https://pypi.org/project/opencv-python/) · 功能对照 MATLAB Computer Vision |
| **[OpenCorr](https://github.com/vincentjzy/OpenCorr)**<br>开发库 | 用二维或立体数字图像相关追踪散斑与全场位移 <br>[许可](https://github.com/vincentjzy/OpenCorr/blob/main/LICENSE) · 功能对照 VIC-3D |
| **[DICe](https://github.com/dicengine/dice)**<br>命令行 · 图形界面 | 从图像序列估计全场位移与应变，检查子区大小与刚体误差 <br>[许可](https://github.com/dicengine/dice/blob/master/LICENSE) · 功能对照 VIC-2D |
| **[muDIC](https://github.com/PolymerGuy/muDIC)**<br>Python | 用可控变形图像验证 DIC 位移误差和空间分辨率 <br>[许可](https://github.com/PolymerGuy/muDIC/blob/master/LICENSE) |
| **[py2DIC](https://github.com/Geod-Geom/py2DIC)**<br>Python · 图形界面 | 评估二维相关窗口与位移场，核对离面运动的影响 |
| **[pyIDI](https://github.com/ladisk/pyidi)**<br>Python | 从高速摄影测量亚像素振动，和同步加速度谱比较 <br>[许可](https://github.com/ladisk/pyidi/blob/master/LICENSE) |
| **[Kalibr](https://github.com/ethz-asl/kalibr)**<br>命令行 | 估计多相机与惯性单元的空间和时间标定参数 <br>[许可](https://github.com/ethz-asl/kalibr/blob/master/LICENSE) |
| **[AprilTag](https://github.com/AprilRobotics/apriltag)**<br>开发库 | 以人工标靶追踪参考点姿态，布设前评估远距可见性 <br>[许可](https://github.com/AprilRobotics/apriltag/blob/master/LICENSE.md) |
| **[ArUco 标记教程](https://docs.opencv.org/4.x/d5/dae/tutorial_aruco_detection.html)**<br>Python | 用 OpenCV 方形标记辅助定位和位姿核查 |
| **[RAFT](https://github.com/princeton-vl/RAFT)**<br>Python | 比较稠密光流与传统特征跟踪，像素运动须标定后转位移 <br>[许可](https://github.com/princeton-vl/RAFT/blob/master/LICENSE) |
| **[FFmpeg](https://ffmpeg.org/)**<br>命令行 | 保留视频时间戳和原始帧序，制作事故调查逐帧副本 <br>功能对照 Premiere 批处理 |
| **[PyAV](https://github.com/PyAV-Org/PyAV)**<br>Python | 按显示时间戳解码变帧率视频，建立多机位事件时间轴 <br>[许可](https://github.com/PyAV-Org/PyAV/blob/master/LICENSE.txt) |
| **[PySceneDetect](https://github.com/Breakthrough/PySceneDetect)**<br>Python · 命令行 | 定位剪辑切换点，避免把切镜误作结构突变 <br>[许可](https://github.com/Breakthrough/PySceneDetect/blob/main/LICENSE) |

---

[← 风工程与流固耦合](wind.md)　·　[回目录](../README.md#目录)　·　[无人机巡检与无损检测 →](inspect.md)
