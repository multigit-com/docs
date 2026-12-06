# MultiGit Documentation

**MultiGit (`multigit.com`)** is a platform-independent Git & Planfile ecosystem spanning **GitHub, GitLab, Gitea/Forgejo, Bitbucket, OneDev, and local/mesh Git**, with canonical `[domain]/[org]/[project]` workspaces, **PersonAuth** identity, and **Lockerless** short-lived credential leases.

## Architecture

```mermaid
flowchart LR
    F["6 Git Forges<br/>(GitHub · GitLab · Gitea/Forgejo · Bitbucket · OneDev · Local Mesh)"]
    ID["PersonAuth + Lockerless<br/>(OIDC + PKCE / RFC 8628 / share.open / lease.issue)"]
    WS["[domain]/[org]/[project]<br/>(Canonical Checkout Layout)"]
    PF["Planfile Sync<br/>(Bidirectional Issues / PRs / DAG)"]
    CLI["multigit CLI & SDK + api.multigit.com"]

    F --> WS
    ID --> F
    WS --> PF
    PF --> CLI
```

## Key Components

| Portal / Repo | Purpose | Visibility |
| :--- | :--- | :--- |
| [multigit.com](https://multigit.com/) | Ecosystem portal, PersonAuth login & Lockerless `share.open` connect (`multigit-com/www`) | Private (repo) / Public (site) |
| [docs.multigit.com](https://docs.multigit.com/) | MkDocs Material documentation & `llms.txt` (`multigit-com/docs`) | Public |
| [api.multigit.com](https://api.multigit.com/) | OpenAPI 3.1 gateway, schemas & Plesk PHP adapter (`multigit-com/api`) | Private (repo) / Public (API) |
| [github.com/multigit-com/python](https://github.com/multigit-com/python) | `multigit` CLI & Python SDK (`auth`, `vault`, `planfile`, `exec`, `repos`, `workspace`) | Public |
