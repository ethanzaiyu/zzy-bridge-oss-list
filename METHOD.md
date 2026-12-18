# 收录、核查与复现

[在线图谱](https://ethanzaiyu.github.io/zzy-bridge-oss-list/) · [返回图谱](README.md) · [实战路线](ROUTES.md) · [原始目录](data/catalog.json) · [CSV](data/tools.csv)

## 交互版访问

所有者完成设置后，打开[在线图谱](https://ethanzaiyu.github.io/zzy-bridge-oss-list/)或带有专题参数的链接时，输入分享人单独提供的访问密码。无需注册账户。点顶部锁形按钮或刷新页面可重新上锁。收藏与显示偏好仍留在本机。共享设备上注意清理浏览记录和收藏。

访问密码只用于交互页面。公开仓库中的代码、清单、CSV、分类文档和历史版本仍可读取。不要用本项目存放保密资料。旧版本与已下载的副本不受新设置约束。

## 快速使用

- [首页](https://ethanzaiyu.github.io/zzy-bridge-oss-list/) 只显示常用方向与少量精选条目。点「自定义」可替换六个入口。按键盘上的 `/` 聚焦搜索框。
- [资源库](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=all) 支持搜索与组合筛选。窄屏默认每页 5 项紧凑列表，宽屏默认每页 10 项卡片。可切换「卡片 / 列表」，两种屏宽单独记住布局及每页数量。底部栏可直接跳页、调整数量，键盘左右键也能翻页。点名称访问上游，点详情查看许可与命令。
- 「导出」可选择全部匹配结果或本页。搜索词留在当前浏览器会话，分享链接不携带搜索词。
- [桥梁档案](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=bridges) 点击 A、B 选择记录，按桥型、测点或适用边界对照。点击「分享」可复制当前组合的链接。布点核查表可按组展开。
- [研究路线](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=ways) 可直接搜索任务或工具。点击路线查看步骤、收藏整组或复制任务。
- 收藏、最近打开的项目名称、首页方向和外观偏好保存在本机浏览器中。首页的最近记录可以清除。本地 HTML 和在线版的浏览器存储可能互不相通。
- 在 GitHub [目录](README.md#目录) 展开主题就能打开对应的独立清单。每个清单的资源名直接链接上游。交互版需要浏览器启用 JavaScript 和 Web Crypto。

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

## 增量收录

[最近更新](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=updates) 按核对日期从新到旧排列。点击「详情」可查看改动、版本、原始证据和许可。GitHub [收录记录](UPDATES.md) 只列最近 20 个有变化的条目，避免首页变成长表。资料日期以条目为准，单条更新不会刷新其他工具或实桥档案的核对日期。

### 筛选与复核

- 优先收录能解决具体研究问题、具备可追溯说明和复现入口的资源。核实官方名称、直接链接、许可原文、版本或数据记录号、用途和限制。许可不清、仅有宣传或链接无法定位的候选留待核查。
- 先查目录与上游迁移情况。仓库换名、镜像、包索引和重复推荐不重复建项。已有工具的重要改动更新原记录。具有独立说明和输入输出的技能可与合集分别列出，链接直达对应文件。
- 软件、数据、权重和外部服务各自核对授权。区分实验室数据、实桥数据与仿真，技能和连接器注明网络、读写权限及依赖。只提交适合公开的元数据，禁止加入内部资料、凭据、检索报告原文或可执行片段。

### 维护约定

维护者通过 `main` 分支的 `data/radar.json` 提交单批公开变更。文件仅保留最新批次，全量目录保留在 [catalog.json](data/catalog.json)。历史批次和变更可查 Git 记录。无实质变化时无需写文件。仅修改该输入文件会触发[发布检查](https://github.com/ethanzaiyu/zzy-bridge-oss-list/actions/workflows/atlas-radar.yml)。

| 字段 | 含义 |
| --- | --- |
| `date`、`items` | 本次核对日期 YYYY-MM-DD 和条目数组 |
| `op`、`name`、`url` | `add` 或 `update`，名称与上游 HTTPS 直链，更新时沿用原名称和地址 |
| `version`、`source`、`why` | 可核对的版本、提交或记录号，证据直链与收录理由 |
| `fields` | 新项需包含 `group kind mode use check license terms`。可加 `alias guide note compare special`。更新仅填变化字段，保留原分类与核查方式 |

`check` 沿用「仓库」「页面」「索引」。`group`、`mode` 和 `kind` 沿用现有目录。自动批次仅允许无查询串的公开 HTTPS 地址，不改变原分类、不下架资源、不写入安装命令。

本地可在仓库根目录预检批次，需要 Python 3.9+ 与 Node.js 18+。

```bash
python3 -B scripts/test-radar.py
python3 -B scripts/radar.py --input data/radar.json
```

预检在临时目录生成并测试，默认不改文件。使用 `--apply` 可应用已通过测试的批次。自动流程仅运行本仓库的校验和构建脚本，不安装、执行或加载收录的软件和技能。来源与科研价值在提交前核实，程序只检查结构、字段、日期、重复项及产物一致性。

发布时同时快进主分支与网页分支。若输入冲突、工作区不同步或测试失败，则不推送生成物。若分支已同步但网站尚未更新，先核实 Pages 构建和线上文件，再重试部署，无需重复添加资源。

## 维护目录

在仓库根目录使用 Python 3.9+ 和 Node.js 18+ 重建。无需安装第三方包。

```bash
python3 scripts/build.py
python3 scripts/check.py
```

编辑 [catalog.json](data/catalog.json) 中的资源、方向、优先试用、路线、档案与布点表字段，网页由 [模板](assets/template.html)、[样式表](assets/theme.css) 和 [交互脚本](assets/app.js) 生成。方向分册、路线和档案由构建程序同步生成。检查主链接、分组、路线引用、包名、目录锚点和导出文件。不要在未重查来源时刷新核对日期。静态测试不发起外部请求。可运行 `node scripts/test-ui.cjs` 额外测试分页、筛选和对比。打开 [窄屏预览](https://ethanzaiyu.github.io/zzy-bridge-oss-list/scripts/layout.html) 可检查不同宽度下的布局。

在线版从 `gh-pages` 分支根目录发布。更新主分支内容后，将审核过的网页同步到发布分支，并在 Actions 检查部署结果。个人工作材料不要同步到这些公开分支。

使用 [index.html](index.html) 时先下载，再用浏览器打开。交互版使用本地存储保存收藏，清除浏览器数据可能清空选择。导出的 CSV 可用于留存。一些文件预览器不执行 JavaScript，仍可用 GitHub 目录访问全部资源。

### 设置或更换访问密码

1. 仓库所有者打开[密码设置页](https://ethanzaiyu.github.io/zzy-bridge-oss-list/setup.html?v=2)，输入两次新密码，点「生成加密配置」。任意非空的单行密码都可以使用，页面不设长度上限，首尾空格会保留。短密码容易被猜到，建议使用独立的长密码。
2. 点「前往 GitHub 保存」，用仓库所有者账号检查目标文件为 `data/atlas-access.json`，内容应为含 `public` 和 `lock` 的 JSON。如果编辑框为空，从设置页复制**加密配置**粘贴。切勿提交密码原文。
3. 单独提交该文件到 `main`，在[发布记录](https://github.com/ethanzaiyu/zzy-bridge-oss-list/actions/workflows/atlas-access.yml)核对结果。也可以将下载的配置交给可信维护者代为发布。发布程序校验配置、更新两个分支并在成功时移除临时输入文件。若上次发布失败且临时文件仍存在，编辑该文件并重新提交。
4. 刷新[在线图谱](https://ethanzaiyu.github.io/zzy-bridge-oss-list/)，使用新密码确认能打开。遗忘密码可重新设置，无法找回旧密码。

设置页不收集密码。只有仓库所有者将配置提交到主分支才会触发自动更换。等待初次设置时，入口只显示提示。后续更新自动沿用当前配置。代码和源数据公开，可以自行重建图谱。此机制限制已发布交互页面的使用，无法阻止自行重建，也无法撤回旧页面、历史版本或缓存副本。

#### 本地维护

构建使用公开密钥封装每次生成的页面，每次独立生成内容密钥与随机数。浏览器在本机由密码派生解锁密钥，解开受保护的私钥和页面。发布环境不需要读取密码。密码强度会影响离线猜测的难度，请使用独立且足够长的随机密码。

维护者可以在可信的本地 Bash 终端中执行以下命令。不要使用其他账户的密码。更换时重新生成整对密钥，核对并提交生成的锁文件、网页和预览文件。新密码须另行告知读者。原有静态副本仍可用原密码打开。

```bash
set -o pipefail
IFS= read -r -s -p '新访问密码 ' atlas_phrase
printf '\n'
printf '%s' "$atlas_phrase" | node scripts/lock.cjs init && python3 -B scripts/build.py && python3 -B scripts/check.py && node scripts/test-ui.cjs
unset atlas_phrase
```

请将相同构建结果同步到两个分支，避免对两个分支分别执行加密构建。自动更新会沿用当前密钥。密码、明文网页和未加密的私钥均不得提交。
