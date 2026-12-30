# AxureKit AI

AI 驱动的 Axure 原型生成工具。将业务需求转化为可编辑的 Axure RP 11 原型文件（.rp）。

AxureKit AI V0.7.3 · B 级交互

产品设计与应用验证　**陈广军eric**　[技术署名与第三方许可](兼容与署名.md)

## 按场景打开手册

[场景目录](00-AxureKit%20AI%20使用手册.html)　·　[首次使用](操作手册/场景/01-首次使用.html)　·　[新建项目](操作手册/场景/02-新建正式项目.html)　·　[过程修改](操作手册/场景/03-过程修改.html)　·　[生成原型与验收](操作手册/场景/04-生成原型与验收.html)　·　[问题排查](操作手册/场景/05-问题排查.html)　·　[独立练习](操作手册/场景/06-工资预警练习.html)

发布版本 V0.7.3，使用手册与项目技能同版。原型库与编译工具沿用 V0.4.4。每份场景 HTML 内置本场景提示词，双击即可使用。建议保留完整目录，使用同一浏览器标签页，并在切换业务项目时先重置参数。网页只生成提示词，不会创建项目、运行命令或改动资产。使用配套 TXT 时，请替换【占位符】并核对示例参数。

正式包不含模拟资料。工资预警练习请向培训组织者领取三份 V1.1 文档，P03 后原样复制到练习项目 input/。可选配套截图，不需要真实业务数据。

**视觉优先级**　客户视觉优先，无可用客户视觉时采用中智标准。仅采纳本项目 input/ 中可读取的客户规范、客户截图或用户明确指定的视觉资料，规范优先。文件缺失或不可读时说明缺项，不在其他目录找同名替代图。未覆盖部分及无客户视觉时，按 design.md 和 library/tokens.json 的 consulting 主题执行。统一核对导航、布局、配色、字体、间距、表格、表单、按钮、弹窗和状态样式。已确认的旧项目续做时保留原视觉。

首次使用只做 P01 环境检查。环境未变，新项目从 P03 开始，原项目换人或换对话用 P03-B 只读接续。P04 规划后核对清单并发送 P04-C。新建项目发送一次 P05，连续制作全部已确认页面。制作中断时用 P03-B 核实进度，范围未变且已确认时直接用「过程修改」中的 P05 补齐。评审意见明确时，直接使用同页的 P06。P07 生成完整的 .rp 原型文件，P08 生成验收清单。验收通过后按需留存交付副本。仅排障时用 P09。后文和样板网页中的简短指令仅作示例，团队正式操作优先使用相应场景手册。

## Windows 与 macOS 首次检查

在 Codex 创建本地项目，或在 WorkBuddy 创建本地分组。**请先完整解压 ZIP**，把解压后的 AxureKit AI 文件夹整体放入对应的项目或分组目录，保留 .agents 和 .codebuddy 等隐藏文件夹。在该项目或分组中新建对话，复制并发送 [首次使用](操作手册/场景/01-首次使用.html) 中的 P01。Mac 也可参照 [Mac 首次测试](Mac%20首次测试.txt)。

以下命令供手动检查时参考，均在解压后的资产包根目录执行。

- Windows 在根目录执行 `python -B -X utf8 check_env.py`，如使用 Python 启动器，可改用 `py -3`。
- Mac 在根目录执行 `python3 -B -X utf8 check_env.py`。后文所有命令开头的 `python` 统一替换为 `python3` 或本次检查通过的 Python 解释器路径。不要运行 Windows 的 .cmd 文件。
- 环境检查不安装软件。需补充依赖时请先确认，建议在项目虚拟环境中安装，并用同一个解释器检查和构建。若环境就绪但 P07 生成失败，可用 P09 排查，必要时由 AI 对照标准样板。检查不代表 Axure 已激活或完成交互验收。
- Mac 会依次检查系统及用户“应用程序”目录内的 Axure RP 11.app。自定义安装时，AXURE_APP_RP11 应指向 .app 本身。Windows 应指向含 DefaultSettings 的安装目录。若设置了 AXURE_INSTALL_ROOT_RP11，该值直接指定 DefaultSettings，优先于自动查找。
- Mac 维护者用 `python3 -X utf8 share.py` 生成分享包，文件出现在本目录的上一级。


解压后双击 [index.html](index.html) 即可离线操作，不需要部署服务。选择“查看预警详情 → 进入办理页”，填写异常原因与措施，尝试退回、补充、复核、取消和确认办结。也可以在“预算监测”查询 YJ-2026-1128。左上方切到页面模板、组件库或设计规范，右上方可切换主题和直达示例页。直达复核和办结页会装入演示数据。

## 快速入口

- [源稿兼容与许可说明](兼容与署名.md) 介绍新版文件头、旧版项目及向原版工具提供源稿副本的方法。

- [业务定义稿示例与来源说明](业务原型定义示例/说明.md) 可用中文字段生成两页工资监管原型，保留上游许可和内部设计的界限。

- [直接打开看板与驾驶舱](看板与驾驶舱.html) 可切换七种视图。查看 [模板选择与复用指南](看板使用指南.md)，其中含模板编号、指标口径和项目指令。

- [AxureKit AI 使用指南](使用指南.md) 解释业务原型稿和项目目录，说明从资料准备到验收的步骤。
- [十二类组件覆盖清单](组件覆盖清单.md) 对照组件名称、体验路径和限制。
- [组件库示意图](gallery/navigation.png) 先看样式再看代码。网页支持搜索和跳转到业务示例。
- [页面索引](library/templates.json) 与 [组件索引](library/catalog.json) 供 AI 选择模板。

## 本包有哪些资产

- [业务研究](research.md) 说明哪些来自公开案例，哪些属于演示假设。
- [设计规范](design.md) 与 [主题参数](library/tokens.json) 默认参考中智咨询官网。实际客户项目优先使用客户确认的要求。
- [组件目录](library/catalog.json) 共 12 类、76 个样式示例，来自 72 个不同的生成方法。源代码在 library/。
- [默认业务原型稿](workbench/source.rp1) 包含 43 个页面与状态，覆盖监管、人事、绩效、项目、风险、批量导入和授权。[总览图](workbench/pages.png) 是初始变量的编译效果，流程结果以实际操作为准。alternative/ 保留可选集团蓝版本。
- [验收矩阵](workbench/matrix.md) 和 [离线报告](workbench/report.md) 对应 63 条用例。两套主题均经过严格编译、参考模型验证，并在 Chrome 本地预览逐条执行。网页为同源组件生成的演示，未连接业务后台，也不会保存真实数据。
- 已包含 Codex 和 WorkBuddy 的项目级 Skill。未全局安装或实测两个客户端的自动发现。将解压后含 start.py 的根目录作为工作目录。若未发现技能，直接指示助手读取 .agents/skills/enterprise-axure/SKILL.md 或 .codebuddy/skills/enterprise-axure/SKILL.md。

## 给 AI 的项目指令

按手册分别发送 P03、P04、P04-C 和 P05。静态评审通过后再发送 P07。

## 新建项目

PowerShell 在包根目录执行。建议 Python 3.10 以上、Node 18 以上，示例使用 Python 3.13、Node 24。安装依赖只需一次，已满足时跳过第一行。

```powershell
python -m pip install -r engine/requirements.txt
python -X utf8 start.py salary-v1
```

新建项目位于 projects/salary-v1。把脱敏资料放入 input/。初始为 0 页、0 条用例。P05 按确认范围填写 matrix.md、scope.json、source.rp1 和 tests.json。每次验证的报告、预览图及审计报告写入项目下独立 build 子目录，打开其中的 review.html 可按目录浏览本次静态稿及测试结果。不要把示例测试通过视为新需求通过。

修改页面生成模板时，在新目录执行 `python -X utf8 assemble.py trial --theme consulting`。保留手工稿，核对差异后再同步更新 workbench/source.rp1、alternative/source.rp1、测试和其他版本。执行 `python -X utf8 gallery/build.py` 可重建本包样板网页。预览器仅实现本样板用到的动作与表达式子集，不是任意业务原型稿的播放器。单独修改 projects/ 下的源稿不会改变首页。用 run.py 查看对应项目编译结果。

## 交付 Axure 原型文件

**团队版收件人** 只需完整解压，保留 templates/blank.rp。安装好依赖和 Axure RP 11 后，工具自动查找包内模板以及 Windows 和 macOS 常见安装位置。P05 评审通过后，P07 的示例命令如下。

```powershell
python -X utf8 run.py projects/salary-v1 --native
```

**维护者首次分发** 请将有权共享的单页空白工程放入 [templates 目录](templates/README.md)，命名为 blank.rp。在 Windows 上双击“生成团队分享包.cmd”或执行 `python -X utf8 share.py`，将上一级目录新生成的 `AxureKit AI-RP11-版本号-日期-时间.zip` 交给同事。模板只需维护一份。用 `python -X utf8 share.py --offline` 可生成不含模板的 offline 版。两种模式均按 release-files.txt 收录标准库，不包含模拟资料、客户项目、构建目录和安装程序。不要把客户资料放入标准库文件中。

生成命令会先执行离线验证，再尝试生成 prototype.rp 并读回文件结构。未包含模板的离线版仍可进行网页演示和离线编译。生成后按项目验收清单在 Axure 中实测。上游部分中间摘要固定显示 target=9，检查目标时以编译计划和实际文件头为准。人工改过的工程须保留版本并合并差异。

engine/ 使用 [return_rp 固定快照](https://github.com/karlmoriaty/AxureRP-return-rp/tree/d3d4d0ee481195cfac6e9c7e9cf579827683e91d) 的相关脚本和参考资料，附 [MIT 许可](engine/LICENSE)。本包采用本地命令行，未包含完整 Studio、MCP 服务或手机素材。AI 客户端是否上传输入由其模型与工作环境决定，请按部门要求选择资料范围。


## 回归验证

可选的浏览器验证脚本为 gallery/qa.cjs，依赖可用的 Node Playwright 与 Chrome。可设置 BROWSER_EXE 指向浏览器。运行 node gallery/qa.cjs 会回放两套主题，检查示例及本地文件选择，并在 test-output 输出截图。该脚本针对标准库固定清单，新增样板要同步更新测试。离线项目验证由 run.py 单独执行，无需浏览器依赖。

## 维护正式流程和练习提示词

统一编辑 `操作手册/01-可复制提示词.txt` 中的 P01、P03、P04、P04-C、P05、P07、P08、P09。在根目录执行 `python -B -X utf8 sync_manual.py --write`，同步到 01、02、04、05、06 场景。练习 P03 单独说明训练资料，03 过程修改使用专属续做提示词。再运行 `python -B -X utf8 gallery/build.py` 更新原型库和看板页面内的使用指南。执行 `python -B -X utf8 share.py --check` 核对一致性。macOS 使用 python3。
