# Error Catalog — multigit-com/docs

Consumer error catalog required by `wellmanifest/logs` for `multigit-com/docs`.

## Operational Error Surface

`multigit-com/docs` is an MkDocs Material documentation site with deployment and Mermaid verification helpers under `scripts/` (`deploy-cert.py`, `deploy-uri.py`, `plesk-publish.sh`, `verify_mermaid_render.py`). Runtime failures surface as standard Python exceptions and non-zero process exit codes rather than custom structured error codes.

## Emitted Structured Error Codes

| Code | Runbook | Summary |
| --- | --- | --- |

## Runbook Registration Rule

Whenever `multigit-com/docs` introduces a custom structured error code `{CODE}`, register it in the table above with a matching `errors/{CODE}.md` runbook.
