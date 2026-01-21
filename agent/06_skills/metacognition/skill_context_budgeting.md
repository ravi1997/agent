# Skill: Context Budgeting & Modular Activation

## Purpose

Provides a procedure for selecting the minimal necessary set of Agent OS components for a specific task to prevent context bloat and improve model performance.

## Input Contract

- **Task Domain**: (e.g., Python Implementation, Node Security Audit).
- **Current Phase**: (e.g., BOOTSTRAP, SPEC, DEV, RELEASE).

## Execution Procedure

### 1. Identify Core Set (Tier 1)

- Always include:
  - `agent/AGENT_MANIFEST.md`
  - `agent/00_system/00_principles.md`
  - `agent/09_state/PROJECT_STATE.md`

### 2. Activate Domain Context (Tier 2)

- Based on the detected **Stack** from `agent/02_detection/`:
  - **If Python**: Activate `agent/11_rules/stack_rules/python_rules.md` and `agent/05_gates/by_stack/python/`.
  - **If Node**: Activate `agent/11_rules/stack_rules/node_rules.md` and `agent/05_gates/by_stack/node/`.
  - **If C++**: Activate `agent/11_rules/stack_rules/cpp_rules.md` and `agent/05_gates/by_stack/cpp/`.
  - Repeat for all supported stacks.

### 3. Activate Workflow Context (Tier 3)

- Load exactly ONE workflow file from `agent/04_workflows/` matching the current task.
- Load exactly ONE profile from `agent/03_profiles/`.

### 4. Lazy-Load Resources

- **Skills**: Do not load the skill index. Load only the specific MD file from `agent/06_skills/` required for the current step.
- **Templates**: Load the template ONLY when the "Plan Output Contract" requires a specific file creation.

## Stop Conditions

- Total "Knowledge Base" files loaded in context must not exceed 10 MD files at a time.
- Context window usage for Agent OS rules must be < 15% of total capacity.

## Output Contract

- **Context Config**: List of active files for the current sub-agent session.
- **Budget Report**: Number of tokens/files dedicated to system logic vs. project code.

## Related Files

- `agent/00_system/08_context_management.md`
- `agent/00_system/11_prompt_router.md`
