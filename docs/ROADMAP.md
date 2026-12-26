# Roadmap

定位（2026-12-26 重新校准）：服务不懂 CAD、但有看图和简单标识需求的人。先读懂，再标识；建模不是近期目标。

## v0.1 — Spec first (done, legacy)
- [x] Parametric model spec format (JSON + JSON Schema) + example parts
- [x] Deterministic spec validator (zero dependencies) + unit tests
- [x] Spec-generator prompt (plan → clarifying questions → spec draft)
- [x] Architecture notes and references

## v0.2 — Read the drawing
- [ ] Upload a drawing image/PDF; vision model identifies title block, parts, dimensions, symbols
- [ ] Plain-language explanation: what it is, key sizes, what to watch out for
- [ ] Every claim points back to a location on the drawing; uncertain reads are flagged, never invented

## v0.3 — Mark it up
- [ ] Simple annotations on the drawing: circles, numbers, text notes
- [ ] AI-suggested labels the user can accept, edit, or delete
- [ ] Export the annotated drawing (image/PDF)

## v0.4 — Hand it over
- [ ] Export a structured list (parts / dimensions / notes) as a table
- [ ] Side-by-side original vs annotated view; versioned saves

## Later
- [ ] DWG/DXF direct parsing for exact geometry and text
- [ ] Natural-language modelling spec generation (the original v0.1 direction)
- [ ] MCP server so coding agents can drive MiniCAD AI directly
