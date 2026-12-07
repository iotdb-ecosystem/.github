# iotdb-ecosystem/.github

Organization profile and the default community health files for every project under
[iotdb-ecosystem](https://github.com/iotdb-ecosystem).

- `profile/README.md` renders on the organization page.
- `CONTRIBUTING.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `ISSUE_TEMPLATE/` and `PULL_REQUEST_TEMPLATE.md` are
  inherited by any repository in the organization that does not define its own copy.
- The project index lives in `profile/README.md`; it is the single place to add a new project.

## Automation

`Consistency` runs on every push, on pull requests and weekly. It fails when a link to an
`github.com/iotdb-ecosystem/<repo>` repository points at something that no longer exists, when a relative link or an
`ISSUE_TEMPLATE/` reference is broken, or when a public, active repository of the organization is missing from
`profile/README.md`. Run it locally with `GITHUB_TOKEN=... python3 scripts/check-consistency.py`.
