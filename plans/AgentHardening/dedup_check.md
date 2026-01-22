# Dedup Check and Plan (Add-On)

## 1. Existing Content Analysis (Current State)

- `agent/15_tech_hard_cases/`: Exists with `docker.md` and `INDEX.md`. Other tech files missing; new content must append with "Extended Cases (Add-On)" if touching existing docs.
- `agent/16_recovery_playbooks/`: Exists with `docker_recovery.md` only. Additional tech playbooks will be new files.
- `agent/17_caveats/`: Exists with `docker_caveats.md` only. Additional caveats will be new files; Docker updates should append add-on section.
- `agent/18_diagnostics/`: Exists with `docker_diagnostics.md` only. Additional diagnostic bundles will be new files; Docker updates should append add-on section.
- `prompts/hard_cases/`: Exists with `docker_hard_cases.txt` only. Additional prompts will be new files; Docker prompt to be extended without duplicating existing entrypoints.
- `agent/12_checks/checklists/`: No C++/Python/Flutter/Static Web addon checklists yet—safe to add new addon checklists.
- `agent/11_rules/stack_rules/`: No `python_flask_addon.md` present—safe to add new file.
- `agent/14_known_issues/ROUTING_HINTS.md`: Exists; must append new signatures without removing existing entries.

## 2. Overlap Checks

- Docker materials already cover ~first 10 hard cases and recovery steps; new Docker content must be appended under an "Extended Cases (Add-On)" section to avoid duplication.
- No existing GitHub/C++/CMake/Java/Python/Flask/Flutter/Static Web hard-case, recovery, caveat, or diagnostic files—safe to create fresh with required format.
- Prompt index `prompts/README.md` does not list hard_cases group yet—will append new section rather than rewrite.
- Gate/Rule indexes exist; add links only, preserving existing entries.

## 3. Execution Plan (Add-On)

1. Append Docker add-on sections; create missing tech files for hard cases, recovery playbooks, caveats, diagnostics, prompts, and checklists.
2. Add new rules/checklists and routing hints; update all indexes/templates per instructions.
3. Run validation (file existence, non-empty, link sanity) and record results.

## 4. Conclusion

The repo already has Docker seed content and indexes; all other tech assets are absent. Proceed with additive updates only, appending "Extended Cases (Add-On)" where modifying existing Docker docs and ensuring no existing content is overwritten.
