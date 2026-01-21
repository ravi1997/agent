# Gate: Docker Readiness

Type: Global
Severity: Critical

## Criteria

1. **Dockerfile Exists**: Must be present in root.
2. **Dockerfile Valid**: `docker build .` passes or syntax check passes.
3. **Compose Exists**: `docker-compose.yml` present for local dev.
4. **Ignore File**: `.dockerignore` exists and includes sensitive files/heavy folders.

## Enforcement

- AUTOMATIC: Check file existence.
- AUTOMATIC: Verify no hardcoded secrets in Dockerfile.
