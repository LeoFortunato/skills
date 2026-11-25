---
name: tailscale-windows
description: "Set up or troubleshoot private access from Windows-hosted web apps, APIs, dashboards, or files through an existing Tailscale network. Use for Serve, MagicDNS, grants, or connectivity; do not use for public publishing unless explicitly requested."
---

# Tailscale on Windows

Use Windows PowerShell and the existing company tailnet. Do not assume its name, access policy, hostnames, accounts, or application stack.

## Workflow

1. Identify the content or application, its Windows host, local port or directory, intended users, and whether it must remain available after sign-out or reboot. Inspect existing configuration before changing it.
2. Choose the simplest private route: serve a static directory directly, or run a web application on `127.0.0.1` and proxy it with Tailscale Serve. Read [Windows web hosting](references/windows-web-hosting.md) for setup and checks.
3. Verify commands against `tailscale serve --help` on the host and the current [Serve documentation](https://tailscale.com/docs/reference/tailscale-cli/serve) before executing or prescribing unfamiliar flags.
4. Check local response, Serve status, and access from a second tailnet device. Record the actual URL, host, startup method, and access rule used.
5. For connectivity failures, check `tailscale status`, `tailscale ping <host>`, local application health, Serve status, and the tailnet policy in that order.

## Security

> **Security: network membership may permit broad access.** A new tailnet can start with an allow-all policy. Confirm who should reach the application and whether it contains sensitive data before writing access rules or publishing its URL.

- MUST use Serve for private publishing; use Funnel only when the user explicitly requests public internet access.
- MUST keep the backend on loopback (`127.0.0.1`) when Serve proxies it, unless the user has a documented need for another interface.
- MUST inspect the current tailnet policy before editing it. Prefer grants for new rules, preserve unrelated rules, and limit access to the intended users and ports.
- NEVER treat tailnet access alone as application authorization for sensitive or user-specific data. Confirm the application's authentication and data model.
- NEVER place auth keys, API keys, or credentials in the skill, commands, logs, or repository.

## Completion check

- [ ] Windows host and application remain available for the required operating period.
- [ ] Local application or static content responds.
- [ ] Only intended tailnet users can reach the Serve URL.
- [ ] Application authentication and data permissions are appropriate.
- [ ] URL, host, startup method, and rollback command are documented.
