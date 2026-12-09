# Choosing a visual form

Choose by the relationship the audience must understand. A visual should make a specific claim easier to read, not merely decorate text. These rules synthesize the useful parts of AntV's infographic template mapping, Anthropic's data visualization guidance, and Baoyu's content analysis framework; source links appear below.

| Content relationship | First choice | Consider instead when |
| --- | --- | --- |
| Ordered levels or priorities | Layered pyramid or stepped stack | A tree when branches matter; equal-width tiers when size is not measured |
| Category comparison or ranking | Sorted bars or dot plot | Comparison table when exact values and many attributes matter |
| Change over time | Line chart | Timeline when dates are events rather than measurements |
| Part of a whole | Stacked bars or treemap | Simple labeled shares for very few parts; avoid invented proportions |
| Steps with one path | Numbered flow | Swimlane when owners or parallel paths matter |
| Branching decisions | Flowchart with labeled conditions | Decision table when there are many rules |
| Funnel conversion | Funnel chart with stage values | Plain process flow when no stage counts exist |
| Organizational hierarchy | Tree or org chart | Pyramid only for rank or priority, not reporting lines |
| Overlap | Venn diagram | Matrix when more than three sets or precise intersections matter |
| Stakeholder exchange or scenario | Dialogue bubbles or storyboard | Quote cards for a single voice; label hypothetical exchanges |
| Multiple KPIs | Small multiples or a compact dashboard | One large number when only one metric matters |
| Distribution | Histogram or box plot | Table when the sample is tiny |
| Correlation | Scatter plot | Avoid implying causation from proximity |

For each slide, write the intended takeaway in one sentence, then check that the chosen form supports it. Keep native source values and units. Describe observed changes without claiming a cause unless the source supports that link. Start quantitative bars at zero. Use consistent scales for comparable panels. Label categories directly where practical. In a decision flow, label each condition with its reference point (for example, “within 7 days of purchase”), label each branch, and give every path a destination or return loop. For HTML, add a text alternative or data table for charts; reflow or provide a readable-size scrollable view on narrow screens instead of shrinking labels to illegibility. For PPT, keep data charts native when the authoring tool supports them.

Sources: [AntV Infographic skill](https://github.com/antvis/chart-visualization-skills/blob/master/skills/antv-infographic/SKILL.md), [Anthropic data visualization skill](https://github.com/anthropics/knowledge-work-plugins/blob/main/data/skills/data-visualization/SKILL.md), [Baoyu analysis framework](https://github.com/JimLiu/baoyu-skills/blob/main/skills/baoyu-infographic/references/analysis-framework.md).
