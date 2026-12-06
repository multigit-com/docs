# Ecosystem Migration Plan

MultiGit consolidates platform-independent Git & Planfile tooling from `semcod/*`, `subactor/*`, `dockuri/*`, `uri-twin/*`, and `urirun-connectors/*`:

1. **Phase 1 (Quick Win, 14 repos):** `planfile-orchestration`, `ticket-radar`, `meshsync`, `diagit`, `willgit-fleet-rs`, `giton`, `monag`, `nxdo`, `probes-agent`, `trigger-agent`, `queue-agent`, `resolve-agent`, `repository-publisher-agent`, `organism-guard`.
2. **Phase 2 (Coordinated, 7 repos):** `goal`, `tagi`, `onedev-agent`, `coding-agent`, `doctor-agent`, `repair-agent`, `github-com`.
3. **Phase 3 (Critical Core, 8 repos):** `validator-agent`, `planfile`, and `planfile-{analyzer,dsl,graph,io,journal,semantic}`.
4. **Integrate-Only (13 repos):** `uri-twin-*`, `urirun-connector-*`, `credential-vault`, `config`, `llm-account-hub`, `wellmanifest/planfile`.

For the full migration checklist, see `docs/MIGRATION-PLAN.md` in [multigit-com/www](https://github.com/multigit-com/www).
