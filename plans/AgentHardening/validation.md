# Validation Report

- Hard cases: 9 files present in `agent/15_tech_hard_cases/` (sizes >0 verified via find) with add-on Issue-Key notes and prompt mapping.
- Recovery/Caveats/Diagnostics: 9 files each plus indexes created (`agent/16/17/18`), all non-empty (see find size checks).
- Prompts: 9 hard case prompts in `prompts/hard_cases/` (`wc -l` = 9).
- Checklists: Added C++, Python, Flutter, Static Web add-on checklists under `agent/12_checks/checklists/` (present in directory listing).
- Rules/Templates/Routes: Updated `agent/11_rules/rule_index.md`, `agent/05_gates/gate_index.md`, `agent/00_system/06_templates_index.md`, `agent/14_known_issues/ROUTING_HINTS.md`, and created `agent/14_known_issues/KI_HARD_CASE_TEMPLATE.md`.
- Index coverage: Created/updated indexes for hard cases, recovery, caveats, diagnostics, and prompts (README tree) referencing new assets.
- Docker add-on: Confirmed "Extended Cases (Add-On)" appended across docker hard cases/recovery/caveats/diagnostics/prompt without overwriting existing content.
