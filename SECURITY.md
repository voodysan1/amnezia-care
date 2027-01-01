# Security and privacy

Amnezia Care is an experimental troubleshooting tool. Windows repair mode can modify the system hosts file; use `-DiagnoseOnly` for initial investigation.

## Reporting vulnerabilities

For non-sensitive bugs, use the repository issue tracker. If GitHub private vulnerability reporting is enabled, use the repository's Security tab to report sensitive findings privately. Otherwise open an issue requesting a private contact channel without including vulnerability details or secrets.

## Sensitive data

Do not publish raw diagnostic reports, credentials, SSH keys, access tokens, VPN client configurations, private endpoints, personal data or unredacted logs. Review any output before sharing it. Diagnostic reports are intended to remain local.

Only run remote checks on systems you own or have explicit permission to administer. Do not disable TLS verification or security controls to troubleshoot connectivity.

## Known limitations

The Windows installer workflow has not yet been fully verified; Windows repair/rollback needs fixture-based and real-system validation. The Linux collector may show addresses, routes and firewall rules. A successful HTTPS probe is not evidence that an application works end to end.

No formal security audit is claimed.
