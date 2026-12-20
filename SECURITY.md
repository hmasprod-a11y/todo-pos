# Security policy

## Supported status

ToDo POS is in experimental field testing. There is no production-certified or long-term-support release yet. Security fixes should target the current maintained branch; no security response SLA is promised.

## Reporting a vulnerability

Do not disclose exploitable details in a public issue. Use the repository's [Security advisories](https://github.com/hmasprod-a11y/todo-pos/security/advisories) private reporting option if it is available. If it is not enabled, open a minimal issue asking the maintainer for a private reporting channel, without reproduction steps or sensitive data.

Include the affected commit/version, environment, impact and a minimal reproduction using synthetic data. Test only systems you own or have explicit permission to test. Do not send production databases, customer data, passwords, PINs, API tokens, private keys, real license files, or unredacted logs.

## Deployment precautions

Use a disposable database during evaluation. Change the initial admin PIN immediately. Back up and verify restoration before migration. Keep Windows and dependencies updated; restrict access to the local data folder. Review diagnostic text before sharing: it can contain the shop name and local paths. The current review is not an independent security audit.
