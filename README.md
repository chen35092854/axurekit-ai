# AxureKit AI

在 Codex 或 WorkBuddy 中，把业务需求整理成页面清单和交互流程，生成可在 Axure RP 11 中继续编辑的 `.rp` 原型。随包提供项目技能、场景手册、组件库和本地编译工具。

**[下载 V0.7.3 完整包](https://github.com/chen35092854/axurekit-ai/releases/download/v0.7.3/axurekit-ai.zip)** · [版本说明](https://github.com/chen35092854/axurekit-ai/releases/tag/v0.7.3) · [SHA-256 校验值](release/SHA256SUMS.txt) · [使用指南](AxureKit%20AI/使用指南.md)

## 先体验工资预警示例

完整解压 `axurekit-ai.zip`，双击 `AxureKit AI/index.html`。在「监管总览」点击「查看预警详情」，进入办理页填写异常原因和措施，再试试退回、补充、复核和办结。示例使用虚构数据，可离线浏览，无需安装 Axure。

![工资总额穿透监管示例，展示年度预算、执行率和重点预警](AxureKit%20AI/workbench/home.png)

## 用自己的需求制作原型

1. 在 Codex 或 WorkBuddy 中打开解压后的 `AxureKit AI` 文件夹，保留 `.agents` 和 `.codebuddy` 两个隐藏目录。
2. 在本地双击 `00-AxureKit AI 使用手册.html`，选择「首次使用」，复制 P01 到项目对话中检查环境。
3. 进入「新建项目」，从 P03 开始。准备好脱敏资料，确认页面和交互范围，再让 AI 制作页面。
4. 静态评审通过后，用 P07 生成原型，用 P08 生成验收清单。在 Axure RP 11 中检查交互、保存和重新打开的效果。

如果客户端未自动加载技能，可让助手读取 [Codex 项目技能](AxureKit%20AI/.agents/skills/enterprise-axure/SKILL.md) 或 [WorkBuddy 项目技能](AxureKit%20AI/.codebuddy/skills/enterprise-axure/SKILL.md)。手册中的独立练习需要另备培训材料，体验内置示例无需这些材料。

## 运行条件与资源

| 用途 | 所需环境或资料 |
| --- | --- |
| 查看演示、参考页面和组件 | 本地浏览器，可打开 `index.html` 或 `看板与驾驶舱.html` |
| 编译和检查原型 | Python 3.10+、Node.js 18+ 和 [Python 依赖](AxureKit%20AI/engine/requirements.txt) |
| 生成原生工程 | 本机安装的 Axure RP 11 及其默认元件库，包内已含单页空白模板 |
| 查看实现和用例 | [项目说明](AxureKit%20AI/README.md) · [业务定义示例](AxureKit%20AI/业务原型定义示例/说明.md) · [验收矩阵](AxureKit%20AI/workbench/matrix.md) · [看板指南](AxureKit%20AI/看板使用指南.md) |

请将真实项目资料保存在受控的本地目录，按授权范围使用 AI 工具。发布包不含客户项目、Axure 安装程序或原厂元件库。

## 署名与许可

产品设计与应用验证由陈广军eric 完成。部分编译脚本与参考资料来自 [AxureRP-return-rp](https://github.com/karlmoriaty/AxureRP-return-rp)，保留上游 [MIT 许可及版权声明](AxureKit%20AI/engine/LICENSE)。详见[兼容与署名](AxureKit%20AI/兼容与署名.md)。
