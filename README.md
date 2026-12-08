# Content to Slides Skills

把原始内容转成合适的视觉表达，并交付可编辑 PowerPoint 或 HTML 的开放技能库。

首版提供 [`content-to-slides`](skills/content-to-slides/SKILL.md) skill、[选图规则](skills/content-to-slides/references/visual-selection.md)、[模板目录](skills/content-to-slides/references/template-catalog.md)和 6 个有明确来源的 PowerPoint 文件。输入可以是段落、提纲、表格或数据；skill 先判断内容关系，再选金字塔、柱状图、流程图、时间线、对话框等表达形式，最后匹配模板和输出格式。

## 使用

```bash
npx skills add AtomsH4/content-to-slides-skills --skill content-to-slides
```

也可把 `skills/content-to-slides/` 复制到 Agent 的 skills 目录。使用示例：

> 使用 content-to-slides。根据以下内容选择合适的视觉表达，说明原因，制作 16:9 可编辑 PPT，并检查每页的文字与图形是否溢出。内容：……

若只要网页，把“可编辑 PPT”改为“响应式 HTML”。

## 模板来源与边界

- 5 个 `.pptx` 来自 [SlideForge](https://github.com/fanquanpp/slide-forge)，采用 MIT 许可；用途不同，版面原型相近，适合做结构化汇报的起点。
- 1 个 `.potx` 来自 [Velis](https://github.com/lrkrol/powerpoint)，作者标注 CC0；适合从 PowerPoint 母版开始自定义。
- [SlidesCarnival](https://www.slidescarnival.com/) 等外部作品只在目录中提供原始页面链接。其条款对原样分发有限制，因此仓库不镜像这些文件。
- 第三方来源、许可和修改情况见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。本仓库原创说明与脚本采用 MIT 许可；第三方素材继续遵循原许可。

## 持续迭代

每次新增模板都需记录来源页面、原始文件链接、许可、适用内容、可编辑性、页数和 SHA-256；提交前运行 `python3 scripts/validate_catalog.py`。欢迎通过 issue 或 PR 提交候选模板、具体使用场景和渲染问题。优先补充能覆盖现有目录缺口的版式，避免仅增加不同颜色的重复模板。

维护准则见 [CONTRIBUTING.md](CONTRIBUTING.md)。
