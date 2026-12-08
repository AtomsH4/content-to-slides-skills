# Contributing

Add a template only when it offers a useful new content pattern, audience, or visual system.

1. Inspect the original source and license. Record the exact page and file URLs. If redistribution is unclear, add a link to the catalog instead of bundling the file.
2. Open the `.pptx` or `.potx`; confirm it is a valid PowerPoint package. For `.pptx`, confirm that required text, charts, and diagram elements can be edited as native objects.
3. Render and inspect representative pages, including a cover, chart/data page, and dense text page. Check font substitution, contrast, clipping, and alignment.
4. Add a row to `skills/content-to-slides/references/template-catalog.md` and an entry to `skills/content-to-slides/references/templates.json`. Record an honest limitation and the original SHA-256.
5. Run `python3 scripts/validate_catalog.py`. For workflow changes, test the skill on at least one prose input and one numeric input, then inspect the actual PPT or HTML output.

Keep source credit in `THIRD_PARTY_NOTICES.md`. Changes to a third-party template must be recorded there and in the catalog.
