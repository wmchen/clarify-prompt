# clarify-prompt · 提示词访谈

从一句还没想清楚的话开始。每轮回答一个关键问题，得到一份可以直接交给 AI 的提示词。默认由你决定何时执行。

## 从一个想法开始

```text
$clarify-prompt 我想用 AI 帮我做科研，还没想好从哪里开始。
```

> **AI**　如果这次对话只能帮你做一个决定，你最想先选研究问题、查相关工作，还是确定第一个实验？
>
> **用户**　第一个实验。超分模型把小字写错了，我想试试加残差头。
>
> **AI**　你手里有哪些材料能核对小字是否正确？比如配对的高清原图，或已知的文字内容。
>
> **用户**　有低清图、模型输出和高清原图。先不训练，给我一份诊断任务的提示词就好。

这时可以得到这样一份独立提示词。

```markdown
## 目标
请设计一套人工诊断方法，判断单步超分模型在什么情况下会把小字写错，
帮助我决定是否值得进一步研究残差修正。

## 材料和范围
只使用现有低清图、模型输出及配对高清原图。只设计方案，不启动训练。

## 判断标准
区分输入已不可读、输入可读但输出错误、输出更锐利却仍写错三种情况。
说明如何记录文字正确性和清晰度，并指出仅凭这些图像无法验证哪些假设。

## 交付
给出操作步骤、一张可填写的观察表和不同结果对应的下一步建议。
```

如果你还拿不定主意，可以说「给我两个方向和各自的代价」。如果想调整草稿，可以说「保留其他要求，把交付改成一页纸」。说「按这版执行」后，AI 会按最新版本继续完成任务。

## 安装与更新

本仓库的技能目录为 [skills/clarify-prompt](skills/clarify-prompt)。运行技能无需安装代码依赖。

在 macOS 或 Linux 上，进入仓库根目录后执行以下命令。软链接适合持续迭代，修改仓库后无需反复复制文件。请将仓库保存在固定位置。

```sh
mkdir -p "$HOME/.agents/skills"
target="$HOME/.agents/skills/clarify-prompt"
if [ -e "$target" ] || [ -L "$target" ]; then
  printf '已存在，保留原安装。请先对比内容：%s\n' "$target"
else
  ln -s "$PWD/skills/clarify-prompt" "$target"
fi
```

如果已有同名安装，用下面的命令查看差异。先备份需要保留的修改，再将原目录移出技能搜索路径，重新执行上面的安装步骤。不要同时保留两份同名技能。

```sh
diff -ru "$HOME/.agents/skills/clarify-prompt" skills/clarify-prompt
```

在新的 Codex 对话中输入 `$clarify-prompt` 试用。只想在某个项目中启用时，将上面的目标目录换成该项目下的 `.agents/skills/clarify-prompt`。远程环境需在实际运行 Codex 的主机上安装。

## 迭代

- 修改 [SKILL.md](skills/clarify-prompt/SKILL.md) 调整提问、定稿和执行规则。
- 修改 [openai.yaml](skills/clarify-prompt/agents/openai.yaml) 调整显示名称和默认提示语。
- 可选开发检查需要 Python 3 和 PyYAML。运行 `python3 tests/check.py` 检查元数据，再用 [对话回归用例](tests/conversations.md) 验证实际行为。
- 建议每次只调整一类行为。记录模型、设置、实际对话和未通过的判断项，使用脱敏示例复现问题。

[OpenAI 官方技能文档](https://learn.chatgpt.com/docs/build-skills)
