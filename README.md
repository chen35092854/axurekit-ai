# AxureKit AI

**[下载 V0.7.3 完整包](https://github.com/chen35092854/axurekit-ai/releases/download/v0.7.3/axurekit-ai.zip)**　·　[图解演示](docs/demo.md)　·　[使用指南](AxureKit%20AI/使用指南.md)　·　[版本说明](https://github.com/chen35092854/axurekit-ai/releases/tag/v0.7.3)

![AxureKit AI 把业务需求做成可交互的原型，AI 辅助生成，在 Axure RP 11 中继续编辑](docs/images/cover.png)

**AxureKit AI** 是面向产品经理、业务分析师和咨询顾问的企业应用原型工具包。在 Codex 或 WorkBuddy 中放入脱敏需求、流程和界面参考，和 AI 一起确认页面范围，再生成可在 **Axure RP 11** 中继续编辑的 `.rp` 工程。

做企业系统原型，评审时常常要追问一句「如果被退回呢？」。页面上有一个“退回”按钮还不够。谁来补充、能看到什么意见、再次提交后由谁复核，都要能在原型里走一遍。

AxureKit AI 把反复使用的表格、表单和弹窗做成组件，把需要讨论的业务规则写进页面和验收用例。评审意见变了，可以让 AI 修改源稿、重跑用例，再生成新版工程。

## 先试一笔预警

完整解压 ZIP，双击 **`看板与驾驶舱.html`**。浏览器即可体验，免安装 Axure，无需接入业务系统。下图使用虚构数据。

### 集团预算还剩 1,020 万元，为什么有单位超支了？

集团工资预算 12,000 万元，累计发放 10,980 万元。看左下角的单位排行，华东工程公司的执行率已达 **102.5%**。点击右下角该单位旁的「查明细」，就可以核对触发预警的发放批次。

![集团经营驾驶舱，集团预算执行率为 91.5%，华东工程公司为 102.5%](docs/images/cockpit.png)

### 集团退回后，经办人能看见要补什么吗？

在核查页点「进入办理页」，填写原因和措施后提交。试着不填复核意见就点「退回补充」，再写下“请补充发放批次、月份和金额”重新退回。经办人回到表单时，就能看到这条意见。

![退回后的整改反馈页，上次复核意见显示在表单上方，右侧保留预警单据和发放批次](docs/images/feedback.png)

[继续看完整图解，从核查 120 万元差额到确认办结 →](docs/demo.md)

## 用自己的需求制作原型

1. **准备工作区。** 在 Codex 新建本地项目，或在 WorkBuddy 新建本地分组。把解压后的 `AxureKit AI` 文件夹整体放进去，保留隐藏目录 `.agents` 和 `.codebuddy`。
2. **检查环境。** 在本地双击 `00-AxureKit AI 使用手册.html`，打开「首次使用」，复制 P01 到项目对话。手册提供各阶段的提示词，按当前步骤发送即可。
3. **确定范围。** 用 P03 建立独立项目，将脱敏资料放入该项目的 `input/`。用 P04 梳理角色、字段、流程和例外情况，核对清单后用 P04-C 确认。可以提供已授权的设计规范或截图作为视觉参考。
4. **制作与修改。** 用 P05 制作页面，打开 `review.html` 查看静态稿和用例结果。评审后用 P06 修改。换人或换对话时，用 P03-B 先核对已有进度。
5. **生成和验收。** 用 P07 生成 `prototype.rp`，用 P08 生成验收清单。在 Axure RP 11 中试改字段和按钮，另存、重开，再用 Preview 走一遍关键分支。

<details>
<summary><strong>查看一段可以交给 AI 分析的示例需求</strong></summary>

新建项目后，可把下面这段虚构需求保存到项目的 `input/`，再按手册发送 P04。

> 集团监管岗按月查看各单位工资预算执行率。累计发放额超过本单位年度预算时，显示超出金额，并允许打开预警单核对发放明细。所属单位只能处理本单位的预警，提交时必须填写异常原因和整改措施。集团复核岗退回时须说明原因，经办人重新打开表单时要看到这条意见。办结前需二次确认，取消后仍为待复核。办结不修改月末统计数据。
>
> 请先列出各角色能看到的内容、页面之间的跳转、需要拦截的操作和对应验收用例。年度预算为零时如何显示、谁能重新开启已办结事项，留给业务方确认。

实际项目应按已确认的规则编写。若人工修改过 `.rp`，请保留副本，并在下次生成前把改动同步到源稿。

</details>

## 还可以做哪些页面

随包提供 **43 个示例页面及状态、12 类组件的 76 个样式示例、7 种看板视图**。双击 `index.html`，可在「页面模板」「组件库」「设计规范」之间切换。点击下图可放大。

| 人力资源 · 查看部门超编情况 | 项目进度 · 从甘特图进入成果评审 |
| --- | --- |
| ![组织编制、人才分布和超编核查](docs/images/scene-staffing.png) | ![项目阶段计划、验收完成率和待跟进成果](docs/images/scene-schedule.png) |
| **组件库 · 查看表格样式和调用示例** | **会议大屏 · 集中展示预算和风险** |
| ![组件分类、数据表格与示例代码](docs/images/components.png) | ![集团监管会议大屏](docs/images/scene-wall.png) |

[组件覆盖清单](AxureKit%20AI/组件覆盖清单.md)　·　[看板选型与指标口径](AxureKit%20AI/看板使用指南.md)　·　[需求与验收矩阵](AxureKit%20AI/workbench/matrix.md)

## 运行条件和验证范围

| 想做什么 | 需要准备什么 |
| --- | --- |
| 体验内置示例、阅读手册 | 本地浏览器。手册中的独立培训练习另需配套材料 |
| 让 AI 制作项目 | Codex 或 WorkBuddy 本地工作区。未自动加载时，可指定读取 [Codex 技能](AxureKit%20AI/.agents/skills/enterprise-axure/SKILL.md) 或 [WorkBuddy 技能](AxureKit%20AI/.codebuddy/skills/enterprise-axure/SKILL.md) |
| 离线编译和检查用例 | Python 3.10+、Node.js 18+ 和 [Python 依赖](AxureKit%20AI/engine/requirements.txt) |
| 生成和编辑原生工程 | 本机安装 Axure RP 11，保留默认元件库和包内的 `templates/blank.rp` |

本次在 macOS 上验证了 V0.7.3。默认示例 **63 条离线用例全部通过**，两套浏览器主题各通过 63 条用例。生成的 RP 11 文件经程序读回，包含 43 页、3,378 个元件和 579 个交互。仍需在目标 Axure 客户端实测编辑、保存、重开和预览。

演示使用固定样例，权限与审批仅用于流程评审。请只向 AI 工具提供获准使用的资料，不要将项目数据提交到公开仓库。

<details>
<summary><strong>在本地复现默认示例</strong></summary>

进入含 `run.py` 的目录。以下命令适用于 macOS，Windows 可把 `python3` 换成 `python` 或 `py -3`。先检查环境，缺失的依赖见[项目说明](AxureKit%20AI/README.md)。

```sh
python3 -B -X utf8 check_env.py
python3 -B -X utf8 run.py workbench
```

本机具备 RP 11 生成条件时，可直接执行下面的命令，自动完成离线检查和原生文件生成。

```sh
python3 -B -X utf8 run.py workbench --native
```

到终端打印的 `workbench/build/` 当次输出目录查看 `review.html`、`report.md` 和原生模式生成的 `prototype.rp`。

</details>

## 署名与许可

产品设计与应用验证 · 陈广军eric

部分编译脚本和参考资料来自 [AxureRP-return-rp](https://github.com/karlmoriaty/AxureRP-return-rp)，保留上游 [MIT 许可及版权声明](AxureKit%20AI/engine/LICENSE)。[兼容与署名](AxureKit%20AI/兼容与署名.md)　·　[下载包 SHA-256 校验值](release/SHA256SUMS.txt)
