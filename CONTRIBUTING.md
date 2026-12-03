# Contributing

Thanks for helping make Apache IoTDB easier to integrate with. This repository hosts the organization profile and
the default community health files used by every project under [iotdb-ecosystem](https://github.com/iotdb-ecosystem).

## What we accept

- Bug fixes and documentation fixes for any project in the organization.
- New integrations (sinks, sources, storage extensions, adapters, clients) that talk to a stable IoTDB interface.
- Proposals for a new project. Open an issue on this repository first; do not create repositories directly.
- **Integration requests**: use the [Integration request form](https://github.com/iotdb-ecosystem/.github/issues/new?template=integration_request.yml)
  - one issue per target project, with the use case, a reference implementation and the data model that fits.
- **Upstream maintainers**: if you own a project that one of ours targets, you are welcome to adopt it. Open an issue
  on the repository; we will transfer the repository, hand over maintainership, or co-maintain under your rules.

## Ground rules

1. Do not describe a project here as official, endorsed, or sponsored by Timecho or the Apache Software Foundation.
   Timecho engineers contribute, but nothing here is an official Timecho or ASF project.
2. Document which IoTDB versions, which data model (Tree or Table) and which protocol the code targets.
3. Add or update a test that runs without a live IoTDB server whenever the code allows it.
4. Keep CI green. Every repository has exactly one workflow at `.github/workflows/ci.yml`.
5. License: Apache-2.0 everywhere. If you port code from another project, keep its copyright notice and license text
   in `NOTICE` and `licenses/<SPDX>.txt`.
6. Every repository ships a bilingual README: `README.md` (English) and `README_ZH.md` (Chinese), same section order.

## Making a change

```sh
git clone git@github.com:iotdb-ecosystem/<project>.git
cd <project>
git switch -c fix/<short-topic>
# build and test locally (see the project README)
git push -u origin fix/<short-topic>
```

Then open a pull request against `main` and describe what you changed and how you verified it. Include the build or
test command you ran and its result.

## Commit and PR style

- Imperative subject line, at most 72 characters, for example `fix: handle empty REST result`.
- One logical change per pull request. Keep refactors out of behaviour fixes.
- No sign-off or CLA is required: by opening a pull request you agree to license your contribution under Apache-2.0.

## Reporting a security problem

See [SECURITY.md](SECURITY.md). Do not open a public issue for a vulnerability.