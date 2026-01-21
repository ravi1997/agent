# Data Model Map

## persistent State

Stored in `agent/09_state/*.md`.

| Entity | File | Schema Highlight |
|---|---|---|
| **Project State** | `PROJECT_STATE.md` | Phase, Current Task, Blockers |
| **Test State** | `TEST_STATE.md` | Pass/Fail Counts, Last Run |
| **Backlog** | `BACKLOG_STATE.md` | Feature List, Priorities |
| **Known Issue** | `14_known_issues/KI-*.md` | Symptom, Root Cause, Fix |

## Ephemeral Artifacts

Stored in `plans/`.

| Entity | Directory | Description |
|---|---|---|
| **SRS** | `plans/SRS/` | Requirements doc |
| **Architecture** | `plans/Architecture/` | System design |
| **Feature Plan** | `plans/Feature/` | Implementation details |
| **DevOps Report** | `plans/DevOps/` | CI/CD config details |
