# Workspace `[domain]/[org]/[project]`

MultiGit standardizes local repository checkouts across all Git hosting providers using `<root>/<domain>/<org>/<project>`:

```text
~/repos/
  github.com/
    multigit-com/
      www/
      python/
  gitlab.com/
    team/
      core/
  gitea.local/
    ops/
      infra/
```

## CLI Commands

```bash
# Resolve HTTPS/SSH remote URL or canonical path
multigit workspace resolve https://gitlab.com/team/core.git --root ~/repos

# Scan workspace root and classify domain-org-project vs legacy <org>/<project>
multigit workspace scan --root ~/repos

# Read-only migration plan from legacy ~/github/<org>/<project> to ~/repos/<domain>/<org>/<project>
multigit workspace migrate-plan --from-root ~/github --to-root ~/repos

# List or sync repositories directly into <root>/<domain>/<org>/<project>
multigit repos list --provider github --org multigit-com
multigit repos sync --provider gitlab --root ~/repos --dry-run
```
