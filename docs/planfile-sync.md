# Planfile Sync

MultiGit uses **Planfile** so ticket backlogs and execution DAGs live inside each repository (`.planfile/`) and synchronize bidirectionally with GitHub, GitLab, OneDev, Jira, and Linear.

## Examples

### OneDev ↔ GitHub

```bash
multigit planfile --providers onedev,github --ticket PLF-101 -- sync onedev --direction from
multigit planfile --providers onedev,github -- sync publish onedev github
```

### Multi-Account Overrides (`multigit-lockerless.json`)

```json
{
  "providers": {
    "gitlab-work": {
      "provider": "gitlab",
      "entry": "gitlab-work",
      "origin": "https://gitlab.company.example"
    }
  }
}
```

```bash
multigit --config multigit-lockerless.json planfile --providers gitlab-work -- sync gitlab
```
