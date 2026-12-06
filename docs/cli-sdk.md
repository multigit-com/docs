# Python CLI & SDK (`multigit`)

Install from `multigit-com/python`:

```bash
pip install -e .
```

## Authentication & Vault

```bash
multigit auth login
multigit auth status
multigit auth logout

multigit vault providers
multigit vault doctor
```

## Planfile & Command Execution with Leases

```bash
multigit planfile --providers github,gitlab,onedev,gitea,jira --ticket PLF-123 \
  -- sync onedev --direction from

multigit exec --providers github -- gh repo view multigit-com/www
```

## Multi-Forge Repositories & `[domain]/[org]/[project]`

```bash
multigit repos list --provider github --org multigit-com
multigit repos sync --provider gitlab --root ~/repos --dry-run

multigit workspace resolve https://gitlab.com/team/core.git --root ~/repos
multigit workspace scan --root ~/repos
multigit workspace migrate-plan --from-root ~/github --to-root ~/repos
```
