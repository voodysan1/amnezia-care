![Amnezia Care — diagnostics](assets/amnezia-care.svg)

# Amnezia Care

Portable diagnostics for network connectivity issues affecting ChatGPT and Claude when using AmneziaVPN on Windows, with optional read-only checks for Ubuntu and Docker hosts.

Предназначен для поиска проблем DNS, маршрутизации, HTTPS/TLS, IPv4/IPv6, прокси и файла hosts. Проект не является официальным продуктом Amnezia, OpenAI или Anthropic.

## Status / Статус

Experimental utility under development. The full Windows installer workflow has not yet been verified. Start with diagnostic mode. No performance guarantee is made.

Экспериментальная утилита: полный сценарий работы установщика на Windows ещё не проверен. Не используйте его для первого запуска.

## Safe quick start / Безопасный запуск

1. [Download the source ZIP](https://github.com/voodysan1/amnezia-care/archive/refs/heads/main.zip) and extract it.
2. Open Windows PowerShell as administrator in the extracted folder.
3. Run diagnostic mode explicitly:

```powershell
powershell.exe -NoProfile -File .\Care.ps1 -DiagnoseOnly
```

If your execution policy blocks the downloaded script, review its contents before deciding whether to allow execution; do not lower system-wide policy. Requirements: Windows PowerShell 5.1+, curl.exe; OpenSSH client only for optional remote checks.

Diagnostic mode collects local reports and performs HTTPS/DNS probes; it does not edit hosts. It may prompt for an optional SSH destination; press Enter to skip if no saved destination exists. If a destination was saved previously, the tool can perform remote checks using it.

Reports are stored in `%LOCALAPPDATA%\AmneziaCare\reports`. They may contain network identifiers and other private details. Never upload raw reports to public issues.

## Repair and recovery / Исправление и откат

Running without `-DiagnoseOnly` may comment out selected hosts entries after connectivity tests. The tool saves a backup and attempts rollback if post-checks fail. This is not a general-purpose DNS, firewall or VPN repair tool. Review the proposed behavior and source code before using repair mode.

To restore a backup produced by the tool, run from an administrator PowerShell and replace the placeholder with your actual backup name:

```powershell
.\Care.ps1 -Restore "$env:LOCALAPPDATA\AmneziaCare\backups\hosts-ID.backup"
```

The Start.cmd launcher and the installer now explicitly request diagnostic-only mode, not hosts repair. The installer remains experimental and requires full Windows validation before routine use.

## Optional Linux checks

On an Ubuntu host you own or administer, inspect and run:

```bash
bash server-check.sh --skip-probes
```

This collects local host, routing, firewall and optional Docker information without changing configuration. Without `--skip-probes`, it additionally performs DNS and HTTPS probes. Some checks require suitable local permissions. Do not share unredacted outputs.

## Repository layout

- `Care.ps1` — Windows collector and limited hosts repair/restore.
- `Install-AmneziaCare.ps1` — experimental installer.
- `Start.cmd` — Windows launcher (diagnostic-only).
- `server-check.sh` — Ubuntu/Docker collector.
- `CASE-STUDY.md` — prior troubleshooting context.
- `PROMPT.md` — development notes.


## Static checks

Run `python3 tests/check-launchers.py` from the repository root (Python 3, no dependencies). This verifies that default launch paths select diagnostics and that the embedded launcher matches the standalone launcher. It does not execute the installer, connect to a server, or validate Windows runtime behavior.

## Contributing / Вклад в проект

Use [GitHub Issues](https://github.com/voodysan1/amnezia-care/issues) for reproducible bugs and suggestions. Include OS version, relevant tool versions, steps, expected behavior and redacted output. Never post credentials, tokens, private keys, VPN configurations, personal information or raw reports.

Priorities: verify diagnostic-only mode on Windows, test restore and rollback using fixtures, validate installer behavior, improve redaction and document known limitations. See [SECURITY.md](SECURITY.md) for reporting sensitive findings.

Maintained by [voodysan1](https://github.com/voodysan1). Community use and contributions are welcome under the [MIT License](LICENSE); no public adoption figures have been established.
