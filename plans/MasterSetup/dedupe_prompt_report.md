# Dedupe Prompt Report

## 1. Prompt Created

- `prompts/github_sync/dedupe_issues_safe.txt`.

## 2. Safety Mechanisms

- **Canonical Selection**: Prefers oldest or most active issue.
- **Data Preservation**: Comments info to Canonical before closing.
- **Non-Destructive**: Uses `close`, never `delete`.

## 3. Usage

- Run periodically to keep the backlog clean.
