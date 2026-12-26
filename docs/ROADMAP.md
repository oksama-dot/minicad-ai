# Roadmap

定位（2026-12-26 重新校准）：服务不懂 CAD、但有看图和简单标识需求的人。先读懂，再标识；建模不是近期目标。

## v0.1 — Spec first (done, legacy)
- [x] Parametric model spec format (JSON + JSON Schema) + example parts
- [x] Deterministic spec validator (zero dependencies) + unit tests
- [x] Spec-generator prompt (plan → clarifying questions → spec draft)
- [x] Architecture notes and references

## v0.2 — Read the drawing (tablet-first web app)
- [ ] PWA web app sized for tablets: runs in Android and HarmonyOS tablet browsers, installable to home screen; no app-store build needed to validate
- [ ] Upload a drawing image/PDF; vision model identifies title block, parts, dimensions, symbols
- [ ] Plain-language explanation: what it is, key sizes, what to watch out for
- [ ] Every claim points back to a location on the drawing; uncertain reads are flagged, never invented

## v0.3 — Mark it up
- [x] Symbol library catalog: 10 categories, 37 plain-language marks, weak-current first (network/wireless incl. Wi-Fi AP, video surveillance cameras, access & intercom, room & points) plus general markup (`symbols/catalog.json`, see `symbols/README.md`); weak-current devices auto-number by prefix (AP-01, CAM-01, …)
- [ ] One-tap add from the symbol library: pick a mark, tap the drawing to place it, drag to adjust, double-tap to edit text; numbering auto-increments
- [ ] AI-suggested marks chosen only from the symbol library, pre-placed for the user to accept, move, or delete
- [ ] Export the annotated drawing (image/PDF)

## v0.4 — Hand it over
- [ ] Export a structured list (parts / dimensions / notes) as a table
- [ ] Side-by-side original vs annotated view; versioned saves

## Later — native tablet apps
- [ ] Flutter build for Android tablets (APK) once the PWA validates the workflow
- [ ] HarmonyOS tablet build via the OpenHarmony SIG Flutter branch (HarmonyOS NEXT cannot install Android APKs, so it is a separate build from the same Dart codebase; plugin support to be verified)
- [ ] Stylus-first markup if native builds happen; ArkTS rewrite only if Flutter-on-Harmony proves insufficient
- [ ] DWG/DXF direct parsing for exact geometry and text
- [ ] Natural-language modelling spec generation (the original v0.1 direction)
- [ ] MCP server so coding agents can drive MiniCAD AI directly
