# Issue Fix Loop Report

## 1. Prompt Created

- `prompts/orchestrator/issue_fix_loop.txt`.

## 2. Capability

- **Autonomous Dev Loop**: Can run overnight to clear backlogs.
- **Full Lifecycle**: Includes Branching, PR creation, and duplicate handling.
- **Gate Enforcement**: Ensures tests pass before PR.

## 3. Integration

- Connects Orchestrator -> Subagents -> GitHub CLI -> Git -> Tests.
- The "Crown Jewel" of the Agent OS setup.
