# GitHub Actions Rules

1. **Least Privilege**: Token permissions should be minimal (`permissions: contents: read`).
2. **Concurrency**: Use `concurrency` groups to cancel outdated runs on PRs.
3. **Steps timeout**: Always set `timeout-minutes` on jobs to prevent stalled runners from burning minutes.
4. **Hash Pinning**: For 3rd party actions, prefer using SHA hash for immutable security ?? (Optional but recommended).
5. **No Debug Printing**: Do not echo secrets or dump env contexts in production logs.
