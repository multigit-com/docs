# Architecture Flows & URI Bus (`proc://uribus/`)

MultiGit connects 6 Git hosting platforms into canonical `[domain]/[org]/[project]` workspaces, synchronized with Planfile, OQLLM, Twinerd VM (`claude` / `codex` CLI), TellMesh, and **URI Bus** (`proc://uribus/`).

---

## 1. End-to-End MultiGit, Planfile, OQLLM & Twinerd VM Flow

```mermaid
flowchart TD
    DEV["Developer / CI / Agent"] --> MG["multigit.com / api.multigit.com<br/>6 Git Forges"]
    PA["PersonAuth (personauth.com)<br/>OIDC + PKCE / RFC 8628"] --> MG
    LK["Lockerless (lockerless.com)<br/>lease.issue 15-300s"] --> MG
    MG -->|"scope://domain/org/project"| PF["Planfile Sync (.planfile/)"]
    PF -->|"X-UriBus-Trace-Id"| OQ["OQLLM (api / proxy.oqllm.com)"]
    OQ -->|"service:// via TellMesh"| VM["Twinerd VM (llm_vm_bridge)<br/>Claude CLI / Codex CLI"]
    OQ --> UB["URI Bus (proc://uribus/)<br/>Shared plan -&gt; log Ledger"]
```

---

## 2. Transparent Task Execution via OQLLM & Twinerd VM CLI

```mermaid
sequenceDiagram
    autonumber
    participant MG as MultiGit / Planfile
    participant UB as URI Bus (proc://uribus)
    participant OQ as OQLLM (proxy.oqllm.com)
    participant TM as TellMesh (service://)
    participant VM as Twinerd VM (Claude / Codex CLI)

    MG->>UB: proc://uribus/task/plan (trace_id)
    UB->>OQ: POST /v1/chat/completions + X-UriBus-Trace-Id
    OQ->>TM: Redeem TellMesh permit + derived_credential_ref
    TM->>VM: Forward sandbox request over TellMesh tunnel
    VM-->>OQ: OpenAI completion + secret-echo guard
    OQ-->>MG: Verified response + trace_id
    MG->>UB: proc://uribus/task/execute (plan to log)
```

---

## 3. Rootless Lockerless SSH CA Deployment Flow

```mermaid
sequenceDiagram
    autonumber
    participant OP as Operator / CI
    participant LK as Lockerless (plesk-ssh-ca)
    participant BR as Twinerd VM / ecosys-ssh-cert (/dev/shm)
    participant PL as deploy@prototypowanie.pl

    OP->>LK: lease.issue (plesk-ssh-ca, ttl=30s)
    LK-->>BR: Ephemeral CA key in RAM (/dev/shm 0600)
    BR->>BR: Mint 2m cert (force-command) + wipe RAM key
    BR->>PL: ssh deploy@prototypowanie.pl (tar.gz stream)
    PL-->>OP: ecosys-deploy-ops receipt (ecosys.ops-receipt/v1)
```

---

## 4. URI Bus (`uribus`) Adoption Status

| Component | URI Bus Profile | Trace &amp; Ledger Status |
| :--- | :--- | :--- |
| **`wellmanifest/logs`** | Schema SSOT (`wellmanifest.logs/uribus-autonomy-profile/v1`) | Reference conformance validator (`uribus_autonomy_check.py`) |
| **`multigit-com/{www,api,python}`** | **`contracts/uribus-autonomy.profile.v1.json`** | **LIVE &amp; verified** (`X-UriBus-Trace-Id`, `/api/v1/uribus/catalog`, `/v1/uribus/catalog`, `proc://multigit/*`, NDJSON `plan -> log` ledger) |
| **`taskinity/{www,api,python}`** | **`contracts/uribus-autonomy.profile.v1.json`** | **LIVE &amp; verified** (`X-UriBus-Trace-Id`, `/api/v1/uribus/catalog`, `/v1/uribus/catalog`, NDJSON `plan -> log` ledger + `OQLLMClient`) |
| **`oqllm/api`** | Profile PR `#25` open (`MERGEABLE`) | **LIVE &amp; verified** (`https://api.oqllm.com/v1/uribus/catalog`, `X-UriBus-Trace-Id`, `X-UriBus-Span-Id`, upstream relay ledger) |
| **`twinerd/prepanel`** | **`.governance/uribus-autonomy.profile.v1.json`** | **Merged on `main`** (`llm_vm_bridge.py` Claude/Codex CLI `plan -> log` ledger + `/v1/uribus/{catalog,metrics}`) |
| **`oqllm/proxy` &amp; `personauth/personauth-com`** | Profile PRs (`#113`, `#5`) open | **PRs open** (`oqllm/proxy#112`, `personauth-com#4` — `X-UriBus-Trace-Id` forwarding &amp; `/v1/uribus/catalog`) |
| **`lockerless/lockerless-com`** | Profile pending (`ticket-032` active) | Active (`proc://lockerless/*` + `trace_id` audit trail) |
