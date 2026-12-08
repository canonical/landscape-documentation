```{mermaid}
flowchart TD
    accTitle: Landscape Server 26.04 LTS and later charm architecture
    accDescr: A client connects over HTTPS to HAProxy in a Juju model. HAProxy routes traffic to three Landscape Server units, Debarchive, and the task handler. A TLS provider supplies certificates.
    Client([Client])
    TLS[TLS Provider]
    subgraph model[Juju model]
        HAProxy["HAProxy<br/>2.8/stable"]
        LS0[landscape-server/0]
        LS1[landscape-server/1]
        LS2[landscape-server/2]
        PG[(PostgreSQL)]
        RMQ[RabbitMQ Server]
        DA[landscape-debarchive]
        TH[landscape-task-handler]
    end
    TLS -- certificates --> HAProxy
    TLS -- certificates --> TH
    Client -- HTTPS --> HAProxy
    HAProxy -- haproxy-route --> LS0
    HAProxy -- haproxy-route --> LS1
    HAProxy -- haproxy-route --> LS2
    LS0 & LS1 & LS2 --- PG
    LS0 & LS1 & LS2 --- RMQ
    LS0 -- debarchive --> DA
    DA --- PG
    HAProxy -- debarchive-haproxy-route --> DA
    LS0 -- task-handler --> TH
    TH --- PG
    HAProxy -- grpc-haproxy-route --> TH
```

```{dropdown} Diagram description
The Juju model contains HAProxy (`2.8/stable`), three Landscape Server units (`landscape-server/0`, `landscape-server/1`, and `landscape-server/2`), PostgreSQL, RabbitMQ Server, `landscape-debarchive`, and `landscape-task-handler`. The client and the TLS provider are outside the model.

- The client connects to HAProxy over HTTPS.
- The TLS provider supplies certificates to HAProxy and `landscape-task-handler`.
- HAProxy routes traffic to each Landscape Server unit using `haproxy-route`.
- Each Landscape Server unit connects to PostgreSQL and RabbitMQ Server.
- `landscape-server/0` connects to `landscape-debarchive` using `debarchive`, and to `landscape-task-handler` using `task-handler`.
- HAProxy routes traffic to `landscape-debarchive` using `debarchive-haproxy-route`, and to `landscape-task-handler` using `grpc-haproxy-route`.
- `landscape-debarchive` and `landscape-task-handler` connect to PostgreSQL.
```
