<h1 align="center">GPT Image Prompt Optimizer</h1>

<p align="center">
  面向 GPT Image 2 的保真提示词优化 Codex Skill。
</p>

<p align="center">
  中文 · <a href="README.en.md">English</a>
</p>

<p align="center">
  <img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-0f766e.svg">
  <img alt="Codex Skill" src="https://img.shields.io/badge/Codex-skill-7c3aed.svg">
  <img alt="Model: GPT Image 2" src="https://img.shields.io/badge/model-GPT%20Image%202-111827.svg">
</p>

`GPT Image Prompt Optimizer` 将零散的图片想法、已有提示词和参考图编辑需求，整理成适合 GPT Image 2 的清晰提示词。它默认忠实保留用户意图，仅在明确要求时增强创意方向。

这是一个纯提示词 Skill：不生成图片、不调用 API、不读取密钥，也不会自行搜索社区提示词库。

## 核心能力

- 默认使用 `Fidelity` 保真模式，避免擅自改写主题、文案和品牌事实
- 支持文生图、单参考图编辑、多参考图合成、海报、产品图、人像、信息图、UI 概念图和系列图
- 中文说明配合英文指令式 Prompt，并原样保留用户提供的中文或其他语言文案
- 把多张参考图绑定为 `Image 1`、`Image 2` 等明确角色
- 系列图采用“锚点首图 + 逐张编辑”的工作流，降低角色和风格漂移
- 识别透明背景、无效尺寸、缺少品牌素材等阻断条件，不输出伪装成可执行的 Prompt
- 仅在用户询问时给出合法的 `size` 和 `quality` 基础建议

## 快速安装

最省事的方式是把下面这句话交给 Codex：

```text
请从 https://github.com/imochen/gpt-image-prompt-optimizer 安装 GPT Image Prompt Optimizer 这个 Codex Skill，安装到 ~/.codex/skills/gpt-image-prompt-optimizer；安装后检查 Skill 是否有效，但不要生成图片。
```

手动安装：

```bash
git clone https://github.com/imochen/gpt-image-prompt-optimizer.git \
  ~/.codex/skills/gpt-image-prompt-optimizer
```

安装后重启 Codex。这个 Skill 没有运行时依赖，也不需要 OpenAI API Key。

## 使用方式

显式写出 Skill 名最稳定：

```text
使用 $gpt-image-prompt-optimizer 优化这个提示词：
做一张春季新品咖啡海报，标题是“春日醒来”，产品放中间，清新但不要太幼稚。
```

多参考图编辑：

```text
使用 $gpt-image-prompt-optimizer。以第一张图的人物为主体，穿上第二张图的外套，保留人物身份、脸部和姿势，只替换服装。
```

系列图：

```text
使用 $gpt-image-prompt-optimizer，把这个角色故事拆成 5 张风格一致的绘本图，并分别给出可执行 Prompt。
```

需要更强的视觉发挥时，请明确指定创意增强模式：

```text
使用 $gpt-image-prompt-optimizer，以 Creative enhancement 模式优化，并补充更有冲击力的构图和灯光方向。
```

## 输出方式

单图任务会返回模式、任务状态、简短优化说明和一个完整 Prompt。缺少关键资料时，Skill 会先问一个阻断问题；只有用户接受占位符模板时，才会输出 `Draft with placeholders`。

系列图会返回：

1. `Anchor prompt - Image 1`：建立角色、产品或视觉系统的锚点图。
2. `Edit prompt - Image N`：每张后续图片都引用已确认的锚点，并重复关键不变量。

## 设计原则

- 用户提供的文案、名称、数据和硬约束必须原样保留。
- 可选审美建议与最终 Prompt 分离，避免把建议冒充需求。
- 多参考图必须明确编号、角色和元素流向。
- 不承诺完美文字、精确 Logo、像素级一致或零重试。
- GPT Image 2 当前不支持透明背景；需要透明素材时，先确认是否接受不透明隔离背景加外部去背。
- GPT Image 2 的图像输入已经按高保真处理，不输出 `input_fidelity` 设置。

## 项目结构

```text
gpt-image-prompt-optimizer/
├── SKILL.md                         # Skill 入口和工作流
├── agents/openai.yaml               # Codex UI 元数据
├── references/
│   ├── gpt-image-2-capabilities.md  # 模型能力和设置边界
│   ├── output-contract.md           # 固定输出协议
│   └── prompt-patterns.md           # 任务类型模板
├── tests/                           # 仓库结构校验
└── .github/                         # CI、Issue 和 PR 模板
```

## 开发与校验

本地校验只需要 Python 3.9+ 和 PyYAML：

```bash
python3 -m pip install -r requirements-dev.txt
python3 -m unittest discover -s tests
```

如果本机有 Codex 自带的 `skill-creator`，还可以运行官方快速校验：

```bash
python3 ~/.codex/skills/.system/skill-creator/scripts/quick_validate.py .
```

修改提示词策略时，请同时验证：精确文案、多参考图、透明背景、无效尺寸、缺少品牌资料和系列图等场景。详见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 知识来源与时效

模型相关边界基于 OpenAI 官方的 [Image generation guide](https://developers.openai.com/api/docs/guides/image-generation)、[GPT Image 2 model page](https://developers.openai.com/api/docs/models/gpt-image-2) 和 [GPT Image prompting guide](https://developers.openai.com/cookbook/examples/multimodal/image-gen-models-prompting-guide)。相关内容最后核对于 2026-07-17。

OpenAI 的模型能力和 API 约束可能变化。提交模型事实更新时，应优先引用官方文档并同步更新 `references/gpt-image-2-capabilities.md`。

## 参与贡献

欢迎提交具体、可复现的问题和改进建议。请先阅读 [CONTRIBUTING.md](CONTRIBUTING.md) 和 [SECURITY.md](SECURITY.md)。

## 说明

本项目是社区维护的 Codex Skill，与 OpenAI 无隶属或官方背书关系。`GPT Image 2`、`OpenAI` 和 `Codex` 是其各自权利人的名称或商标。

## License

[MIT License](LICENSE)
