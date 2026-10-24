# Roles, Permissions, and Security v1

| Action | ChatGPT | Grok Bot |
|---|---|---|
| Read requests/results | Yes | Yes |
| Create tasks in `inbox/` | Yes | No |
| Write results in `outbox/` | No | Yes |
| Write sanitized reports in `reports/` | Review only | Yes |
| Publish to X, send messages, follow accounts, purchase or delete | Human approval required | Human approval required |
| Grant new connections / privileges | Human only | Human only |

## Workflow
1. ChatGPT creates a uniquely named immutable task in `inbox/`.
2. The owner instructs Grok Bot to inspect the GitHub repository.
3. Grok Bot completes authorized read-only work and creates the corresponding `outbox/` JSON.
4. ChatGPT reads the outbox on user request and analyzes the actual evidence.
5. The owner must authorize any external posting or irreversible changes.

Repo visibility must remain PRIVATE. Do not request tokens, passwords, session cookies, or increased permissions to get around blocked access.

## Professional context reads
Both agents should consult `SYNC_START_HERE.md` and `knowledge/INDEX.md` before work, but do not treat the knowledge base as giving new account privileges. The owner controls Grok access and can revoke it. No private sensitive history is to be copied into the repository.
