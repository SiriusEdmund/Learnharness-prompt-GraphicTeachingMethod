# LearnHarness 图形化教学提示词

[English](README.md) · **简体中文** · [v0.2.0](https://github.com/SiriusEdmund/Learnharness-prompt-GraphicTeachingMethod/releases/tag/v0.2.0) · [查看此前正式版 v0.1.0](https://github.com/SiriusEdmund/Learnharness-prompt-GraphicTeachingMethod/releases/tag/v0.1.0)

适用于 [LearnHarness](https://github.com/amosblomqvist/learnharness) **0.8.0** 的四份 Teacher 提示词。保留「预测 → 讲解 → 检测」的节奏，把图解、实验和知识关系融入课堂。四份提示词可以独立使用，无需安装插件。

[下载四份提示词](https://github.com/SiriusEdmund/Learnharness-prompt-GraphicTeachingMethod/releases/download/v0.2.0/Graphic-Teaching-Prompts.zip) · [版本说明](RELEASES.md) · [配套知识地图插件](https://github.com/SiriusEdmund/LearnHarness-Concept-Atlas)

**从 v0.1.0 升级** · 先备份自定义内容，合并个人修改后只替换 **prompts/teacher/** 中的 **10-planning.md** 和 **20-teaching.md**。演示和图片提示词未改动。

## 为什么做这套提示词？

LearnHarness 的问答节奏很适合边学边验证理解。但只靠文字，读者很难想象卷积窗口如何移动。即使连续答对几道题，也可能说不清相邻概念为什么有关联。

这套提示词让老师根据知识点选择表达方式。看网络结构时优先核对论文原图，理解公式时可以画一张简图，研究步幅变化时可以做一个带滑块的实验。小问题穿插在讲解中，答错后先判断疑问出在哪一步，再决定是否换一种讲法。

## 下载

解压 **Graphic-Teaching-Prompts.zip**，进入 **prompts/teacher/**，macOS 可批量复制四份文件，各平台均可按需粘贴单项全文。也可以从 **Code → Download ZIP** 下载整个仓库，在仓库根目录找到同名文件夹。这个压缩包不需要安装到社区插件目录。

## 课堂里会发生什么？

以残差块为例，老师可以在同一张图中标出捷径与残差分支，再问两路张量形状不一致时会发生什么。答错后，老师会结合所选答案、信心和你主动提供的思考过程，判断卡在哪一步。计算失误可以简短纠正，概念混淆可以用反例辨析。是否换一种讲法由具体困难决定。

| Teacher 设置项 | 完整覆盖稿 | 主要改动 |
| --- | --- | --- |
| Planning | [10-planning.md](prompts/teacher/10-planning.md) | 保留 Plan 的前置依赖，用课堂关系图补充其他联系，并为节点添加速览注释。 |
| Teaching | [20-teaching.md](prompts/teacher/20-teaching.md) | 定位理解缺口，把迁移性问题融入当前讲解。 |
| Demos | [50-demos.md](prompts/teacher/50-demos.md) | 按内容选择简图、精确配图、动画或参数实验。 |
| Images | [55-images.md](prompts/teacher/55-images.md) | 核对论文原图、版本与出处，区分原图、标注图和自绘图。 |

## 安装与恢复

### 方法一 · macOS 一次复制四份文件

1. 退出 LearnHarness。在访达按 **Shift + Command + G**，输入 `~/Library/Application Support/LearnHarness/data/prompts/teacher/`。如果目录尚不存在，在已有的 LearnHarness **data** 目录下依次新建 **prompts** 和 **teacher**。
2. 将原有同名文件备份到其他位置。把解压包 **prompts/teacher/** 里的四个 **.md** 文件直接放进去。检查第一个文件的路径末尾为 `data/prompts/teacher/10-planning.md`，避免多套一层文件夹。
3. 重新打开 LearnHarness，进入 **Settings → Agent → System prompts → Teacher**，逐项检查 Planning、Teaching、Demos 和 Images 的内容并启用覆盖。若某项仍显示默认文本，用方法二单独导入该项。
4. 新开一节课试用。需要恢复时，关闭对应的覆盖开关，退出应用后再还原备份。

### 方法二 · 各平台按需粘贴

1. 打开 **Settings → Agent → System prompts → Teacher**，先备份自己已有的自定义文本。
2. 点开表格里的文件，选择 **Raw**，将 Markdown 源码全文复制到对应编辑器，点击 **Save and activate**。每份文件完整替换一个片段，可以按需启用。
3. 新开教学会话，试着问「用一张标明关系的图解释 ResNet 单元，每次只检查一个理解点」。
4. 关闭覆盖开关即可恢复内置内容。此前的自定义文本需从备份恢复。升级 LearnHarness 前，建议与新版默认提示词对比。

## 可选的 Concept Atlas 联动

本次升级仅需替换 Planning 和 Teaching。主图用带方向的关系词组织概念。具体案例用同名场景归组，包含正例、反例和判断理由。Concept Atlas 0.6.0 可读取以下注释。

在 Mermaid 代码块内用注释为节点添加简短说明。插件可在悬停时读取它。不同课堂图中请沿用同一概念名称。

```mermaid
graph TD
  A["残差块"] -->|包含| B["捷径"]
  %% atlas-case B | 正例 | 残差块计算 | 恒等捷径 | 当形状匹配时，输入可以原样参与相加。
  %% atlas B: 捷径把输入绕过残差分支，送到相加的位置。
```

提示词只能引导模型。联网研究、查看原图和生成演示的能力取决于 LearnHarness 已启用的工具。仅有来源链接时，仍需区分是否实际核验过图像。

## 来源与许可

本项目于 2026-12-16 修改自 Amos Blomqvist 及贡献者的 [LearnHarness v0.8.0 Teacher 提示词](https://github.com/amosblomqvist/learnharness/tree/v0.8.0/src/agent/prompts/teacher)。上表列出了各文件的变化，沿用 [AGPL-3.0-only](LICENSE)。
