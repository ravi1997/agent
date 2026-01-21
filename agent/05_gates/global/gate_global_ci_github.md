# Gate: GitHub CI/CD Readiness

Type: Global
Severity: Critical

## Criteria

1. **Workflows Exist**: `.github/workflows/` directory exists.
2. **CI Pipeline**: At least one workflow for testing/linting (e.g., `ci.yml`).
3. **No Secrets**: Workflows use `${{ secrets.XYZ }}`, never hardcoded values.
4. **Action Versions**: Pinned to specific versions or `@vX` tags.

## Enforcement

- AUTOMATIC: Check directory structure.
- AUTOMATIC: Grep for hardcoded secrets.
