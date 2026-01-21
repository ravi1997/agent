# Routing Hints

**System**: Fast-Track Resolver  
**Purpose**: Map symptoms to known solutions (Skills or KIs)

---

## Usage

When identifying an issue type/error, check this table for a recommended path.

---

## Hint Map

| Symptom / Keyword | Root Cause (Likely) | Recommended Action / Skill / KI |
|---|---|---|
| `open ... no such file` | File path incorrect | Check absolute path usage |
| `npm install` slow/hangs | Network/Registry | Use `skill_manage_dependencies` with audit |
| `docker build` fails context | Missing .dockerignore | Check `gate_global_docker` & add ignore |
| `pnpm` not found | Missing Corepack | Install pnpm via corepack enable |
| `Module not found` (Monorepo) | Hoisting/Linking | Check `multi_stack_rules.md` |
| `Error: Manifest not found` | Path mismatch | See `KI-20260121-manifest-loc` |
| `Rules overload` | Too many files read | See `KI-20260121-rules-overhead` |
| `React` import error | Vite config | See `stack_rules/react_rules.md` |
| `security scan failed` | Secrets or Vulns | Run `gate_global_security` remediation |

---

## Adding Hints

1. If an issue occurs > 3 times, add a hint here.
2. Link to a specific Skill or Known Issue if possible.
