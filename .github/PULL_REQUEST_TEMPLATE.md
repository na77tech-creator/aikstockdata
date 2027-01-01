## Summary

<!-- Briefly describe what this PR changes and why. -->

## Checklist

- [ ] No hardcoded volatile stock/ticker counts (references `index.json` if needed)
- [ ] Handles `null` / `None` safely (prints `"n/a"` for missing values, preserves real `0`)
- [ ] Sends a descriptive `User-Agent` header for HTTP requests (recommended; default UA is no longer blocked)
- [ ] No API keys, tokens, credentials, or `.env` files committed
- [ ] Syntax/smoke checks passed (`git diff --check` + script checks)
- [ ] Preserves MIT code vs `aiksd-public-1.2` non-commercial data attribution rules
