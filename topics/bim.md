[返回图谱](../README.md#目录)　·　[在线筛选](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=all&group=bim)

# BIM 与数字孪生

构件编码、IFC 质检、状态映射及三维交互　·　19 项

| 资源与入口 | 科研用途与核查线索 |
| --- | --- |
| **[IfcOpenShell](https://github.com/IfcOpenShell/IfcOpenShell)**<br>Python | 读取桥梁 IFC 构件、几何和属性，建立构件与传感器关联 <br>[许可](https://github.com/IfcOpenShell/IfcOpenShell/blob/v0.9.0/COPYING) · [指南](https://docs.ifcopenshell.org/) |
| **[IfcConvert](https://docs.ifcopenshell.org/ifcconvert.html)**<br>命令行 | 将 IFC 批量转换到轻量几何格式，核对单位和坐标 |
| **[IfcTester](https://docs.ifcopenshell.org/ifctester.html)**<br>Python · 命令行 | 用 IDS 核查构件编码、必填属性和交付要求 |
| **[IfcCSV](https://docs.ifcopenshell.org/ifccsv.html)**<br>Python · 命令行 | 导出 IFC 属性表，在副本上测试批量回填 |
| **[IfcClash](https://docs.ifcopenshell.org/ifcclash.html)**<br>Python · 命令行 | 对指定构件组做碰撞检查，复核容差和净空 |
| **[Bonsai](https://bonsaibim.org/)**<br>图形界面 | 在 Blender 中编辑原生 IFC，检查构件层级与属性 <br>功能对照 Revit |
| **[Speckle](https://github.com/specklesystems/speckle-server)**<br>服务 / API | 组织跨应用模型交换和版本协作，保留对象映射 <br>[许可](https://github.com/specklesystems/speckle-server/blob/main/LICENSE) |
| **[web-ifc](https://github.com/ThatOpen/engine_web-ifc)**<br>开发库 | 在浏览器中读取 IFC 几何与属性 <br>[许可](https://github.com/ThatOpen/engine_web-ifc/blob/main/LICENSE.md) |
| **[That Open Components](https://github.com/ThatOpen/engine_components)**<br>开发库 | 组合构件选择、剖切和属性查询等 BIM 浏览功能 <br>[许可](https://github.com/ThatOpen/engine_components/blob/main/LICENSE.md) |
| **[xeokit SDK](https://github.com/xeokit/xeokit-sdk)**<br>开发库 | 构建网页轻量化 BIM 模型浏览与批注，交付前核对授权 <br>条款另核 · [许可](https://github.com/xeokit/xeokit-sdk/blob/master/LICENSE) |
| **[BIMserver](https://github.com/opensourceBIM/BIMserver)**<br>服务 / API | 管理 IFC 模型版本和服务端查询 <br>[许可](https://github.com/opensourceBIM/BIMserver/blob/master/LICENSE) |
| **[Eclipse Ditto](https://github.com/eclipse-ditto/ditto)**<br>服务 / API | 用数字孪生状态映射设备属性、最新值和控制接口 <br>[许可](https://github.com/eclipse-ditto/ditto/blob/main/LICENSE) · 功能对照 Azure Digital Twins |
| **[Eclipse Hono](https://github.com/eclipse-hono/hono)**<br>服务 / API | 通过协议适配接入设备并向后端传递遥测 <br>[许可](https://github.com/eclipse-hono/hono/blob/master/LICENSE) |
| **[OpenTwins](https://github.com/ertis-research/opentwins)**<br>服务 / API | 参考设备孪生与仿真服务的集成结构，核对所依赖组件版本 <br>[许可](https://github.com/ertis-research/opentwins/blob/main/LICENSE) |
| **[iTwin.js](https://github.com/iTwin/itwinjs-core)**<br>开发库 | 开发工程模型查看与交互，区分 SDK 代码和云服务条款 <br>条款另核 · [许可](https://github.com/iTwin/itwinjs-core/blob/master/LICENSE.md) |
| **[Orion-LD](https://github.com/FIWARE/context.Orion-LD)**<br>服务 / API | 用 NGSI-LD 管理桥梁、道路、传感器和事件的上下文关系 <br>[许可](https://github.com/FIWARE/context.Orion-LD/blob/develop/LICENSE) |
| **[Three.js](https://github.com/mrdoob/three.js)**<br>开发库 | 开发浏览器三维构件交互与传感器状态叠加 <br>[许可](https://github.com/mrdoob/three.js/blob/dev/LICENSE) |
| **[Potree](https://github.com/potree/potree)**<br>开发库 | 分层加载大规模实景点云，支持现场断面与距离查看 <br>[许可](https://github.com/potree/potree/blob/develop/LICENSE) |
| **[OpenUSD](https://github.com/PixarAnimationStudios/OpenUSD)**<br>Python · 开发库 | 以分层场景组合桥体、设备和事件动画，保留坐标变换 <br>[许可](https://github.com/PixarAnimationStudios/OpenUSD/blob/dev/LICENSE.txt) |

---

[← 压电俘能与低功耗硬件](energy.md)　·　[回目录](../README.md#目录)　·　[地震、岩土与区域韧性 →](quake.md)
