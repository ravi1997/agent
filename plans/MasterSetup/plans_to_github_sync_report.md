# Plans to GitHub Sync Report

## 1. Prompt Created

- `prompts/github_sync/plans_to_github_issues_live.txt`.

## 2. Functionality

- **Bi-directional-ish**: Reads local plans, writes remote issues.
- **Closing Loop**: Auto-closes GitHub issues when local plans are marked done (`[x]`).
- **Traceability**: Uses `Issue-Key` to maintain link.

## 3. Usage

- Enables "Planning as Code" where a user writes a markdown plan, and the Agent OS populates the GitHub Project automatically.
