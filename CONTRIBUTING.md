# Contributing

Thanks for helping make Apache IoTDB easier to integrate with. This repository hosts the organization profile and
the default community health files used by every project under [iotdb-ecosystem](https://github.com/iotdb-ecosystem).

## What we accept

- Bug fixes and documentation fixes for any project in the organization.
- New integrations (sinks, sources, storage extensions, adapters, clients) that talk to a stable IoTDB interface.
- Proposals for a new project. Open an issue on this repository first; do not create repositories directly.

## Ground rules

1. Do not describe a project here as official, endorsed, or sponsored by the Apache Software Foundation or Timecho.
2. Document which IoTDB versions and which data model (Tree or Table) the code targets, and which protocol it uses.
3. Add or update a test that runs without a live IoTDB server whenever the code allows it.
4. Keep CI green. Every repository has exactly one workflow at `.github/workflows/ci.yml`.
5. New code is Apache-2.0 unless the module is an extension for a host project that requires another license; in
   that case the repository `LICENSE` file wins and the README must say so.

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
- No sign-off or CLA is required: by opening a pull request you agree to license your contribution under the
  license of the repository you are changing.

## Reporting a security problem

See [SECURITY.md](SECURITY.md). Do not open a public issue for a vulnerability.
