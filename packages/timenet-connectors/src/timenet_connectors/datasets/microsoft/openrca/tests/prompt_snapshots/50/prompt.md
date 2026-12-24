# Bank · Two failures in the same interval

`microsoft/openrca@2.0.0` · `OpenRCAPromptRenderer()`

## Input

```text
Investigate the incident using the daily recording.
deployment: Bank
timezone: Asia/Shanghai
Use iter_telemetry(record, table) for daily baselines and add window=incident_window for the incident, including its final second.
The tool yields Arrow tables. Filter a metric by passing its identifiers as keyword arguments. Times in unix_us are Unix microseconds.
Available tables: log/log_service.csv, metric/metric_app.csv, metric/metric_container.csv, trace/trace_span.csv

system_notes:
1. The system is a banking platform made of microservices.
2. metric/metric_app.csv has the measurements rr, sr, cnt and mrt for each service in the tc column.
3. metric/metric_container.csv has many different metrics. Their names are in the kpi_name column.

Allowed components:
1. apache01
2. apache02
3. Tomcat01
4. Tomcat02
5. Tomcat04
6. Tomcat03
7. MG01
8. MG02
9. IG01
10. IG02
11. Mysql01
12. Mysql02
13. Redis01
14. Redis02
Allowed reasons:
1. high CPU usage
2. high memory usage
3. network latency
4. network packet loss
5. high disk I/O read usage
6. high disk space usage
7. high JVM CPU load
8. JVM Out of Memory (OOM) Heap

During the specified time range of March 4, 2021, from 19:30 to 20:00, there were two failures detected. The exact time of occurrence for the root cause and the specific components involved in these failures are currently unknown. Your task is to identify the root cause occurrence datetime and the affected components.

Return only a JSON object with one entry per root cause, numbered "1", "2" and so on.
Each entry must be an object. Include only the requested keys in this order:
"root cause occurrence datetime" (local YYYY-MM-DD HH:MM:SS),
"root cause component" (an allowed component),
"root cause reason" (an allowed reason).
```

## Target

```text
{"1":{"root cause occurrence datetime":"2021-03-04 19:36:00","root cause component":"MG02"},"2":{"root cause occurrence datetime":"2021-03-04 19:49:00","root cause component":"Tomcat03"}}
```
