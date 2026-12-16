# Graphic Teaching Method v0.2.0

[Download / 下载安装包](https://github.com/SiriusEdmund/Learnharness-prompt-GraphicTeachingMethod/releases/download/v0.2.0/Graphic-Teaching-Prompts.zip) · [SHA256SUMS](https://github.com/SiriusEdmund/Learnharness-prompt-GraphicTeachingMethod/releases/download/v0.2.0/SHA256SUMS)

## English

**What changed** · Planning and Teaching now separate examples from concept hierarchies, explain conditions and direction, and mark related knowledge. Shared scenario names connect cases across concepts. Adaptive feedback remains in place.

**Upgrade from v0.1.0** · Back up custom text. Replace only **10-planning.md** and **20-teaching.md** in **prompts/teacher/**. Merge any personal edits first. Demos and Images are unchanged.

**First install** · Unzip **Graphic-Teaching-Prompts.zip**. On macOS quit LearnHarness and copy the four Markdown files directly into `~/Library/Application Support/LearnHarness/data/prompts/teacher/`. On any platform you can paste the full text into Settings → Agent → System prompts → Teacher. Save and activate the desired segments. Open a new lesson and request a diagram with a counterexample. To revert, disable the overrides or restore your backup. [Concept Atlas v0.6.0](https://github.com/SiriusEdmund/LearnHarness-Concept-Atlas/releases/tag/v0.6.0) is optional.

## 中文说明

**本次更新** · 规划与教学提示词区分概念、案例和关联知识，强调关系方向和成立条件。可用同一场景串联不同层级的正反例。保留自适应答题反馈。

**从 v0.1.0 升级** · 先备份自定义内容，合并个人修改后只替换 **prompts/teacher/** 中的 **10-planning.md** 和 **20-teaching.md**。演示和图片提示词未改动。

**首次安装** · 解压 **Graphic-Teaching-Prompts.zip**。macOS 用户完全退出 LearnHarness，将四份 Markdown 文件直接放入 `~/Library/Application Support/LearnHarness/data/prompts/teacher/`。各平台也可在 Settings → Agent → System prompts → Teacher 逐项粘贴全文。保存并启用对应覆盖，新开课堂请求一张带反例的关系图。回退时关闭覆盖或还原备份。可选配套 [Concept Atlas v0.6.0](https://github.com/SiriusEdmund/LearnHarness-Concept-Atlas/releases/tag/v0.6.0)。

<!-- history -->

# Graphic Teaching Method v0.1.0

**[macOS installation guide](https://github.com/SiriusEdmund/Learnharness-prompt-GraphicTeachingMethod/blob/main/README.md)** · Quit LearnHarness. In Finder press **Shift + Command + G** and open `~/Library/Application Support/LearnHarness/data/prompts/teacher/`. Back up existing files. Copy the four Markdown files directly here, reopen LearnHarness and enable all four Teacher overrides. Start a new lesson.

**[macOS 安装说明](https://github.com/SiriusEdmund/Learnharness-prompt-GraphicTeachingMethod/blob/main/README.zh-CN.md)** · 退出 LearnHarness，在访达按 **Shift + Command + G** 打开 `~/Library/Application Support/LearnHarness/data/prompts/teacher/`。先备份已有文件。直接放入四份 Markdown 文件，重新打开应用，在 Teacher 中启用四项覆盖，再新开一节课。

Four Teacher overrides for LearnHarness 0.8.0. They add labeled concept diagrams, optional hover notes, feedback informed by learner confidence and reasoning, interactive demonstrations and source checks for illustrations.

**Install** — Download Graphic-Teaching-Prompts.zip, extract prompts/teacher, then copy each desired file in full into Settings → Agent → System prompts → Teacher. Back up custom text first. Choose Save and activate. Disable each override to restore the default. No plugin is required.

**Limitations** — Visuals depend on enabled tools and model behavior. Recheck overrides when upgrading LearnHarness. Based on LearnHarness under AGPL-3.0-only.

## 中文说明

适用于 LearnHarness 0.8.0。四份 Teacher 提示词为课堂加入带标签的关系图、可选速览注释、结合信心与思路的反馈、交互演示和配图来源核验。

下载 Graphic-Teaching-Prompts.zip 并解压。先备份自定义文本，再将 prompts/teacher 下所需文件的全文粘贴到 Settings → Agent → System prompts → Teacher 对应项，点击 Save and activate。关闭覆盖开关可恢复默认。无需安装插件。

实际效果取决于模型及已启用的工具。升级 LearnHarness 后请重新比对提示词。沿用上游 AGPL-3.0-only 许可。
