# IoTDB Ecosystem

Community-built connectors, adapters and tools for **Apache IoTDB**, developed in the open under this organization.

> **This is not an official project.** This organization is an independent community effort. It is not affiliated with,
> endorsed by, or sponsored by the Apache Software Foundation, the Apache IoTDB project, or Timecho.
> "Apache", "Apache IoTDB" and the IoTDB logo are trademarks of the Apache Software Foundation.

## Connectors and ingestion

| Project | What it does | Stack | Status |
|---|---|---|---|
| [iotdb-kafka-connect](https://github.com/iotdb-ecosystem/iotdb-kafka-connect) | Kafka Connect sink that writes record batches to IoTDB through the Table REST v1 `insertTablet` endpoint | Java | Upstream candidate |
| [kafka-flink-iotdb-sink](https://github.com/iotdb-ecosystem/kafka-flink-iotdb-sink) | Flink job that consumes JSON events from Kafka and writes measurements through the Tree REST API | Java | Upstream candidate |
| [pulsar-io-iotdb-sink](https://github.com/iotdb-ecosystem/pulsar-io-iotdb-sink) | Apache Pulsar IO sink that maps JSON messages onto IoTDB Table TAG/FIELD columns | Kotlin | Upstream candidate |
| [hivemq-iotdb-extension](https://github.com/iotdb-ecosystem/hivemq-iotdb-extension) | HiveMQ storage extension persisting inbound MQTT publishes to IoTDB over REST v2 | Java | Upstream candidate |
| [hivemq-iotdb-jdsl-extension](https://github.com/iotdb-ecosystem/hivemq-iotdb-jdsl-extension) | HiveMQ extension that maps MQTT JSON payloads to IoTDB table records with configurable JDSL templates | Java | Upstream candidate |
| [node-red-contrib-iotdb](https://github.com/iotdb-ecosystem/node-red-contrib-iotdb) | Node-RED nodes for running SQL against IoTDB through its REST API | JavaScript | Independent |
| [seedlink-iotdb-connector](https://github.com/iotdb-ecosystem/seedlink-iotdb-connector) | SeedLink seismic waveform reader (ObsPy) that writes timestamped measurements to IoTDB | Python | Independent |

## Clients, ORM and storage adapters

| Project | What it does | Stack | Status |
|---|---|---|---|
| [iotdb-tree-orm](https://github.com/iotdb-ecosystem/iotdb-tree-orm) | JDBC ORM provider for the IoTDB Tree model, with Spring Boot auto-configuration | Java | Upstream candidate |
| [crown-iotdb-client](https://github.com/iotdb-ecosystem/crown-iotdb-client) | ORM-style Python client for IoTDB REST v2 over the Tree model | Python | Independent |
| [vnpy-iotdb-storage](https://github.com/iotdb-ecosystem/vnpy-iotdb-storage) | VeighNa (vn.py) database adapter that stores bar and tick history in IoTDB | Python | Independent |

## Tools and user interfaces

| Project | What it does | Stack | Status |
|---|---|---|---|
| [iotdb-data-browser](https://github.com/iotdb-ecosystem/iotdb-data-browser) | Desktop application for browsing IoTDB data, running SQL and inspecting results | Electron | Independent |
| [iotdb-rest-dashboard](https://github.com/iotdb-ecosystem/iotdb-rest-dashboard) | Dependency-free browser SQL console and CSV exporter for the IoTDB REST API | JavaScript | Independent |

## What you need

- Apache IoTDB 1.3 or 2.x, with the REST service enabled on the server (default port `18080`).
- Each project documents its own minimum IoTDB version and data model (Tree or Table) in `## Compatibility`.
- No project in this organization ships or redistributes Apache IoTDB itself.

## Status legend

- **Upstream candidate** — written to be contributed to the project that owns the extension point (for example `apache/iotdb-extras`).
- **Independent** — maintained here for the long term; please open issues on the project repository.

## Contributing

Read [CONTRIBUTING.md](https://github.com/iotdb-ecosystem/.github/blob/main/CONTRIBUTING.md). Bug reports and feature
requests are welcome on the individual repositories; proposing a new project is an issue on this repository.

## 中文简介

本组织是围绕 **Apache IoTDB** 的第三方开源集成集合：Kafka / Pulsar / Flink / HiveMQ 等写入通道，
Python 与 Java 的客户端、ORM 与存储适配器，以及桌面与浏览器端的管理工具。

本组织为独立社区项目，与 Apache 软件基金会、Apache IoTDB 项目及天谋科技（Timecho）**无隶属或背书关系**。
每个仓库的 README 都写明了它支持哪一版 IoTDB、使用 Tree 还是 Table 模型，以及处于「上游候选」还是「独立维护」状态。

## License

Each project keeps its own license; see the `LICENSE` file in the repository. Contributions are accepted under the
license of the repository they target.
