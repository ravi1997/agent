# Risk Register

| ID | Risk | Severity | Mitigation |
|---|---|---|---|
| **R-01** | **User Non-Compliance**: User ignores `agent/` rules. | High | Build a CLI wrapper to enforce flows. |
| **R-02** | **Model Drift**: LLMs change behavior, breaking prompts. | Medium | Create a "Prompt Test Suite" (Golden Dataset). |
| **R-03** | **Context Limit**: Agent OS files exceed token window. | Medium | Implement strict "Context Budgeting" (Skill). |
| **R-04** | **Infinite Loops**: Review Loop never passes gates. | Low | Add "Max Retries" counter to State. |
