# Home

This documentation explains SOC Automation for new users, operators, portfolio reviewers, and maintainers.

## Current release status

- Runtime: **v5.27.0**
- Manager/TUI: **v1.27.11**
- Full Installer: **v5.27.0-r2**
- Channel: **Stable**
- Default-root acceptance: **PASS**
- Custom-root acceptance: **PASS**

## Recommended reading path

1. Read **Portfolio Overview** to understand the problem space.
2. Read **Architecture** to understand the control plane, data plane, state, and integrations.
3. Follow **Complete Installation** for package verification, default/custom roots, configuration, and commissioning.
4. Study **TUI Reference** before starting services or enabling automatic actions.
5. Use **Daily Operations**, **Runbooks**, and **Troubleshooting** during operation.
6. Review **Security**, **Validation**, **Known Issues**, and **Version History** before upgrades or releases.

## Main flow

```text
Jira intake
→ assignment and persistent lock
→ feature snapshot
→ SIEM evidence (when effective ON)
→ deterministic sanitization
→ Local AI residual detection
→ privacy gate
→ Gemini analysis (when allowed)
→ policy decision
→ Jira / SIEM / Telegram
→ audit, history, and health
```

> Uncertainty, identity mismatch, privacy failure, or partial state must end in manual review rather than automatic closure.
