# Docker Rules

1. **Deterministic Builds**: Always tag base images (e.g., `node:18-alpine` not `node:latest`).
2. **Non-Root User**: Dockerfile should switch to a non-root user (e.g., `USER node`) where possible.
3. **Layer Caching**: Copy `package.json`/`requirements.txt` before source code to maximize caching.
4. **No Secrets**: NEVER build secrets into the image. Use build args or env vars at runtime.
5. **Multi-Stage**: Use multi-stage builds for compiled languages to keep images small.
