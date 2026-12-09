# Content to Slides Skills

把原始内容转成合适的视觉表达，并交付可编辑 PowerPoint 或 HTML 的开放技能库。

首版提供 [`content-to-slides`](skills/content-to-slides/SKILL.md) skill、[选图规则](skills/content-to-slides/references/visual-selection.md)、[模板目录](skills/content-to-slides/references/template-catalog.md)和 6 个有明确来源的 PowerPoint 文件。输入可以是段落、提纲、表格或数据；skill 先判断内容关系，再选金字塔、柱状图、流程图、时间线、对话框等表达形式，最后匹配模板和输出格式。

## 使用

```bash
npx skills add AtomsH4/content-to-slides-skills --skill content-to-slides
```

也可把 `skills/content-to-slides/` 复制到 Agent 的 skills 目录。使用示例：

> 使用 content-to-slides。先输出“原始事实与数据 → 汇报主线 → 每页一句结论 → 拟采用的图形”的表格，再制作 16:9 可编辑 PPT；遇到相互矛盾的数据先指出，不要自行补齐。完成后检查每页的文字、图形和数值。内容：……

若只要网页，把“可编辑 PPT”改为“响应式 HTML”。

## 工作流与选图

即使输入是零散笔记或凌乱提示词，skill 也要求先提取事实、单位、时间和出处，区分已知信息与推测；再确定整份汇报的主线，为每页写一句结论并选择图形。制作前会展示上述规划表；只有影响结论的缺失信息才需要追问。制作后渲染检查版面和数据。

以下是 13 类关系的快速索引；何时改用其他图形、如何避免误导，见完整的[选图规则](skills/content-to-slides/references/visual-selection.md)。

| 内容关系 | 优先图形 |
| --- | --- |
| 层级或优先级 | 分层金字塔、阶梯图 |
| 类别比较或排名 | 排序柱状图、点图 |
| 数值随时间变化 | 折线图 |
| 整体与部分 | 堆叠柱状图、树图 |
| 单一路径的步骤 | 编号流程图 |
| 带条件的决策 | 分支流程图 |
| 各阶段转化 | 带阶段数值的漏斗图 |
| 组织汇报关系 | 组织结构图、树状图 |
| 集合交叠 | 韦恩图 |
| 人物交流或情境 | 对话框、故事板 |
| 多个关键指标 | 小型多图、仪表板 |
| 数据分布 | 直方图、箱线图 |
| 两个变量的相关性 | 散点图 |

## 模板来源与边界

- 5 个 `.pptx` 来自 [SlideForge](https://github.com/fanquanpp/slide-forge)，采用 MIT 许可；用途不同，版面原型相近，适合做结构化汇报的起点。
- 1 个 `.potx` 来自 [Velis](https://github.com/lrkrol/powerpoint)，作者标注 CC0；适合从 PowerPoint 母版开始自定义。
- [SlidesCarnival](https://www.slidescarnival.com/) 等外部作品只在目录中提供原始页面链接。其条款对原样分发有限制，因此仓库不镜像这些文件。
- 第三方来源、许可和修改情况见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。本仓库原创说明与脚本采用 MIT 许可；第三方素材继续遵循原许可。

## 持续迭代

每次新增模板都需记录来源页面、原始文件链接、许可、适用内容、可编辑性、页数和 SHA-256；提交前运行 `python3 scripts/validate_catalog.py`。欢迎通过 issue 或 PR 提交候选模板、具体使用场景和渲染问题。优先补充能覆盖现有目录缺口的版式，避免仅增加不同颜色的重复模板。

维护准则见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 场景实测

[2026-12-09 多场景实测](evaluations/2026-12-09/)提供 5 组零散材料、分支流程、访谈、月度数据和误导性选图输入，以及可打开的 PPTX/HTML 样稿。实测发现的因果表述、流程出口、窄屏可读性和中文字体渲染问题已记录在结果报告中。
