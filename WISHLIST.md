# Wanted integrations

Projects that would make Apache IoTDB easier to adopt, taken from the ecosystem ledger (73 projects tracked, 18 with no
IoTDB integration yet). Every row has a one-click issue link; read [CONTRIBUTING.md](CONTRIBUTING.md) before starting.

Ranking is by reach (stars) times feasibility (how well the project exposes an extension point), not by who asked.

## Tier 1 - an extension point already exists, no upstream negotiation needed

| Project | What it is | Gap it fills | Ledger | Start |
|---|---|---|---|---|
| [DotNetNext/SqlSugar](https://github.com/DotNetNext/SqlSugar) | The most widely used .NET ORM | The organization has no .NET integration at all | P0, feasible | [request](https://github.com/iotdb-ecosystem/.github/issues/new?template=integration_request.yml&title=%5Bintegration%5D+DotNetNext%2FSqlSugar) |
| [Frangoteam/FUXA](https://github.com/Frangoteam/FUXA) | Node.js SCADA/HMI builder for industrial dashboards | No industrial SCADA path; complements the desktop browser | P0, feasible | [request](https://github.com/iotdb-ecosystem/.github/issues/new?template=integration_request.yml&title=%5Bintegration%5D+Frangoteam%2FFUXA) |
| [jetlinks/jetlinks-community](https://github.com/jetlinks/jetlinks-community) | Java IoT platform with a pluggable time-series storage layer | No IoT-platform backend in the org | P0, feasible | [request](https://github.com/iotdb-ecosystem/.github/issues/new?template=integration_request.yml&title=%5Bintegration%5D+jetlinks%2Fjetlinks-community) |
| [timestored/qstudio](https://github.com/timestored/qstudio) | Java GUI client for time-series SQL engines | Cheapest possible integration: JDBC only | P1, feasible | [request](https://github.com/iotdb-ecosystem/.github/issues/new?template=integration_request.yml&title=%5Bintegration%5D+timestored%2Fqstudio) |

## Tier 2 - valuable, but the host project has to accept the design first

| Project | What it is | Gap it fills | Ledger | Start |
|---|---|---|---|---|
| [dgiot/dgiot](https://github.com/dgiot/dgiot) | Device access platform with pluggable storage | IoT-platform backend, second option | P0, feasible | [request](https://github.com/iotdb-ecosystem/.github/issues/new?template=integration_request.yml&title=%5Bintegration%5D+dgiot%2Fdgiot) |
| [x-ream/sqli](https://github.com/x-ream/sqli) | Lightweight Java SQL/ORM layer | Second ORM provider beside iotdb-tree-orm | P1, feasible | [request](https://github.com/iotdb-ecosystem/.github/issues/new?template=integration_request.yml&title=%5Bintegration%5D+x-ream%2Fsqli) |
| [GuanceCloud/datakit](https://github.com/GuanceCloud/datakit) | Observability data collector | No observability integration in the org | P1, possible | [request](https://github.com/iotdb-ecosystem/.github/issues/new?template=integration_request.yml&title=%5Bintegration%5D+GuanceCloud%2Fdatakit) |
| [ThingsPanel/thingspanel-backend-community](https://github.com/ThingsPanel/thingspanel-backend-community) | Open IoT platform backend | Second IoT-platform backend | P1, possible | [request](https://github.com/iotdb-ecosystem/.github/issues/new?template=integration_request.yml&title=%5Bintegration%5D+ThingsPanel%2Fthingspanel-backend-community) |
| [alibaba/DataX](https://github.com/alibaba/DataX) | Offline bulk data synchronisation framework | Highest reach of the list (17k stars) | P1, possible - maintainers are inactive | [request](https://github.com/iotdb-ecosystem/.github/issues/new?template=integration_request.yml&title=%5Bintegration%5D+alibaba%2FDataX) |

## Deliberately not on this list

- Projects whose maintainers are inactive and whose storage layer is not extensible: `zmops/zeus-iot`, `datamllab/pyodds`,
  `springrain/zorm`, `Ellisata/iot-gateway`, `White-Bear1122/kafka2db`.
- Projects that already integrate IoTDB. Those are tracked in the ledger, not here.

## What already exists in this organization

See the project index in [profile/README.md](profile/README.md) - 12 active repositories covering Kafka Connect, Flink,
Pulsar, HiveMQ, JDBC ORM, a Python ORM, VeighNa, SeedLink, Node-RED, a desktop browser and a browser SQL console.
