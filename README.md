# SCUT PPT Template Skill

华南理工大学 / SCUT 风格学术 PPT 生成技能包。这个项目适合独立上传为第二个 GitHub 仓库，建议仓库名：

```text
scut-ppt-template-skill
```

## 能力范围

- 从 DOCX、PDF、笔记、论文、数据表或旧 PPT 生成华工风格课程汇报、学术报告、答辩或组会 PPT。
- 生成可编辑 PowerPoint 页面，而不是只输出整页截图。
- 保留用户修订，按版本输出新文件。
- 支持讲稿、公式、表格、流程图、科研图表和质量检查。
- 使用华工风格色彩和学术版式，但默认不内置官方校徽，需使用用户提供或授权素材。

## 目录结构

```text
.
├── SKILL.md
├── agents/openai.yaml
├── references/
├── scripts/
└── assets/
```

## 快速开始

```bash
python scripts/create_workspace.py ./my-scut-deck --profile course-presentation
```

将资料放入新工作区的 `source/`、`assets/templates/`、`assets/logos/` 或 `data/raw/` 后，即可按 `SKILL.md` 中的流程生成 PPT。

