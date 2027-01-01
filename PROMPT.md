# Development notes

Amnezia Care aims to provide portable Windows and Ubuntu network diagnostics with clear reports, limited optional repairs and a recovery path.

## Engineering priorities

- Make diagnostics explicit and non-destructive; distinguish probes from configuration changes.
- Verify Windows PowerShell compatibility, install behavior and rollback using controlled fixtures and a test machine.
- Avoid changing VPN profiles, firewall rules, server DNS, routing, QoS or security settings automatically.
- Report HTTP and TLS results separately. Do not equate an HTTP response with application availability.
- Restrict remote checks to authorized systems and avoid collecting private keys or credentials.
- Keep diagnostic output local; add tests for redaction and document all sensitive fields.
- Publish source-based reproducible releases only after testing; document known limitations honestly.

The earlier development notes had damaged character encoding and remain available in Git history. This version is a replacement summary based on the current repository, not a reconstruction of every original detail.
