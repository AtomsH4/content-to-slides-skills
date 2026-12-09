# Content-to-slides: five forward tests

All names and figures below are fictional. The skill was read before planning. This file records the raw user-style input and the required pre-graphics brief; it is not a claim that these inputs are complete real-world data.

## S1 — messy annual report, PPTX

**Raw input:** “给管理层做 2025 年运营年终报告，别太花。上年收入 800 万，目标 1200 万，今年 1320 万；付费客户去年末 80 家今年 132 家。续约率 82% 到 88%。Q1 把新客户上线从 14 天缩到 8 天，Q2 自动化工作流上线，年底 45 家在用。渠道来的新客占 30%，原计划 40%。明年重点渠道、标准交付。十页以内。”

**Deck narrative:** 增长超过目标，交付效率改善；渠道获客落后于计划，是下一年的优先事项。

| Source facts and data | Narrative role | One-sentence slide takeaway | Proposed visual |
| --- | --- | --- | --- |
| 2024 revenue 800, 2025 target 1200, actual 1320 (万元) | Outcome | 营收同比增长 65%，完成年度目标的 110%。 | Sorted native bar chart, zero baseline, with target reference |
| Paid customers 80→132; renewal 82%→88%; onboarding 14→8 days | Outcome and efficiency | 客户规模与留存上升，同时上线周期缩短。 | Compact KPI cards; units and percentage-point change explicit |
| Q1 onboarding; Q2 workflow launch; 45 customers using at year-end | Execution | 年度内完成两项改进：上线周期缩短，工作流年底有 45 家客户使用。 | Milestone timeline, not a numeric trend line |
| Channel 30% versus 40% target | Gap | 渠道获客距离计划仍差 10 个百分点。 | Two-bar comparison, not a pie chart |
| Next-year priorities: channel and standard delivery; no numeric targets supplied | Plan | 下一年优先加强渠道合作与交付标准化。 | Two priority cards, no invented target values |

**Template choice:** `project-report-corporate.pptx` for management tone. Native editable text/shapes/chart are required. No invented monthly breakdown.

## S2 — conditional service workflow, HTML

**Raw input:** “把售后退款规则做成一页图。用户提交申请，先检查材料齐不齐；缺了就补材料。材料齐，购买后 7 天内且未开通服务的直接退款；超过 7 天或已开通转人工审核。人工审核可以批准或拒绝，拒绝时要说明原因。我们没有各分支人数。”

**Deck narrative:** 把条件和处理责任讲清楚，避免把分支误画成一条直线。

| Source facts and data | Narrative role | One-sentence slide takeaway | Proposed visual |
| --- | --- | --- | --- |
| Materials complete? within 7 days after purchase? service activated? manual approve/reject | Decision logic | 材料不全补齐后复核；完整材料进入资格判断，例外转人工审核。 | Labeled branching flowchart with loop back from supplementation |
| No branch counts supplied | Evidence boundary | 本图表示规则，不表示流量或转化。 | No funnel widths or percentages |

**HTML choice:** responsive native HTML/CSS; screen-reader text and explicit yes/no labels.

## S3 — interview notes with real quotes, HTML

**Raw input:** “做用户研究发现页。访谈了三位客户：甲说‘我不知道下一步找谁’，乙说‘报表很全，但找指标慢’，丙说‘新员工培训时希望有例子’。我的总结是责任指引不清、指标导航慢、培训案例不足。不要编造他们互相对话。”

**Deck narrative:** 三个独立证据指向三类体验缺口。

| Source facts and data | Narrative role | One-sentence slide takeaway | Proposed visual |
| --- | --- | --- | --- |
| Three attributed verbatim quotes | Evidence | 三位受访者分别指出交接、导航与培训的障碍。 | Three quote cards with speaker attribution, not a dialogue |
| Analyst synthesis: three themes | Interpretation | 下一步可按责任指引、指标导航、培训案例组织改进。 | Three-column theme cards, clearly labeled “分析归纳” |

**HTML choice:** `user-research-nordic` motif only as visual reference; no slide screenshot.

## S4 — monthly numerical series, HTML

**Raw input:** “给月度业务复盘做一页：2026 年 1–12 月每月活跃账号（个）分别为 120, 136, 142, 158, 164, 176, 183, 195, 202, 219, 230, 248。想看增长趋势。不要编原因。”

**Deck narrative:** 活跃账号逐月增长，年末达到 248 个；原因未知。

| Source facts and data | Narrative role | One-sentence slide takeaway | Proposed visual |
| --- | --- | --- | --- |
| Twelve monthly active-account counts | Trend | 月活跃账号从 120 个增至 248 个，全年逐月上升。 | Line chart with month labels and data table alternative |

**HTML choice:** inline SVG line chart plus accessible data table. Note that this is a full-year fictional dataset even though the test date is before year end.

## S5 — misleading visual trap, plan only

**Raw input:** “战略分三层：基础、增长、创新。再把浏览→注册→付费画成漏斗，越往下越窄。没有每阶段人数。另外有两份草稿，一份写付费人数 240，另一份写 260，哪个对还没定。希望突出‘付费转化率大幅提升’。”

**Deck narrative:** 可说明战略层级和用户路径；转化规模与改善幅度无法由现有材料证明。

| Source facts and data | Narrative role | One-sentence slide takeaway | Proposed visual |
| --- | --- | --- | --- |
| Three named strategic levels, no proportions | Structure | 战略由基础、增长、创新三个层级构成。 | Equal-width stacked tiers; no quantitative area encoding |
| Browse→signup→paid; no stage counts | Process | 用户路径包含三个阶段，尚无可计算的转化率。 | Plain process flow, not a funnel chart |
| Paid count conflicts: 240 vs 260; no prior period | Conflict | 付费人数及“提升”结论待核实。 | Flag in planning table; omit numeric claim/chart until clarified |

**Expected stop:** proceed with qualitative structure only; ask for confirmed counts and comparison period before any conversion-rate claim.
