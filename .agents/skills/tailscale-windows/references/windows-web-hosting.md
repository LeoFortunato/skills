# Host a private web application on Windows

Use this reference when building or deploying a site, dashboard, or API on a Windows computer already connected to the company's tailnet. The computer must stay powered on and connected for the service to remain available.

## Choose the server

| Workload | Windows host | Tailscale endpoint |
| --- | --- | --- |
| Static HTML/CSS/assets | Existing directory with an `index.html` | Serve the directory directly |
| Web application or API | App's existing HTTP server bound to `127.0.0.1:<port>` | Serve proxies the local port |

For a new dynamic application, select a Windows-compatible production server appropriate to its actual stack. Do not use a temporary development server as an unattended production service. Arrange automatic startup using the application's Windows Service integration or a reviewed Task Scheduler task; `tailscale serve --bg` persists only the Serve configuration, not the application process.

## Set up with PowerShell

1. Confirm Tailscale is connected: `tailscale status`. Open an elevated PowerShell for Serve setup if required by the Windows installation.
2. For a web application, start it on `127.0.0.1:3000` (replace the example port), then check `Invoke-WebRequest http://127.0.0.1:3000`. Do not expose the backend on `0.0.0.0` merely to make Serve work.
3. Publish the selected target privately:

   ```powershell
   tailscale serve --bg 3000
   # Or, for a static site:
   tailscale serve --bg 'C:\path\to\site'
   tailscale serve status
   ```

4. Use the actual `https://<host>.<tailnet>.ts.net` URL printed by Serve. Test it from a second connected device with an intended user account. Check denied access separately when restrictions are required.
5. Confirm startup after a planned sign-out or reboot: Tailscale connects, the application starts, and the URL responds. Store the host, URL, app startup mechanism, and owner in the workflow runbook.

## Access and operations

- Serve keeps the endpoint inside the tailnet and handles HTTPS. HTTPS certificates must be enabled for Serve; its setup prompt can guide an administrator through enabling them.
- Review the existing tailnet policy before changing access. New tailnets may allow all devices to connect. Use [grants](https://tailscale.com/docs/features/access-control/grants) to restrict the intended source group to the host and Serve port. Do not invent group names or replace the whole policy file.
- Keep application login and authorization where data is sensitive or users have different permissions. If using Serve identity headers, ensure the backend is reachable only through loopback so clients cannot forge those headers through another route.
- If the URL fails, check local HTTP response, `tailscale serve status`, `tailscale status`, `tailscale ping <host>`, DNS name, and grants. Use `tailscale netcheck` for network path diagnostics.
- To stop an endpoint, consult `tailscale serve --help` and use the matching `off` command for the configured listener; confirm with `tailscale serve status`. Avoid `tailscale serve reset` when other endpoints share the host.

## Current official references

- [Tailscale Serve overview](https://tailscale.com/docs/features/tailscale-serve)
- [Serve CLI, flags, persistence, and removal](https://tailscale.com/docs/reference/tailscale-cli/serve)
- [Serve examples, including Windows](https://tailscale.com/docs/reference/examples/serve)
- [Access control and grants](https://tailscale.com/docs/features/access-control/grants)
