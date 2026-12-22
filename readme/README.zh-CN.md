<p align="center">
  <img src="../assets/icon.png" alt="TOW — Tag Ontology for Wiki" width="128" height="128">
</p>

<h1 align="center">TOW — Tag Ontology for Wiki</h1>

<p align="center">
  <a href="https://github.com/tag-ontology/tag-ontology-wiki/stargazers"><img alt="stars" src="https://img.shields.io/github/stars/tag-ontology/tag-ontology-wiki?label=stars"></a>
  <a href="https://github.com/tag-ontology/tag-ontology-wiki/releases/latest"><img alt="release" src="https://img.shields.io/github/v/release/tag-ontology/tag-ontology-wiki?label=release"></a>
  <a href="../LICENSE"><img alt="license" src="https://img.shields.io/github/license/tag-ontology/tag-ontology-wiki?label=license"></a>
</p>

<p align="center"><a href="../README.md">English</a> · <a href="README.ko.md">한국어</a> · <a href="README.zh-CN.md">简体中文</a> · <a href="README.zh-TW.md">繁體中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.es.md">Español</a> · <a href="README.fr.md">Français</a></p>

用于连接 Obsidian vault 与编码项目的智能体技能插件：按概念搜索两处内容，在项目 `.tow/` 元数据中为文档添加标签，并将选定内容发送为新的 vault 笔记。项目文档不会被修改；vault 维护工作会保留内容。可在 Claude Code、Codex 和 Google Antigravity 中使用。

> **版本：** 0.5.10。

## 为什么创建 TOW？

Tag Ontology 生态系统的理念是“索引地图，而非文本”（Index the map, not the text）：不对文档进行切分或改写以适配 AI 检索，而是仅对**地图**（概念标签、别名、描述及其层级关系）建立索引，使人与 AI 智能体共享同一套导航索引，同时保持原始笔记完好无损。详见完整的[生态哲学](https://github.com/tag-ontology/tag-ontology/blob/main/docs/philosophy.md)。

TOW 起初是为了自动整理基于 PARA 的 Obsidian vault 中的 Inbox，避免由 LLM 改写正文而改变作者的意图与上下文。在此基础上，它逐步发展为一套兼顾概念优先检索、词典维护与跨项目集成的智能体技能。

## 在生态系统中的角色

TOW 是 Tag Ontology 生态系统中的**AI 智能体客户端**——让 Claude Code、Codex 和 Google Antigravity 能够基于你在 Obsidian 和 VS Code 中可视化的同一份标签词典，执行确定性检索和安全的元数据／词典工作流。

| 仓库 | 角色 |
| --- | --- |
| [`tag-ontology`](https://github.com/tag-ontology/tag-ontology) | 共享核心库、CLI 与 `@tag-ontology/ui` 浏览器图谱引擎 |
| [`obsidian-tag-ontology`](https://github.com/tag-ontology/obsidian-tag-ontology) | Obsidian 插件（桌面端与移动端），用于 vault 标签管理与交互式图谱 |
| [`vscode-tag-ontology`](https://github.com/tag-ontology/vscode-tag-ontology) | VS Code / Open VSX 扩展，用于项目文档与已连接的 Obsidian vault |
| **[`tag-ontology-wiki`](https://github.com/tag-ontology/tag-ontology-wiki)** *（本仓库）* | **面向 Claude Code、Codex 与 Google Antigravity 的 TOW 智能体技能** |

## 概述

常规维护保留原有文字、数学公式和代码的内容以及表格值，仅修改选定的 frontmatter 和格式。可选的后续整理遵循你自己的模板和明确选择的操作。TOW 支持现有 vault 目录结构，也支持没有 frontmatter 的笔记。其可选的标签优先 LLM Wiki 方案包含三个可独立选择的层次：

- **PARA 文件夹**：Projects、Areas、Resources、Archives。
- frontmatter 中的**分类字段**：`category`、`type`、`status`、`kind`。
- **概念标签本体**：包含别名及上下位关系的标签词典。

设置时可选择 PARA，也可保留自己的文件夹。普通搜索和正文操作不要求使用词典或先清理元数据。查询通过一次 `tow search` 将标签词典中的概念、标题、标题行、正文和属性按 AND、OR、NOT 组合搜索，然后只打开回答中要说明的笔记；现有属性可提高查询精度。`tow-link`、`tow-merge`、`tow-ingest` 和 `tow-review` 也用同一个 `tow search` 查找笔记。完整约定见 [docs/methodology.md](../docs/methodology.md)。

TOW 为本地智能体宿主安装十二项工作流程。vault 专用流程管理 Obsidian 笔记；在项目中，`tow-query` 会同时搜索已连接的 vault 和当前项目，`tow-send-vault` 则在批准后将选定内容创建为新的 vault 笔记。项目标签和哈希保存在项目 `.tow/` 元数据中，不会修改项目文档。

插件包含技能、共享约定和 Python 辅助脚本 [`scripts/tow.py`](../scripts/tow.py)。该脚本检查分类规则，并调用 [`tag-ontology`](https://github.com/tag-ontology/tag-ontology) npm CLI 来解析笔记、查询标签及验证或修改词典。模型和文件工具由智能体宿主提供。

将 TOW 与 [Obsidian 插件](https://github.com/tag-ontology/obsidian-tag-ontology)或 [VS Code 扩展](https://github.com/tag-ontology/vscode-tag-ontology)配合使用，即可在交互式图谱中直观探索和编辑同一套标签层级。

```text
tag-ontology CLI          词典检查、查询、编辑和笔记解析
      ▲  npx tag-ontology … --json
tow（本插件）             vault 约定检查、智能体技能
      ▲  Claude Code / Codex / Antigravity
你的 Obsidian vault 与编码项目
```

## 技能

| 技能 | 适用场景 | 修改范围 |
| --- | --- | --- |
| `tow-setup` | 设置 vault、连接 vault 供项目使用，或注册项目元数据 | 先检查名称；仅写入已批准的 `.tow/` 元数据或个人连接设置 |
| `tow-send-vault` | 将选定的项目内容发送到已连接的 vault | 经批准后创建新笔记；除非请求转换，否则保留选定正文 |
| `tow-query` | 按自然语言条件、自定义属性、标签或文本查找文档 | 只读；一次 `tow search` 查询（AND、OR、NOT）搜索概念、标题、正文和字段；列出匹配项，并仅打开回答中要说明的笔记 |
| `tow-check` | 检查 frontmatter、Markdown、数学公式、代码、表格和引用 | 先报告；选定的语法修正保留文字、内部内容和值 |
| `tow-tag-suggest` | 为选定笔记推荐概念标签 | 仅应用你选定的添加或移除操作 |
| `tow-tag-sync` | 注册新标签、处理别名或协调词典 | 先提出方案；仅应用已批准的词典或标签修改 |
| `tow-classify` | 注册分类、重新分类笔记或转换旧字段 | 分类条目和转换需批准；是否追溯修改已有笔记另行选择 |
| `tow-link` | 为已有的标题或别名提及添加链接 | 仅链接已批准的首次提及；保留显示文字 |
| `tow-edit` | 按你的模板或规则明确选择正文整理 | 仅处理选定的新内容、空白章节或转换；缺少规则时先询问 |
| `tow-merge` | 按选定的目标位置和规则明确合并 | 默认逐字转移；逐项选择，丢弃内容需单独确认 |
| `tow-review` | 按你的规则审查笔记并提出后续整理建议 | 选定具体后续操作前保持只读 |
| `tow-ingest` | 按你选定的规则归档文件或整理来源笔记 | 默认原样归档；不隐含添加元数据、派生内容或重写 |

三个宿主共享这些技能、约定和 CLI。在 Claude Code 中调用 `/tow:tow-query`；在 Codex 中通过 `$` 或 `/skills` 选择 `tow-query`；在 Antigravity 中调用 `/tow-query`。

## 内容保留与可选的后续整理

仅修改元数据时，使用独立快照和 `tow verify-body` 验证正文的字节完全一致。格式修正涉及 Markdown 语法、公式分隔符、代码围栏、对应语言的代码格式和表格，但不改变内部内容。含义不明确或无法验证的修正仅作报告。这些机制由技能指令和范围有限的字节比较组成，并非通用语义验证器，也不是由宿主强制执行的安全钩子。

`tow-edit`、`tow-merge`、`tow-ingest` 和 `tow-review` 保留现有名称，作为可选的后续整理流程。它们复用你提供或既定的模板和规则；一般清理请求或仅提供模板，并不授权重写已有正文、生成中心笔记或拆分笔记。参见[内容保留](../docs/preservation.md)和[后续整理](../docs/post-curation.md)。

## 环境要求

- 支持插件的 Claude Code、Codex 或 Google Antigravity
- 从 GitHub 安装时需要 Git
- 使用可选的 `tag-ontology` 解析或本体功能时，需要 Node.js 22.18 或更高版本，且 npm/npx 在 `PATH` 中
- Obsidian CLI 为可选项；原生搜索要求启用 CLI，且运行中的应用可访问目标 vault。没有 CLI 时仍可使用文件搜索
- Python 3.10 或更高版本（仅使用标准库）

技能读取你限定范围内的 vault 文件，并仅应用你批准的修改。智能体宿主根据自身的模型和隐私设置处理打开的笔记内容。TOW 没有托管后端；npm 下载固定版本的 CLI，文件访问由宿主管理。

## 从 GitHub 安装

直接从此公开仓库安装，无需先提交至官方目录。以下命令使用 `main`；安装后请启动新的宿主会话。安装验证、vault 设置和更新方法见[安装与故障排查指南](../docs/installation.md)。

### Claude Code

```text
/plugin install tow --marketplace tag-ontology/tag-ontology-wiki
```

Claude Code 低于 2.1.275 时：

```text
/plugin marketplace add tag-ontology/tag-ontology-wiki
/plugin install tow@tag-ontology-wiki
```

### Codex

在终端中运行：

```bash
codex plugin marketplace add tag-ontology/tag-ontology-wiki --ref main
codex plugin add tow@tag-ontology-wiki
```

### Antigravity

在终端中运行，然后启动新的 Antigravity 会话：

```bash
agy plugin install https://github.com/tag-ontology/tag-ontology-wiki
```

## 更新

在终端中运行对应宿主的命令，然后启动新会话。

**Claude Code：**

```bash
claude plugin update tow@tag-ontology-wiki
```

**Codex：**

```bash
codex plugin marketplace upgrade tag-ontology-wiki
codex plugin add tow@tag-ontology-wiki
```

**Antigravity：** 从同一来源重新安装。

```bash
agy plugin install https://github.com/tag-ontology/tag-ontology-wiki
```

使用宿主的插件列表或详情命令确认已安装版本。宿主特有的行为和检查步骤见[更新与故障排查](../docs/installation.md#update)。

## 首次使用

仅维护 vault 时，将 vault 作为宿主工作区打开。vault 端 TOW 文件位于可见的 `tow/`，外部项目元数据仍在项目 `.tow/` 中。在项目中使用时，打开项目工作区并选择 `tow-setup`，以连接 vault 并注册项目元数据。在新的项目会话中选择 `tow-query`，然后发送：

```text
我的 vault 位于 /absolute/path/to/vault。按 category 或概念查找与 RAG 相关的项目笔记，
排除已被替代的文档。请同时搜索当前项目和已连接的 vault，读取匹配笔记后再总结，
并返回来源、路径、匹配原因和数量。不要修改文件。
```

无需注册项目或词典即可搜索；项目标签功能需要 `.tow/` 元数据。个人连接保存在 `$TOW_VAULT` 或 `~/.tow/config.json` 中，不写入项目文件。如果当前目录位于某个 vault 内，该 vault 优先于个人连接；如需明确选择，请使用 `--root`。在 vault 内执行查询时只搜索该 vault。配置 vault 时，`tow-setup` 会询问是否采用 PARA，并保留现有结构和模式。新 vault 设置位于 `tow/config.json`；旧版 `.tow/` 和 0.4.x vault 在迁移到 `tow/` 前仍可读取。迁移会将旧 Markdown 规则文档带入 `tow/tags.md` / `tow/categories.md`；若删除旧文件，请更新指向它们的笔记链接。详见[设置指南](../docs/installation.md#configure-the-vault)和[项目连接说明](../docs/installation.md#connect-a-vault-to-a-project)。

## CLI 与设置检查

辅助脚本使用 `npx --yes tag-ontology@0.3.2`；npm 在需要时下载该确切版本。手动运行辅助命令时，使用已安装的 `scripts/tow.py` 路径。约定中的 `tow` 是该路径的简写。

TOW 0.5.10 和 `tag-ontology` 0.3.2 均没有 `doctor` 命令。先运行：

```bash
python3 --version
node --version
npx --yes tag-ontology@0.3.2 --version
```

仅对采用 TOW 元数据的笔记运行 TOW `lint`；词典检查仅适用于已初始化的本体功能。缺少未选用的可选元数据或词典，并不表示安装失败。然后按[设置检查](../docs/installation.md#check-the-setup)验证插件、配置、词典和笔记标签。`lint` 检查分类字段和标签数量，检查技能还逐篇检查格式与引用。仅有 lint 通过并不代表完成了技能的全部检查。

## 文档

- [安装、vault 设置与故障排查](../docs/installation.md)
- [vault 约定与辅助命令](../docs/methodology.md)
- [内容保留](../docs/preservation.md)与[可选的后续整理](../docs/post-curation.md)
- [评估与验证限制](../docs/evaluation.md)

详细指南以英文维护，各语言 README 共享同一套文档。

## 参与贡献

欢迎提交问题报告、范围明确的修复、文档改进和翻译校正。开发环境、检查步骤以及技能引用文档与读者用译文的区别，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。报告问题或建议功能时，请使用 [Issue 表单](https://github.com/tag-ontology/tag-ontology-wiki/issues/new/choose)。

## 支持

TOW 是免费的开源项目。如果它为你节省了时间，欢迎[请我喝杯咖啡](https://buymeacoffee.com/namhyunko)。

## 许可证

[Apache-2.0](../LICENSE)
