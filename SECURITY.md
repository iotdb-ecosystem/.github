# Security policy

## Supported versions

Each project in this organization tracks `main`. Fixes land on `main`; there are no long-lived release branches yet.

## Reporting a vulnerability

Report privately through GitHub: open the repository's **Security** tab and choose **Report a vulnerability**
(GitHub private security advisory). Do not open a public issue, and do not include exploit details in a pull request.

Please include the project name, the version or commit, the IoTDB version and data model you tested against, and a
minimal reproduction. We aim to acknowledge a report within seven days.

## Scope

In scope: credential handling, SQL construction that could allow injection, unsafe deserialization of connector
configuration, and dependency vulnerabilities reachable from the project's entry points.

Out of scope: issues that require a misconfigured IoTDB server, and vulnerabilities in Apache IoTDB itself (report
those to the Apache IoTDB security process).

There is no bug bounty program.
