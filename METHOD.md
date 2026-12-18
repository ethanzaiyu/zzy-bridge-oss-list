# 收录、核查与复现

[在线图谱](https://ethanzaiyu.github.io/zzy-bridge-oss-list/) · [返回图谱](README.md) · [实战路线](ROUTES.md) · [原始目录](data/catalog.json) · [CSV](data/tools.csv)

## 快速使用

- [首页](https://ethanzaiyu.github.io/zzy-bridge-oss-list/) 只显示常用方向与少量精选条目。点「自定义」可替换六个入口。按键盘上的 `/` 聚焦搜索框。
- [资源库](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=all) 支持搜索与组合筛选。窄屏默认每页 5 项紧凑列表，宽屏默认每页 10 项卡片。可切换「卡片 / 列表」，两种屏宽单独记住布局及每页数量。底部栏可直接跳页、调整数量，键盘左右键也能翻页。点名称访问上游，点详情查看许可与命令。
- 「导出」可选择全部匹配结果或本页。搜索词留在当前浏览器会话，分享链接不携带搜索词。
- [桥梁档案](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=bridges) 点击 A、B 选择记录，按桥型、测点或适用边界对照。点击「分享」可复制当前组合的链接。布点核查表可按组展开。
- [研究路线](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=ways) 可直接搜索任务或工具。点击路线查看步骤、收藏整组或复制任务。
- 收藏、最近打开的项目名称、首页方向和外观偏好保存在本机浏览器中。首页的最近记录可以清除。本地 HTML 和在线版的浏览器存储可能互不相通。
- 在 GitHub [目录](README.md#目录) 展开主题就能打开对应的独立清单。每个清单的资源名直接链接上游。未启用 JavaScript 时，下载的 HTML 仍能按方向折叠浏览。

## 怎样看一项资源

目录围绕桥梁科研工作中的具体问题选用软件。优先列出能在本地运行、具有 Python 或命令行入口、提供样例或能检查输入输出的项目。另列必须交互使用的桌面工具、以服务运行的系统、研究代码、技能、实验资料和检索平台。一个软件与可独立使用的组件或示例可分别收录，跨场景重复使用只保留一个主条目。

- **Python**　Python 包、脚本或应用内 Python 接口。部分需要先安装原生求解器或特定环境。
- **命令行**　命令行程序、文本算例或批处理。库需要调用方编写代码，图形界面不默认支持无头模式。
- **服务与 API**　需运行本地服务或调用上游接口。先确认网络、账号、收费和数据处理边界。
- **Skills 与 MCP**　先检查指令、执行权限、工具调用、联网和文件访问范围。公开可读的示例不自动具备任意使用权限。
- **商业软件对照**　只比较条目指明的能力。替换前要复算已知算例并核对接口、单位、文件交换损失与适用规范。安装包名仅是试用线索。
- **网页资料**　实验规程和技术说明，只提供阅读入口。

## 链接与许可

- **仓库**　按 GitHub 当前返回的公开仓库名和归档字段核对。遇到迁移使用新地址。部分官方项目提供 GitHub 镜像。归档项目保留作历史复现，不作为默认新部署选择。
- **页面**　访问项目站、文档页或包索引并核对返回内容或页面标识。页面可能要求 JavaScript 或登录。此检查不包括软件安装和文件下载。
- **索引**　按发布机构页面的公开检索结果比对标题、记录号与 URL，未逐页实开。交互版在卡片上单列。数据可能有新版、访问流程或署名要求。
- **许可**　优先链接项目的许可文件或官方说明。标签由许可文件开头、仓库信息或项目说明整理，只作查找线索。多个组件、数据、模型权重、服务、插件及历史版本可能适用不同条款。归档、公开、免费和允许再分发应分别核对。
- **待核**　没有取得足以确定许可的资料，不能据此推断作者未提供许可。本文不提供法律意见和工程认证。

### 需要额外留意的入口

| 项目 | 阅读位置 |
| --- | --- |
| OpenSees / OpenSeesPy | [OpenSees 条款](https://opensees.github.io/OpenSeesDocumentation/developer/license.html) · [Python 文档](https://openseespydoc.readthedocs.io/en/latest/) |
| ThingsBoard | [按具体版本核对用途、部署和规模](https://github.com/thingsboard/thingsboard/blob/master/LICENSE) |
| TimescaleDB | [分组件条款](https://github.com/timescale/timescaledb/blob/main/LICENSE) |
| Open WebUI | [项目许可与品牌说明](https://docs.openwebui.com/license/) |
| MinerU | [附加条款](https://github.com/opendatalab/MinerU/blob/master/LICENSE.md) |
| 科研 Skills | 原 [OpenAI Skills](https://github.com/openai/skills) 的说明已指向 [OpenAI Plugins](https://github.com/openai/plugins)。安装前逐项核查。 |

## 桥梁档案如何使用

[在线对比](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=bridges) · [档案与来源](BRIDGES.md) · [档案 CSV](data/bridges.csv) · [布点核查表](data/field-template.csv)

档案按数据记录计数，与桥梁座数、事故数、传感器数量均不同。Galena Creek 收录的是系统设计报告，SDNET2021 为多座桥的现场检测资料。每份档案的结构、工况、测点与采样信息依据主记录和补充文献整理，研究建议与适用限制由编者归纳。未对所有原始文件解包复算。使用前核对版本、通道对应及使用条款。Z24 要求登记且对用途和转交有限制。

使用空白表时，一次记录标明一个证据类型。多通道时复制通道区，按构件和测轴填写。未知值写“待核”，不适用项写明理由。用独立现场证据界定事件，区分数据缺失、有效负例和真实异常。按完整事件或桥梁分组，不能把相邻窗口随机划到训练和测试两侧。保存本地触发时间和平台收到时间，分开报告算法延迟与通信延迟。

### 现场规程定位

[LTBP 2016 年第 1 版馆藏记录](https://rosap.ntl.bts.gov/view/dot/35722) 收录为一个入口。[三个章节的页码和编号](BRIDGES.md#布点核查表) 供查阅构件编号、局部坐标和冲击回波方法。页码按 PDF 文件顺序计算。

## 建议的最小试用记录

| 核查维度 | 最少保留的证据 |
| --- | --- |
| 运行环境 | 上游链接、提交或发行版本、日期、系统、硬件和依赖锁文件 |
| 数据来源 | 授权范围、字段、量纲、坐标系、采样时钟和校验值 |
| 基准算例 | 手算、解析解、公开试验或对照程序，预先写下容差 |
| 运行与结果 | 命令、日志、求解警告、误差、失败样例和运行耗时 |
| 适用边界 | 已验证工况与未测部分，区分真实观测、受控试验、仿真和合成样本 |

先在独立环境试用。对采集记录保留原始数据和修订标志。不得向公开仓库提交私稿、敏感点位、设备凭证、受限图纸或调查资料。研究工具给出的工况对比须由专业人员复核后方可用于工程决策。

## 维护目录

在仓库根目录使用 Python 3.9 或更高版本，无需第三方依赖即可重建。

```bash
python3 scripts/build.py
python3 scripts/check.py
```

编辑 [catalog.json](data/catalog.json) 中的资源、方向、优先试用、路线、档案与布点表字段，网页由 [模板](assets/template.html)、[样式表](assets/theme.css) 和 [交互脚本](assets/app.js) 生成。方向分册、路线和档案由构建程序同步生成。检查主链接、分组、路线引用、包名、目录锚点和导出文件。不要在未重查来源时刷新核对日期。静态测试不发起外部请求。有 Node.js 18 或更高版本时，可运行 `node scripts/test-ui.cjs` 额外测试分页、筛选和对比。打开 [窄屏预览](https://ethanzaiyu.github.io/zzy-bridge-oss-list/scripts/layout.html) 可检查不同宽度下的布局。

在线版从 `gh-pages` 分支根目录发布。更新主分支内容后，将审核过的网页同步到发布分支，并在 Actions 检查部署结果。个人工作材料不要同步到这些公开分支。

使用 [index.html](index.html) 时先下载，再用浏览器打开。交互版使用本地存储保存收藏，清除浏览器数据可能清空选择。导出的 CSV 可用于留存。一些文件预览器不执行 JavaScript，仍可用 GitHub 目录访问全部资源。
