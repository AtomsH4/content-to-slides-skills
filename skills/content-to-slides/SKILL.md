---
name: content-to-slides
description: Select a visual form for prose, structured information, or data, then create an editable PowerPoint or HTML presentation using curated templates. Use for content-to-slide design, PPT template selection, infographic slides, or matching content to charts and diagrams.
---

# Content to Slides

Turn supplied content into a presentation whose visual form explains the actual relationship in the material. Preserve facts, units, sequence, and attribution. Do not infer percentages or quantitative area from prose alone.

## Workflow

1. Normalize the supplied material before drawing. Identify the audience, key question, requested output and language, and source facts with their units, dates, and attribution. Separate facts from assumptions, flag contradictory values, and ask only for missing information that affects the result. Do not invent data to complete a chart or state an unsupported cause-and-effect claim.
2. Read [visual-selection.md](references/visual-selection.md). Form a deck-level narrative, then write a one-sentence takeaway and choose one primary expression for each slide. Before making graphics, show a concise table mapping **source facts and data → narrative → each slide's takeaway → proposed visual**. Mark unsupported claims for clarification or omit them. Split unrelated relationships across slides; continue to production unless the user asks to review the plan first.
3. Read [template-catalog.md](references/template-catalog.md) only when a PowerPoint template or style reference is needed. Prefer a bundled editable template that fits the audience. A linked external template can guide visual design; acquire it from its owner when use is needed, respecting its terms.
4. Make the requested PPT or HTML with the available presentation or coding tools. In PPT, use native text, shapes, tables, and charts when editability matters. In HTML, use semantic markup and appropriate chart/diagram rendering. A bitmap illustration may support the slide but should not replace editable evidence.
5. Render the result and inspect representative slides or responsive viewports, including a narrow viewport for HTML. Correct overflow, unreadably scaled diagrams, label errors, weak contrast, and mismatches between values and graphics. Preserve the requested output language. If the renderer lacks a matching font, retain the requested-language deliverable and report the unverified rendering limit; a translated preview may help inspect layout but does not replace that deliverable.

## Routing

- For quantitative relationships, use the chart guidance in `visual-selection.md` before picking a style. A pyramid conveys ordered levels, not measured proportions unless values support the geometry.
- For narrative scenes or quotations, a dialogue layout is available; clearly attribute each speaker. A conversation graphic should not imply a real exchange when the source is a summary.
- If the user supplies a brand deck or template, use that ahead of the bundled catalog.
- If the requested output is HTML, select the expression independently of the PowerPoint catalog. Reuse a visual motif when helpful; do not embed a full slide screenshot as the page.

## Template maintenance

When curating or replacing templates, follow the repository's `CONTRIBUTING.md` and update `references/templates.json`, `references/template-catalog.md`, and `THIRD_PARTY_NOTICES.md` together. Validate source rights and render quality before bundling files. Keep metadata about external references separate from redistributed files.
