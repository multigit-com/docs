# Supported Git Platforms (6)

| ID | Platform | URI Scheme | Self-Hosted | Planfile Sync | Lockerless Entry / Origin |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `github` | GitHub | `github://` | No (Cloud) | Bidirectional (Issues, PRs, labels) | `github` · `https://api.github.com` |
| `gitlab` | GitLab | `gitlab://` | Yes & Cloud | Bidirectional (Issues, MR, priorities) | `gitlab` · `https://gitlab.com` |
| `gitea` | Gitea / Forgejo | `gitea://` | Yes | Connector + `multigit repos` | `gitea` · `https://gitea.local` |
| `bitbucket` | Bitbucket | `bitbucket://` | No (Cloud) | Connector + `multigit repos` | `bitbucket` · `https://api.bitbucket.org` |
| `onedev` | OneDev | `onedev://` | Yes | Bidirectional local queue + publish | `onedev` · `https://onedev.local` |
| `local` | Local / Mesh Git | `git://` | Yes (DVCS) | Local `.planfile/` + `meshsync` | N/A |

For cross-platform issue tracking alongside Git forges, `multigit` & `planfile_lockerless` also support **Jira** (`https://your-domain.atlassian.net`) and **Linear** (`https://api.linear.app`).
