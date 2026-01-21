# Recommended Roadmap

## Phase 1: Hardening (Weeks 1-2)

- [ ] Move `AGENT_MANIFEST.md` to `agent/` to match structure.
- [ ] Create a "Prompt Test Suite" (Inputs -> Expected Outputs).
- [ ] Refine `08_context_management.md` to be stricter about what to read.

## Phase 2: Automation (Weeks 3-4)

- [ ] Build `agent-cli` (Python/Rust) to run the `issue_fix_loop` automatically.
- [ ] Implement a local vector DB for `14_known_issues` retrieval.

## Phase 3: Scaling (Month 2+)

- [ ] Multi-Agent Runtime (using a framework like AutoGen or LangChain) to spawn actual parallel agents.
