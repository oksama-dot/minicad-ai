# MiniCAD AI

**用自然语言做 CAD：把一句话需求变成可核验的参数化模型规格。**
*AI-powered natural-language CAD: turn a prompt into a verifiable parametric model spec.*

MiniCAD AI 是一个早期开源项目，探索如何用大模型（以 MiniMax 模型为目标接入对象）理解零件需求、生成结构化的参数化建模规格，再由确定性程序校验尺寸、导出给 FreeCAD 等 CAD 工具建模。人负责提出要求、查看模型和确认结果，AI 负责把模糊描述翻译成精确参数。

## 为什么做这个

传统 CAD 的门槛在操作：命令、约束、特征树。很多真实需求其实一句话就能说清——「做一个 80×50×6mm 的安装板，四角各一个直径 5mm 的通孔」。MiniCAD AI 想验证一条流水线：

```
自然语言需求 / 参考图纸
        │  大模型理解意图、补齐参数、提出澄清问题
        ▼
参数化模型规格（JSON，见 examples/）
        │  确定性校验：尺寸为正、单位统一、特征完整
        ▼
CAD 建模（FreeCAD 等）→ STEP / STL 导出 → 人工核验
```

关键原则：**模型只产出规格，不直接产出几何**。规格是可读、可改、可版本管理的文本；尺寸对不对由程序校验和人来确认，而不是靠模型「感觉」。

## 当前状态

早期原型（v0.1）：

- ✅ 参数化模型规格格式（JSON Schema：`spec.schema.json`）与示例（安装板、法兰）
- ✅ 规格校验器：检查必填字段、单位与尺寸合法性（`src/minicad_ai/spec.py`，零依赖，含单元测试）
- ✅ 规格生成提示词：计划 → 提问澄清 → 规格草稿（`prompts/spec-generator.md`）
- ✅ 架构与参考资料：两段式生成、受限建模后端、安全边界（`docs/ARCHITECTURE.md`、`docs/REFERENCES.md`）
- 🚧 MiniMax 模型接入：自然语言 → 规格草稿 + 澄清问题
- 🚧 FreeCAD 建模后端：规格 → 实体 → STEP/STL
- 🚧 三维预览与尺寸标注核验

## 快速开始

校验一个模型规格：

```bash
python3 -m src.minicad_ai.spec examples/bracket.spec.json
# OK: bracket (mm) — 5 features
```

规格示例（节选）：

```json
{
  "name": "bracket",
  "units": "mm",
  "features": [
    {"type": "box", "size": [80, 50, 6]},
    {"type": "hole", "diameter": 5, "position": [10, 10], "through": true}
  ],
  "export": ["STEP", "STL"]
}
```

## 路线图

见 [docs/ROADMAP.md](docs/ROADMAP.md)。

## 说明

- 本项目与 MiniMax 官方无隶属关系；MiniMax 是计划接入的模型服务商之一。
- 几何有效与尺寸校验不等于结构强度或加工可行性验证；制造前请由专业人员复核。
- License: MIT
