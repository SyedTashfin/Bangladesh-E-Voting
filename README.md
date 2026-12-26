# Bangladesh E-Voting — academic prototype

[![Repository checks](https://github.com/SyedTashfin/Bangladesh-E-Voting/actions/workflows/repository-checks.yml/badge.svg)](https://github.com/SyedTashfin/Bangladesh-E-Voting/actions/workflows/repository-checks.yml)

An undergraduate project by Syed Mohammad Shah Mostafa exploring a full-stack voting workflow with a React web interface, a Node.js/Express API, MySQL and Solidity contracts. Its purpose was to study how a blockchain component can interact with conventional web application architecture, not to provide a secure election system.

**Archived learning prototype. Do not deploy it for real elections, process real voter data, or connect it to live services.** The blockchain component alone does not establish a secret ballot, voter eligibility, election integrity, auditability, or compliance. No independent election-security assessment or end-to-end verification is provided.

## Architecture

```text
React / Vite UI ── HTTP API ── Express / Sequelize ── MySQL
       │
       └──────── Web3.js ── Solidity contracts (local development chain)
```

The source models distinct voter and administrator interfaces, registration, candidate and constituency records, election management, and a contract-backed ballot/results demonstration. These are historical project features, not claims of security or reliability.

## Engineering decisions and trade-offs

- **Conventional web stack plus a contract layer:** the React/Express/MySQL architecture models the familiar CRUD and user-interface workflow; the Solidity code demonstrates a distinct state layer. This was an exploration of integration across two architectures, not proof that blockchain makes elections secure.
- **Preserve divergent project source instead of manufacturing a clean release:** the primary `code/Client` and `code/Server` sources and earlier non-identical version are retained for review with the dissertation. Keeping historical lockfiles supports inspection, but those dependencies are obsolete and unsafe for real deployment.
- **Make verification independent of live infrastructure:** the repository hygiene check uses only tracked-file inspection, lockfile consistency and syntax checking. It deliberately does not start the app, contact databases, verify election results or execute smart contracts. This distinguishes reproducible source quality from unverified domain behavior.

The project's outcome is an academic full-stack integration prototype and dissertation; no real elections, security guarantees, adoption or business savings are asserted.

## Repository guide

| Path | Contents |
| --- | --- |
| [`code/Client`](code/Client) | React/Vite web application, Web3 integration, Solidity contracts and Truffle configuration |
| [`code/Server`](code/Server) | Express API, Sequelize models and configuration |
| [`code/Server/Evoting-2.0`](code/Server/Evoting-2.0) | Earlier archived source and design documents; this copy differs from the primary source |
| [`FYP (E-voting) Documentation.pdf`](FYP%20%28E-voting%29%20Documentation.pdf) | Original academic dissertation documentation |

## Verify the archived source (no services or credentials required)

From the repository root, with Python 3 and Node.js installed:

```sh
python3 scripts/check_repository.py
```

This checks tracked file hygiene, package manifest/lock consistency and JavaScript syntax without starting a server, contacting a database or sending transactions/e-mails. CI runs the same check. The [December 26, 2026 main CI run](https://github.com/SyedTashfin/Bangladesh-E-Voting/actions/runs/51996798104) passed the hygiene check across the then-current 417 tracked paths, two primary npm lockfiles and 42 backend JavaScript syntax checks. There are no maintained application or contract tests in the original project.

The npm lockfiles are preserved for historical reproducibility. A separately failing dependency audit is intentionally visible; these old dependencies are not safe to deploy. At the December 2026 audit, the primary client lockfile reported 75 vulnerable packages (11 critical, 26 high) and the server 19 (3 critical, 6 high). These counts change as advisories are published and do not establish exploitability. A migration would require a separately scoped engineering effort.

Local `.env.example` files contain placeholders only. Previous tracked environment files, generated dependencies, uploaded media and OS metadata were removed from the current source tree. Historical commits remain intact; deleting current files does not revoke previously exposed credentials. Do not reuse any historical or personal credentials.

## Ownership and limitations

This is a historical academic work; the dissertation documents its original scope. There is no verified repository-wide open-source license. Third-party assets and vendored historical library files retain their own applicable terms. The source is shared for review; a license is not granted by this README.

Portfolio: [syedtashfin.com](https://syedtashfin.com/). Security concerns can be reported privately through GitHub if available; do not post secrets or personal data in issues.
