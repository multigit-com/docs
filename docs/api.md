# REST API (`api.multigit.com`)

The `api.multigit.com` gateway (private repository `multigit-com/api`) exposes an OpenAPI 3.1.0 REST surface for MultiGit:

| Method | Path | Auth | Description |
| :--- | :--- | :--- | :--- |
| `GET` | `/health`, `/v1/health` | Public | Gateway status |
| `GET` | `/openapi.json` | Public | OpenAPI 3.1.0 specification |
| `GET` | `/v1/forges` | Public | Supported Git & ticket providers |
| `GET` | `/v1/resolve?target=...` | Public | Resolve remote URL or path into `[domain]/[org]/[project]` |
| `GET` | `/v1/workspaces` | Bearer | Scan `[domain]/[org]/[project]` checkouts |
| `GET` | `/v1/lockerless/providers` | Bearer | Secret-free Lockerless status for 7 Git & ticket providers |
| `GET` | `/v1/repos/{domain}/{org}/{project}/status` | Bearer | Inspect Git branch, remote origin & `.planfile/` state |
