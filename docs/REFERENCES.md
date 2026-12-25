# References

MiniCAD AI 的设计参考了以下公开工作，思路用自己的话概括，代码为原创实现。

## 同类产品与插件

- **dsh-minicad（MiniCAD for DeepSeek Harness）** — https://dshuniverse.com/plugins/dsh-minicad
  用自然语言或参考图纸对话建模，在三维画布里核验，支持改尺寸、钣金折弯检查、STEP/STL 导出与在外部 CAD 打开；同时提醒几何/尺寸检查不等于强度或加工可行性验证。启发：人负责提要求、看模型、确认结果的分工，以及核验环节不可省。
- **dsh-cad** — https://github.com/LAU-MARS/dsh-cad
  DeepSeek Harness 的 CAD 插件，内嵌 2D/3D 查看器与参数化建模工具族，agent 逐步建模并检查几何。启发：建模工具应是受限的工具族，而不是任意代码执行。
- **freecad-mcp (neka-nat)** — 社区 MCP 服务器，让 AI 助手创建/编辑 FreeCAD 模型、运行 Python、做 FEM 分析；其 Restricted Mode 只允许基本实体与指定目录、禁用任意 Python。启发：MiniCAD AI 的建模后端默认走受限工具面，任意代码执行必须显式开启。

## Text-to-CAD 研究

- **CAD-HLLM**（ACML 2025）— 把生成拆成两阶段：先由 Plan Generator 推断高层建模计划，再由 Parameter Completor 结合原文与计划补齐精确参数，并用集成打分选候选。启发：MiniCAD AI 采用「计划 → 规格」两段式，而不是一步到位。
- **CAD-Coder** — https://arxiv.org/html/2505.19713
  把 text-to-CAD 重述为生成 CadQuery 脚本，用几何奖励与格式奖励做强化学习，并强调生成结果可直接做几何校验。启发：中间表示必须可执行、可校验。
- **Text2CAD-Bench** — https://arxiv.org/html/2605.18430
  600 个分级任务的诊断基准：基础任务无效输出率低，高级任务显著升高，执行失败多源于建模状态管理与 API 落地。启发：校验与失败回退是一等公民，复杂零件要分级推进、先问清再建模。
- **FutureCAD** — https://ar5iv.labs.arxiv.org/html/2603.11831
  LLM 生成可执行 CadQuery 程序，并用自然语言查询定位 B-Rep 几何图元。启发：引用已有几何（边、面）时用语义查询而不是裸 ID。

## 模型接入

- **MiniMax API Platform** — https://platform.minimax.io/
  计划接入的模型服务：用 MiniMax 模型做意图理解、计划生成与规格草稿。接入方式（OpenAI 兼容 / Anthropic 兼容端点、模型 ID）以平台官方文档与控制台实际显示为准，接入时再核对，不在此写死。
