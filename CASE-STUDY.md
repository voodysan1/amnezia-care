# Case study: diagnosing slow AI-service connections through a VPN

The original notes in this repository contained damaged character encoding. This replacement records what can be verified from the current tools; it does not claim that previously reported timings or performance improvements have been independently reproduced.

## Symptoms

A site may respond to a TCP connection yet have slow or failed HTTPS requests. DNS resolution, local hosts overrides, TLS and application-level behavior must be investigated separately.

## Investigation

1. Collect Windows network adapters, routes, DNS, proxy settings and TLS-related configuration in diagnostic mode.
2. Compare HTTPS probes with system resolution and, when available, DNS answers from the VPN adapter.
3. Inspect matching local hosts overrides; do not assume DNS or VPN configuration is the cause without evidence.
4. On an authorized Linux host, inspect network interfaces, route tables, firewall rule order and relevant Docker containers.
5. Keep reports local; redact identifying network information before reporting a bug.

The Windows script includes a restricted hosts repair path, backup and rollback. This path and the installer require further validation before a stable release. A successful HTTPS probe is not a guarantee of application availability or subscriber throughput.

See the README for safe usage. Historical source notes remain in Git history.
