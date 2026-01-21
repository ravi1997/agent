# Test Prompt Upgrade Report

## 1. Artifacts

- Created `prompts/by_entrypoint/test_only_with_github_issues.txt`.

## 2. Logic Implemented

- **Auto-Sync**: Uses `gh` CLI to bridge local test runs with remote issue tracking.
- **Deduping**: Implemented strict `Issue-Key: TEST-<hash>` logic to prevent spam.
- **State Updates**: Updates `TEST_STATE.md`.

## 3. Impact

- Turns the agent into an automated QA tester that populates the backlog without human intervention.
