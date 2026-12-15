# LearnHarness · Graphic Teaching Method

**English** · [简体中文](README.zh-CN.md) · [Release v0.1.0](https://github.com/SiriusEdmund/Learnharness-prompt-GraphicTeachingMethod/releases/tag/v0.1.0)

Four editable Teacher prompts for [LearnHarness](https://github.com/amosblomqvist/learnharness) **0.8.0**. Keep the prediction → explanation → check rhythm while making mechanisms and relationships visible. The prompts work independently of any community plugin.

[Download the four prompts](https://github.com/SiriusEdmund/Learnharness-prompt-GraphicTeachingMethod/releases/download/v0.1.0/Graphic-Teaching-Prompts.zip) · [Release notes](RELEASES.md) · [Concept Atlas](https://github.com/SiriusEdmund/LearnHarness-Concept-Atlas)

## Why these prompts?

LearnHarness makes it easy to predict, answer and get feedback. When a lesson relies heavily on text, it can still be hard to picture a moving convolution window or see how one idea depends on another. Getting several checks right can leave you with a set of facts and no clear picture of how they fit together.

These overrides ask the teacher to choose a useful representation at the moment it helps. A published figure can clarify a network architecture, a simple sketch can explain a formula, and a slider can show what stride changes. A short question then tests the idea in context. The teacher can stay with the same example after a wrong answer and explain only the missing step.

## Download

Unzip **Graphic-Teaching-Prompts.zip** and open **prompts/teacher/**. The four English Markdown files are complete replacement segments. Copy their contents into LearnHarness one at a time using the instructions below. You can also use **Code → Download ZIP** and find the same folder inside the repository. Do not install this ZIP as a community plugin.

## What changes in a lesson?

For a residual block, the teacher can trace the shortcut and residual branch on one diagram, then ask what changes if their shapes differ. If a learner misses the check, the teacher considers the chosen answer, confidence and any reasoning the learner shared. A calculation slip may need one correction. A mistaken assumption may benefit from a contrasting example. Changing the teaching medium is optional.

| Teacher setting | Complete override | Purpose |
| --- | --- | --- |
| Planning | [10-planning.md](prompts/teacher/10-planning.md) | Preserve prerequisite edges in Plan. Add labeled classroom diagrams and optional hover notes. |
| Teaching | [20-teaching.md](prompts/teacher/20-teaching.md) | Diagnose the specific gap and integrate transfer questions into the lesson. |
| Demos | [50-demos.md](prompts/teacher/50-demos.md) | Choose a sketch, precise figure or interactive experiment according to the mechanism. |
| Images | [55-images.md](prompts/teacher/55-images.md) | Prefer closely matched sources, check figure variants and distinguish original figures from sketches. |

## Install and revert

1. Open **Settings → Agent → System prompts → Teacher**. Back up any existing custom text.
2. Open a file above in GitHub, choose **Raw**, then copy the entire Markdown source into the corresponding editor. Choose **Save and activate**. Each file replaces one segment. Apply only the segments you want.
3. Start a fresh teaching session. Try “Explain a ResNet block with a labeled diagram, then check my understanding one step at a time.”
4. Turn off an override to use the built-in segment again. Restore any previous custom text separately. Compare your defaults before upgrading across LearnHarness versions.

## Optional Concept Atlas integration

A Mermaid comment binds a short recall note to a local node ID. The companion plugin can show it on hover. Keep labels consistent across diagrams.

```mermaid
graph TD
  A["Residual block"] -->|contains| B["Shortcut"]
  %% atlas B: The shortcut carries input around the residual branch to the addition.
```

These prompts guide model behavior. Web research, image inspection and demos depend on the tools enabled in LearnHarness. A source link alone does not confirm that a figure was inspected.

## Origin and license

Modified on 2026-12-15 from the [LearnHarness v0.8.0 Teacher prompts](https://github.com/amosblomqvist/learnharness/tree/v0.8.0/src/agent/prompts/teacher) by Amos Blomqvist and contributors. The table above describes the changes. Distributed under [AGPL-3.0-only](LICENSE).
