# Issues and Gaps

## Functionality Gaps (P1)

- **Gap-01**: No Native CLI. The OS is a passive set of files. It needs a Python/Go wrapper to be "executable" outside an IDE/Agent environment.
- **Gap-02**: Testing Framework. There is no automated way to regression test the *prompts* themselves to ensure they still work as models evolve.

## Documentation Risks (P2)

- **Risk-01**: High cognitive load. The `00_system` rules are extensive; a smaller model might ignore them.
- **Risk-02**: Context overflow. The `agent/` folder is large. Including it all in context is expensive.

## Code Quality (P3)

- **Issue-01**: Some "Example" prompts in `prompts/examples_devops` are static text and might rot if not updated.
- **Issue-02**: `AGENT_MANIFEST.md` location ambiguity (Root vs `agent/`).
