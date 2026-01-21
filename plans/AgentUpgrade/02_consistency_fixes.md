# Phase 2: Consistency Fixes

## Standardized Files

- Renamed `agent/11_rules/stack_rules/python.md` -> `agent/11_rules/stack_rules/python_rules.md`.
- Renamed `agent/11_rules/stack_rules/javascript.md` -> `agent/11_rules/stack_rules/javascript_rules.md`.
- Removed placeholder `agent/11_rules/stack_rules/python_rules.md`.

## Fixed Broken Links

- `agent/00_system/03_decision_policy.md`: Pointed to `agent/05_gates/enforcement/gate_failure_playbook.md`.
- `agent/00_system/06_templates_index.md`: Fixed all template paths to be root-relative and correct.

## Bulk Link Standardization

- Automatically updated relative links across the entire `agent/` folder to use `agent/` prefix.
- Affected ~57 files.

## Workflow Upgrades

- **Feature Loop**: `agent/04_workflows/06_feature_implementation_loop.md`
  - Added explicit Input/Output contracts.
  - Added explicit State Update requirements.
  - Added explicit Mandatory Gates.
  - Referenced specific Skill files instead of directories.

## Entrypoint Updates

- Verified that `agent/01_entrypoints/` now uses root-relative paths for all workflow and scenario routing.
