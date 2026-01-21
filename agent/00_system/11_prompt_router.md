# Prompt Router

Determines which prompt from `prompts/` to use based on the task type.

## Routing Table

- **New App**: `prompts/by_entrypoint/new_project.txt`
- **Fix Bug**: `prompts/orchestrator/issue_fix_loop.txt` (or specialized)
- **Review**: `prompts/orchestrator/01_subagent_profile_prompts/pr_reviewer.txt`
- **Generic**: `prompts/cheatsheets/prompt_selector.md` logic.
