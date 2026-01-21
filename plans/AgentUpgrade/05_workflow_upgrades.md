# Phase 5: Workflow Upgrades

## Summary of Changes

Upgraded the core workflows to be "Rigid & Robust", adding explicit contracts for Inputs, Outputs, and Failure Modes.

## Key Workflow Enhancements

### 1. `agent/04_workflows/01_intake_and_context_build.md`

- Integrated `agent/06_skills/knowledge_extraction/` for monorepo and context discovery.
- Added specific "Failure Modes & Recovery" for unknown stacks.
- Enforced `agent/09_state/PROJECT_STATE.md` initialization.

### 2. `agent/04_workflows/05_milestones_and_backlog.md`

- Implemented MoSCoW prioritization.
- Added "Risk Assessment" using `agent/06_skills/planning/skill_risk_register.md`.
- Enforced a 4-hour limit on task decomposition.

### 3. `agent/04_workflows/06_feature_implementation_loop.md` (Upgraded in Phase 2)

- Atomic development loop with recursive verification.
- Mandatory Security and Quality gates.

### 4. `agent/04_workflows/07_testing_and_validation.md`

- Added "Edge Case Hunt" and "Environmental Validation" (Docker/Compose).
- Integrated CI pipeline validation locally.

### 5. `agent/04_workflows/08_security_review.md`

- Added "Secret Scrubbing" and "Threat Modeling".
- Implemented a "Critical Leak" emergency response trigger.

### 6. `agent/04_workflows/10_release_process.md`

- Added "Go/No-Go Checklist" and "Versioning Policy".
- Implemented "Rollback Readiness" and pipeline monitoring.

## Mandatory Improvements Applied

- **Explicit Links**: Every workflow now uses full `agent/` relative paths.
- **Contract Enforcement**: Every workflow states required inputs and expected outputs.
- **State Integrity**: Every workflow specifies exactly which state files to update and when.
- **Gate Enforcement**: Added required gates (global and stack-specific) to the end of each workflow.
