# Roadmap

## v0.1 — Spec first (current)
- [x] Parametric model spec format (JSON + JSON Schema) + example parts
- [x] Deterministic spec validator (zero dependencies) + unit tests
- [x] Spec-generator prompt (plan → clarifying questions → spec draft)
- [x] Architecture notes and references (text-to-CAD research, dsh-minicad, freecad-mcp)

## v0.2 — Language in
- [ ] MiniMax model integration: natural-language request → spec draft
- [ ] Clarifying questions when dimensions or constraints are missing
- [ ] Reference-drawing input (image) → spec draft

## v0.3 — Geometry out
- [ ] FreeCAD backend: spec → solid → STEP/STL export
- [ ] Dimension checks against the spec after building

## v0.4 — Verify in 3D
- [ ] Browser 3D preview with measurement annotations
- [ ] Parameter tweaks via generated controls, versioned saves

## Later
- [ ] Sheet-metal bend/unfold checks
- [ ] Multi-part assemblies and interference checks
- [ ] MCP server so coding agents can drive MiniCAD AI directly
