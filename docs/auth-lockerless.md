# PersonAuth & Lockerless Integration

## Identity (`personauth.com`)

- **Browser Portal (`multigit.com`):** Uses pinned `personauth/php` for OAuth 2.1 / OIDC + PKCE (`S256`) login (`GET /auth/login` → `GET /auth/callback`).
- **CLI (`multigit`):** Uses RFC 8628 Device Authorization Grant (`multigit auth login`) and stores tokens atomically (`0600`) at `~/.config/multigit/auth.json`.

## Vault (`lockerless.com`)

### CLI Storage & Readiness

```bash
lockerless secret put github    --origin https://api.github.com            --field api_key
lockerless secret put gitlab    --origin https://gitlab.com                --field api_key
lockerless secret put onedev    --origin https://onedev.local              --field password
lockerless secret put gitea     --origin https://gitea.local               --field api_key
lockerless secret put bitbucket --origin https://api.bitbucket.org         --field api_key
lockerless secret put jira      --origin https://your-domain.atlassian.net --field api_key
lockerless secret put linear    --origin https://api.linear.app            --field api_key

multigit vault doctor
```

### Per-User `share.open` Connect in Portal

Signed-in users on `multigit.com` can attach their own Lockerless token via a one-time `https://lockerless.com/s#lk_shr_...` link (supporting both `mode=server` and `mode=e2e` AES-GCM decryption in the browser) or service token `lk_svc_...`, encrypted per PersonAuth account.
