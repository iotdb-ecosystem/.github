# Integration status

Ledger (77 tracked projects in the ecosystem PLM) cross-checked against GitHub on 2026-12-03. Pull-request states below
come from the GitHub API, not from the ledger copy, because three rows drifted.

## 1. Pull requests open, not merged yet (12)

The work is done; what is missing is review follow-up. Picking one of these up beats starting a new integration.

| Project | Role | Pull request |
|---|---|---|
| [dgiot/dgiot](https://github.com/dgiot/dgiot) | IoT platform | https://github.com/dgiot/dgiot/pull/715 |
| [dgiot/iotStudio](https://github.com/dgiot/iotStudio) | IoT platform | https://github.com/dgiot/iotStudio/pull/674 |
| [DotNetNext/SqlSugar](https://github.com/DotNetNext/SqlSugar) | ORM | https://github.com/DotNetNext/SqlSugar/pull/1467 |
| [Ellisata/iot-gateway](https://github.com/Ellisata/iot-gateway) | IoT platform | https://github.com/Ellisata/iot-gateway/pull/1 |
| [Frangoteam/FUXA](https://github.com/Frangoteam/FUXA) | GUI | https://github.com/frangoteam/FUXA/pull/2781 |
| [GuanceCloud/datakit](https://github.com/GuanceCloud/datakit) | observability | https://github.com/GuanceCloud/datakit/pull/39 |
| [jetlinks/jetlinks-community](https://github.com/jetlinks/jetlinks-community) | IoT platform | https://github.com/jetlinks/jetlinks-community/pull/807 |
| [sagoo-cloud/sagooiot](https://github.com/sagoo-cloud/sagooiot) | IoT platform | https://github.com/sagoo-cloud/sagooiot/pull/63 |
| [springrain/zorm](https://github.com/springrain/zorm) | ORM | https://github.com/springrain/zorm/pull/4 |
| [ThingsPanel/thingspanel-backend-community](https://github.com/ThingsPanel/thingspanel-backend-community) | IoT platform | https://github.com/ThingsPanel/thingspanel-backend-community/pull/286 |
| [timestored/qstudio](https://github.com/timestored/qstudio) | GUI | https://github.com/timestored/qstudio/pull/218 |
| [x-ream/sqli](https://github.com/x-ream/sqli) | ORM | https://github.com/x-ream/sqli/pull/64 |

## 2. Merged (15)

| Project | Role | Pull request |
|---|---|---|
| [apache/hertzbeat](https://github.com/apache/hertzbeat) | observability | https://github.com/apache/hertzbeat/pull/372 |
| [apache/seatunnel](https://github.com/apache/seatunnel) | data pipeline | https://github.com/apache/seatunnel/pull/2407 |
| [apache/superset](https://github.com/apache/superset) | BI | https://github.com/apache/superset/pull/37590 |
| [ccfos/nightingale](https://github.com/ccfos/nightingale) | observability | https://github.com/ccfos/nightingale/pull/3139 |
| [datamllab/pyodds](https://github.com/datamllab/pyodds) | observability | https://github.com/datamllab/pyodds/pull/23 |
| [dbeaver/dbeaver](https://github.com/dbeaver/dbeaver) | GUI | https://github.com/dbeaver/dbeaver/pull/37310 |
| [dotnetcore/FreeSql](https://github.com/dotnetcore/FreeSql) | ORM | https://github.com/dotnetcore/FreeSql/pull/2307 |
| [influxdata/telegraf](https://github.com/influxdata/telegraf) | observability | https://github.com/influxdata/telegraf/pull/11557 |
| [IoTSharp/IoTSharp](https://github.com/IoTSharp/IoTSharp) | IoT platform | https://github.com/IoTSharp/IoTSharp/pull/726 |
| [KouShenhai/KCloud-Platform-IoT](https://github.com/KouShenhai/KCloud-Platform-IoT) | IoT platform | https://github.com/KouShenhai/KCloud-Platform-IoT/pull/7137 |
| [lf-edge/ekuiper](https://github.com/lf-edge/ekuiper) | data pipeline | https://github.com/lf-edge/ekuiper/pull/4110 |
| [apache/nifi](https://github.com/apache/nifi) | data pipeline | merged, PR not recorded in the ledger |
| [APIJSON/APIJSON](https://github.com/APIJSON/APIJSON) | ORM | merged, PR not recorded in the ledger |
| [beecue/FastBee](https://github.com/beecue/FastBee) | IoT platform | merged, PR not recorded in the ledger |
| [emqx/emqx](https://github.com/emqx/emqx) | messaging | merged, PR not recorded in the ledger |

## 3. Closed without merging (1)

| Project | Role | Pull request | What is needed |
|---|---|---|---|
| [alibaba/DataX](https://github.com/alibaba/DataX) | data pipeline | https://github.com/alibaba/DataX/pull/2372 | reopen or restart; the ledger still says open |

## 4. Nothing attempted yet (4)

No integration and no pull request. One-click issue per row.

| Project | Role | Start |
|---|---|---|
| [kerwincui/wumei-smart](https://github.com/kerwincui/wumei-smart) | IoT platform | [request](https://github.com/iotdb-ecosystem/.github/issues/new?template=integration_request.yml&title=%5Bintegration%5D+kerwincui%2Fwumei-smart) |
| [NewLifeX/NewLife.XCode](https://github.com/NewLifeX/NewLife.XCode) | ORM | [request](https://github.com/iotdb-ecosystem/.github/issues/new?template=integration_request.yml&title=%5Bintegration%5D+NewLifeX%2FNewLife.XCode) |
| [White-Bear1122/kafka2db](https://github.com/White-Bear1122/kafka2db) | data pipeline | [request](https://github.com/iotdb-ecosystem/.github/issues/new?template=integration_request.yml&title=%5Bintegration%5D+White-Bear1122%2Fkafka2db) |
| [zmops/zeus-iot](https://github.com/zmops/zeus-iot) | IoT platform | [request](https://github.com/iotdb-ecosystem/.github/issues/new?template=integration_request.yml&title=%5Bintegration%5D+zmops%2Fzeus-iot) |

## 5. Ledger drift found while checking (3 rows)

- `datamllab/pyodds` #23 is **merged**; the ledger still lists it as waiting to merge.
- `alibaba/DataX` #2372 is **closed without merging**; the ledger lists it as open.
- `springrain/zorm` #4 is **open** while the ledger row is still `not started`.

## 6. Reference implementations (41) are not a task list

Those projects embed a competing time-series database and are tracked as shape templates only.

## Official components first

The Apache IoTDB project maintains its own connectors and tools in
[apache/iotdb-extras](https://github.com/apache/iotdb-extras) (Flink, Spark, Hadoop, Hive, Zeppelin, Grafana,
MyBatis, Spring Boot, Kubernetes, ThingsBoard). When an official component covers the case, it wins over anything
tracked here. The side-by-side view is in [profile/README.md](profile/README.md#official-ecosystem).

## What already exists in this organization

Twelve active repositories; see the index in [profile/README.md](profile/README.md).