# Agent Upgrade Changelog (Audit Upgrade v1.1.0)

## Critical Documentation Additions

- Added `agent/README.md`: Master system map and mission statement.
- Added `agent/HOW_TO_USE.md`: Operational manual for sub-agents.
- Added `agent/QUICKSTART_CHECKLIST.md`: Rapid onboarding guide.

## System Layer Enhancements

- **Context Management**: Updated `agent/00_system/08_context_management.md` with modular loading rules.
- **Prompt Router**: Rebuilt `agent/00_system/11_prompt_router.md` as an orchestration hub.
- **Glossary**: Refreshed `agent/00_system/05_glossary.md` with upgraded terminology.

## Profile Expansion

- Added `agent/03_profiles/profile_devops_engineer.md`.
- Added `agent/03_profiles/profile_ux_reviewer.md`.

## Workflow Upgrades

- **Intake**: `agent/04_workflows/01_intake_and_context_build.md` (Added stack detection & extraction).
- **Planning**: `agent/04_workflows/05_milestones_and_backlog.md` (Added MoSCoW & Risk Assessment).
- **Implementation**: `agent/04_workflows/06_feature_implementation_loop.md` (Atomic dev loop & gate enforcement).
- **Testing**: `agent/04_workflows/07_testing_and_validation.md` (Added Docker/CI local validation).
- **Security**: `agent/04_workflows/08_security_review.md` (Added secret scrubbing & threat modeling).
- **Release**: `agent/04_workflows/10_release_process.md` (Added versioning policy & rollback).

## Gate & Skill Hydration

- **New Gates**: `gate_global_build.md`, `gate_performance.md`, `gate_accessibility.md`.
- **Upgraded Gates**: `gate_global_quality.md`, `gate_global_security.md`, `gate_python.md`.
- **Upgraded Skills**: `skill_unit_tests`, `skill_integration_tests`, `skill_milestone_planning`, `skill_risk_register`, `skill_dependency_audit`, `skill_generate_project_map`, `skill_extract_context`, `skill_change_log`, `skill_secrets_handling`, `skill_release_tagging`, `skill_prompt_routing`.
- **New Skills**: `skill_git_hygiene`, `skill_rollback_planning`, `skill_repo_health_check`, `skill_issue_extraction`.

## Template Improvements

- **Feature Spec**: `agent/07_templates/feature/FEATURE_SPEC.md`.
- **Test Spec**: `agent/07_templates/feature/TEST_SPEC.md`.
- **SRS Index**: `agent/07_templates/srs/SRS_INDEX.md`.
- **Acceptance Criteria**: `agent/07_templates/srs/11_acceptance_criteria.md`.
- **Go/No-Go**: `agent/07_templates/release/GO_NO_GO_CHECKLIST.md`.
- **Release Notes**: `agent/07_templates/release/RELEASE_NOTES.md`.
- **RCA**: `agent/07_templates/feature/RCA_TEMPLATE.md` (New).
- **Mermaid**: `agent/07_templates/diagrams/ARCH_OVERVIEW.mermaid.md`.

## Consistency & Hygiene

- Standardized all internal links using root-relative `agent/` paths.
- Cleaned up `stack_rules` naming (e.g., `python_rules.md`).
- Removed 20+ redundant placeholder files.
