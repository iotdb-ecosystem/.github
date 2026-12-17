# IoTDB Ecosystem

English | [中文](#中文简介)

Community-built connectors, adapters and tools for **Apache IoTDB**, developed in the open under this organization.

> **Not an official project.** Engineers from [Timecho](https://timecho.com) contribute to this organization, but it is
> an independent community effort: it is not an official Timecho product, and it is not affiliated with, endorsed by, or
> sponsored by the Apache Software Foundation or the Apache IoTDB project. "Apache", "Apache IoTDB" and the IoTDB
> logo are trademarks of the Apache Software Foundation.

## Connectors and ingestion

| Project | What it does | Stack | Status |
|---|---|---|---|
| [iotdb-kafka-connect](https://github.com/iotdb-ecosystem/iotdb-kafka-connect) | Kafka Connect sink that writes record batches to IoTDB through the Table REST v1 `insertTablet` endpoint | Java | Upstream candidate |
| [pulsar-io-iotdb-sink](https://github.com/iotdb-ecosystem/pulsar-io-iotdb-sink) | Apache Pulsar IO sink that maps JSON messages onto IoTDB Table TAG/FIELD columns | Kotlin | Upstream candidate |
| [hivemq-iotdb-extension](https://github.com/iotdb-ecosystem/hivemq-iotdb-extension) | HiveMQ storage extension persisting inbound MQTT publishes to IoTDB over REST v2 | Java | Upstream candidate |
| [hivemq-iotdb-jdsl-extension](https://github.com/iotdb-ecosystem/hivemq-iotdb-jdsl-extension) | HiveMQ extension that maps MQTT JSON payloads to IoTDB table records with configurable JDSL templates | Java | Upstream candidate |
| [node-red-node-iotdb](https://github.com/iotdb-ecosystem/node-red-node-iotdb) | Node-RED nodes with SQL operations and native Topic subscription for Apache IoTDB and TimechoDB | JavaScript | Timecho-maintained |
| [seedlink-iotdb-connector](https://github.com/iotdb-ecosystem/seedlink-iotdb-connector) | SeedLink seismic waveform reader (ObsPy) that writes timestamped measurements to IoTDB | Python | Independent |
| [iotdb-dgiot-channel](https://github.com/iotdb-ecosystem/iotdb-dgiot-channel) | dgiot platform channel that writes device data to IoTDB over REST, with tree and table models | Erlang | Independent |
| [iotdb-rsyslog-output](https://github.com/iotdb-ecosystem/iotdb-rsyslog-output) | rsyslog output module (omiotdb) that ships log records into IoTDB table databases | C | Independent |
| [iotdb-tsarchive-sink](https://github.com/iotdb-ecosystem/iotdb-tsarchive-sink) | Waveform archive sink that stores miniSEED/SeedLink archives in IoTDB | C | Independent |
| [tapdata-connectors-iotdb-connector](https://github.com/iotdb-ecosystem/tapdata-connectors-iotdb-connector) | TapData Connectors sink that writes insert events to IoTDB 2.0 Table model tables over JDBC (millisecond precision only) | Java | Independent |
| [shifu-iotdb-connector](https://github.com/iotdb-ecosystem/shifu-iotdb-connector) | Shifu TelemetryService sink connector for Apache IoTDB Table and Tree models | Go | Upstream candidate |

## Clients, ORM and storage adapters

| Project | What it does | Stack | Status |
|---|---|---|---|
| [iotdb-tree-orm](https://github.com/iotdb-ecosystem/iotdb-tree-orm) | JDBC ORM provider for the IoTDB Tree model, with Spring Boot auto-configuration | Java | Upstream candidate |
| [crown-iotdb-client](https://github.com/iotdb-ecosystem/crown-iotdb-client) | ORM-style Python client for IoTDB REST v2 over the Tree model | Python | Independent |
| [vnpy-iotdb-storage](https://github.com/iotdb-ecosystem/vnpy-iotdb-storage) | VeighNa (vn.py) database adapter that stores bar and tick history in IoTDB | Python | Independent |
| [iotdb-go-driver](https://github.com/iotdb-ecosystem/iotdb-go-driver) | Go `database/sql` driver for the IoTDB REST API, tree and table dialects, standard library only | Go | Independent |
| [iotdb-gorm](https://github.com/iotdb-ecosystem/iotdb-gorm) | GORM dialector for IoTDB with tree and table support | Go | Upstream candidate |
| [iotdb-jdbc-helper](https://github.com/iotdb-ecosystem/iotdb-jdbc-helper) | Java 17 library that builds model-specific JDBC statements for the TREE and TABLE dialects | Java | Upstream candidate |
| [iotdb-spring-jdbc-starter](https://github.com/iotdb-ecosystem/iotdb-spring-jdbc-starter) | Spring Boot 3 starter that auto-configures a dedicated IoTDB `DataSource` and `JdbcTemplate` | Java | Upstream candidate |
| [iotdb-nestjs-module](https://github.com/iotdb-ecosystem/iotdb-nestjs-module) | NestJS module exposing independent Table and Tree IoTDB REST services: SQL, non-query statements, tablet writes | TypeScript | Independent |
| [iotdb-php-client](https://github.com/iotdb-ecosystem/iotdb-php-client) | Typed PHP client for the hierarchical and table REST models | PHP | Independent |
| [iotdb-pyodds-client](https://github.com/iotdb-ecosystem/iotdb-pyodds-client) | Dependency-free Python REST client and model-facing batch adapter | Python | Independent |
| [iotdb-yii2-provider](https://github.com/iotdb-ecosystem/iotdb-yii2-provider) | Yii2 database provider so Yii2 applications can use IoTDB as a backend | PHP | Independent |
| [iotsharp-timeseries-provider](https://github.com/iotdb-ecosystem/iotsharp-timeseries-provider) | ADO.NET provider for the tree and table models over REST, no native client required | C# | Upstream candidate |
| [iotdb-sentinel-metrics](https://github.com/iotdb-ecosystem/iotdb-sentinel-metrics) | Sentinel Dashboard metrics storage adapter for IoTDB, tree and table models | Java | Independent |
| [xbatis-iotdb](https://github.com/iotdb-ecosystem/xbatis-iotdb) | Xbatis extension for the IoTDB 2.0 Table model: DDL generation, JDBC URL parsing and MyBatis prepared-query workaround | Java | Independent |
| [nutz-iotdb-adapter](https://github.com/iotdb-ecosystem/nutz-iotdb-adapter) | Nutz JDBC dialect and DAO bootstrap for the IoTDB Table and Tree models | Java | Upstream candidate |

## Tools and user interfaces

| Project | What it does | Stack | Status |
|---|---|---|---|
| [iotdb-data-browser](https://github.com/iotdb-ecosystem/iotdb-data-browser) | Desktop application for browsing IoTDB data, running SQL and inspecting results | Electron | Independent |
| [iotdb-rest-dashboard](https://github.com/iotdb-ecosystem/iotdb-rest-dashboard) | Dependency-free browser SQL console and CSV exporter for the IoTDB REST API | JavaScript | Independent |


## Archived

These repositories are read-only snapshots kept for reference. Use the replacement named in the last column.

| Repository | Replaced by |
|---|---|
| [kafka-flink-iotdb-sink](https://github.com/iotdb-ecosystem/kafka-flink-iotdb-sink) | Flink sink covered by [apache/iotdb-extras flink-iotdb-connector](https://github.com/apache/iotdb-extras/tree/main/connectors/flink-iotdb-connector) |
| [iotdb-genie-browser](https://github.com/iotdb-ecosystem/iotdb-genie-browser) | Consolidated into iotdb-data-browser and iotdb-rest-dashboard |
| [iotdb-gui-console](https://github.com/iotdb-ecosystem/iotdb-gui-console) | Consolidated into iotdb-data-browser and iotdb-rest-dashboard |
| [iotdb-studio-client](https://github.com/iotdb-ecosystem/iotdb-studio-client) | Consolidated into iotdb-data-browser and iotdb-rest-dashboard |
| [iotdb-php-pdo](https://github.com/iotdb-ecosystem/iotdb-php-pdo) | Superseded by iotdb-php-client |
| [iotdb-rest-php](https://github.com/iotdb-ecosystem/iotdb-rest-php) | Superseded by iotdb-php-client |

## Official ecosystem

The Apache IoTDB project ships its own connectors and tools in
[apache/iotdb-extras](https://github.com/apache/iotdb-extras). **Check there first** — when an official component
already covers your case, use it instead of a project from this organization.

| Official component | What it does |
|---|---|
| [Flink](https://github.com/apache/iotdb-extras/tree/master/connectors/flink-iotdb-connector), [Flink SQL](https://github.com/apache/iotdb-extras/tree/master/connectors/flink-sql-iotdb-connector), [Flink TsFile](https://github.com/apache/iotdb-extras/tree/master/connectors/flink-tsfile-connector) | Read and write IoTDB from Flink DataStream and Flink SQL, or stream TsFile directly |
| [Spark](https://github.com/apache/iotdb-extras/tree/master/connectors/spark-iotdb-connector), [Spark table](https://github.com/apache/iotdb-extras/tree/master/connectors/spark-iotdb-table-connector), [Spark TsFile](https://github.com/apache/iotdb-extras/tree/master/connectors/spark-tsfile) | Spark SQL access to the tree and table models, plus direct TsFile access |
| [Hadoop](https://github.com/apache/iotdb-extras/tree/master/connectors/hadoop), [Hive](https://github.com/apache/iotdb-extras/tree/master/connectors/hive-connector), [Zeppelin](https://github.com/apache/iotdb-extras/tree/master/connectors/zeppelin-interpreter) | Batch access from the Hadoop stack and notebook-style querying |
| [Grafana connector](https://github.com/apache/iotdb-extras/tree/master/connectors/grafana-connector), [Grafana plugin](https://github.com/apache/iotdb-extras/tree/master/connectors/grafana-plugin) | Dashboards over the REST API |
| [MyBatis generator](https://github.com/apache/iotdb-extras/tree/master/mybatis-generator), [MyBatis support](https://github.com/apache/iotdb-extras/tree/master/mybatis-support) | Generate MyBatis access code for regular timeseries tables |
| [Spring Boot starter](https://github.com/apache/iotdb-extras/tree/master/iotdb-spring-boot-starter) | Auto-configuration for Spring applications |
| [IoTDB Operator](https://github.com/apache/iotdb-extras/tree/master/iotdb-operator), [Helm charts](https://github.com/apache/iotdb-extras/tree/master/helm) | Run and manage IoTDB on Kubernetes |
| [IoTDB Collector](https://github.com/apache/iotdb-extras/tree/master/iotdb-collector) | Data collection framework |
| [Metric scrape](https://github.com/apache/iotdb-extras/tree/master/metric-scrape) | Standalone Prometheus text exposition scraper for the table model |
| [ThingsBoard storage adapter](https://github.com/apache/iotdb-extras/tree/master/iotdb-thingsboard-table) | ThingsBoard persistence on the table model |
| [Examples](https://github.com/apache/iotdb-extras/tree/master/examples) (Kafka, Pulsar, RabbitMQ, RocketMQ, Flink, Hadoop, Spark table, MyBatis) | Sample-level integrations — there is no reusable IoTDB-side connector for these yet |

## Other projects with IoTDB support

Projects maintained outside this organization that added IoTDB support themselves. Listed for discovery only: nothing
here is tested, endorsed or maintained by us, and each project keeps its own support policy and release cadence. We
list a project once it ships a checkable artifact — a release note, a code path or a merged pull request. Any project
listed here can ask to be removed and we will take the row down.

| Project | What it covers | Evidence |
|---|---|---|
| [CloudDM](https://github.com/ClouGence/open-cdm) (ClouGence) | Web-based database management console; IoTDB 1.3.x Tree and 2.x Tree/Table data sources | Data source plugin under `backend/clouddm-plugins/clouddm-sql/sql-iotdb/`, added in 4.7.0 ([PR #450](https://github.com/ClouGence/open-cdm/pull/450)) |
| [dream-orm](https://github.com/dream-orm/dream-orm) (dream-orm) | dream-orm is a translation based orm framework | [PR](https://github.com/dream-orm/dream-orm/pull/7) |

## Request an integration

Missing an integration? Open an **integration request** on this repository:

[![Integration request](https://img.shields.io/badge/new-integration%20request-blue)](/issues/new?template=integration_request.yml)

One issue per target project. Say what a user should be able to do, how that project already integrates another
time-series database if it does (a PR or file path is the most useful thing you can give us), which data model fits,
and whether you can contribute. A request that comes with a reference implementation or a volunteer moves first.

Open-ended questions, show-and-tell and design discussion belong in [Discussions](/discussions).

## Welcome: contributions and upstream adoption

**Contributions are welcome.** Bug reports, documentation fixes, new integrations and new projects all start as an
issue. Read [CONTRIBUTING.md](https://github.com/iotdb-ecosystem/.github/blob/main/CONTRIBUTING.md) first.

**Upstream adoption is welcome.** Projects marked *Upstream candidate* are written to be owned by the project that owns
the extension point — for example `apache/iotdb-extras`, a Pulsar connector catalog, or HiveMQ community extensions.
If you maintain one of those projects, you do not need to reimplement anything: open an issue on the repository and we
will transfer the repository, hand over maintainership, or co-maintain it under your rules.

## Status legend

- **Upstream candidate** — intended for adoption by the project that owns the extension point; maintained here until then.
- **Independent** — maintained here for the long term.
- **Timecho-maintained** — the npm package is published under the `@timecho` scope by Timecho engineers; it is not an
  Apache Software Foundation project.

## What you need

- Apache IoTDB 1.3 or 2.x, with the REST service enabled on the server (default port `18080`).
- Each project documents its minimum IoTDB version and data model (Tree or Table) in `## Compatibility`.
- No project here ships or redistributes Apache IoTDB itself.

## License

Everything in this organization is [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0), including code that was
originally published under another permissive license; in those cases the upstream copyright notice and license text
are preserved in the repository's `NOTICE` file and `licenses/` directory. Contributions are accepted under Apache-2.0.

---

## 中文简介

**官方生态先行。** Apache IoTDB 主项目的连接器与工具都在
[apache/iotdb-extras](https://github.com/apache/iotdb-extras)：Flink / Spark / Hadoop / Hive / Zeppelin、Grafana、
MyBatis、Spring Boot Starter、Kubernetes Operator 与 Helm、IoTDB Collector、Metric scrape、ThingsBoard 适配器。
如果官方组件已覆盖你的场景，请优先用官方实现；本组织补的是官方尚未覆盖的部分：MQTT 存储扩展、Node-RED、Python ORM、
量化与地震等垂直接入，以及桌面端与浏览器端工具。

**其他项目。** 本组织之外、自己做了 IoTDB 支持的项目也会列在首页，仅作索引：我们不做测试、不做背书、也不维护，
各自的支持策略与发版节奏由项目自己定。只要有一个可核查的凭据（发版说明、代码路径或已合入的 PR）就会收录；任何被收录
的项目如果认为不应出现在这里，联系我们即下线。

**欢迎提生态需求。** 想要某个项目支持 IoTDB？在 [这里提 integration request]
(https://github.com/iotdb-ecosystem/.github/issues/new?template=integration_request.yml)：
一个 issue 一个目标项目，写清使用场景、该项目已有的时序库集成（PR 或文件路径最有说服力）、适合 Tree 还是 Table 模型，
以及你能不能参与实现。

本组织是围绕 **Apache IoTDB** 的第三方开源集成集合：Kafka / Pulsar / Flink / HiveMQ 等写入通道，Python 与 Java 的
客户端、ORM 与存储适配器，以及桌面端与浏览器端的管理工具。

**欢迎贡献生态。** 问题反馈、文档修正、新的集成与新的项目都欢迎，先开 issue 讨论；流程见
[CONTRIBUTING.md](https://github.com/iotdb-ecosystem/.github/blob/main/CONTRIBUTING.md)。

**欢迎上游认领。** 标记为 *Upstream candidate* 的项目就是写给拥有对应扩展点的上游项目（例如 `apache/iotdb-extras`、
Pulsar 连接器目录、HiveMQ 社区扩展）的。如果你维护其中某个项目，不必重新实现：在本仓库开一个 issue，我们可以把仓库
转移给你、移交维护权，或按你们的规范共同维护。

**定位。** 天谋科技（Timecho）的工程师参与建设本组织，但本组织是独立社区项目，**不是** Timecho 官方产品，
也与 Apache 软件基金会及 Apache IoTDB 项目**无隶属、无背书、无赞助关系**。

**许可。** 本组织所有代码均为 Apache-2.0；对源自其他宽松许可协议的代码，上游版权声明与许可文本保留在各自仓库的
`NOTICE` 与 `licenses/` 目录中。
