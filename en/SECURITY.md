# Security policy

[Français](../fr/SECURITY.md)

## Scope

The project contains draft specifications and documentation tools. No ILPD browser, runtime or server is distributed as a supported product. Review covers the default branch; there is no supported software release series or guaranteed response time.

## Discussion or private report

General questions about the threat model and RFC requirements may be discussed in issues using fictional examples. An exploitable vulnerability in tooling, a data leak, an exposed secret or an issue affecting a third party must not be disclosed in a public issue or pull request.

In the repository's **Security** tab, use **Report a vulnerability** if the button is available. Enabling this channel is part of the required settings before opening contributions. If the button is absent, request activation in an issue without sensitive details and wait for a private channel. For a GitHub-specific problem, use [GitHub Security](https://bounty.github.com/).

## Useful report content

Include affected files and revisions, the scenario, preconditions, impact, reproduction steps and a possible fix. Use fictional data and authorized environments. Do not attach tokens, passwords or personal data. The maintainer coordinates analysis, remediation and disclosure with the reporter; no bounty program is advertised.

## Repository and automation

`AGENTS.md`, local configuration and secrets must not be tracked by Git. The documentation check rejects some tracked local files but does not replace review of published data or secret scanning. Contribution workflows use a read-only token, no project secrets and no deployment. Workflow changes require careful review before execution.
