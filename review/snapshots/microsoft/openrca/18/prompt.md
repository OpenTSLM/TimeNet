# microsoft/openrca@1.0.0 · Task 18 · AnswerTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  root_cause_component_candidates (Closed component vocabulary supplied to the official OpenRCA agent.):
    1. apache01
    2. apache02
    3. Tomcat01
    4. Tomcat02
    5. Tomcat03
    6. Tomcat04
    7. MG01
    8. MG02
    9. IG01
    10. IG02
    11. Mysql01
    12. Mysql02
    13. Redis01
    14. Redis02
  root_cause_reason_candidates (Closed reason vocabulary supplied to the official OpenRCA agent.):
    1. high CPU usage
    2. high memory usage
    3. network latency
    4. network packet loss
    5. high disk I/O read usage
    6. high disk space usage
    7. high JVM CPU load
    8. JVM Out of Memory (OOM) Heap
  system_context (System and telemetry semantics supplied to the official OpenRCA agent.):
    A banking microservice platform. Application metrics contain request rate, success rate, request count, and mean response time. Container metrics contain resource KPIs. Metrics and logs use Unix seconds. Bank trace files normally use Unix milliseconds, but three published days unexpectedly use Unix seconds; the connector validates and normalizes either form.
  telemetry_schema (Machine-readable mapping from raw telemetry files to row-aligned Signals.):
    [{"file":"metric/metric_app.csv","source_timestamp_unit":"seconds","timestamp_factor_to_us":1000000,"group_columns":["tc"],"signal_columns":["rr","sr","cnt","mrt"]},{"file":"metric/metric_container.csv","source_timestamp_unit":"seconds","timestamp_factor_to_us":1000000,"group_columns":[],"signal_columns":["cmdb_id","kpi_name","value"]},{"file":"trace/trace_span.csv","source_timestamp_unit":"seconds_or_milliseconds","timestamp_factor_to_us":1000,"group_columns":[],"signal_columns":["cmdb_id","parent_id","span_id","trace_id","duration"]},{"file":"log/log_service.csv","source_timestamp_unit":"seconds","timestamp_factor_to_us":1000000,"group_columns":["cmdb_id","log_name"],"signal_columns":["log_id","value"]}]
  timezone (Timezone required by the benchmark for incident timestamps.):
    Asia/Shanghai
  incident_window (Thirty-minute incident interval stated in the source question.) (1860-3660 s)
  Source: logs
    Source: log_service.csv
      Source: cmdb_id=Mysql01, log_name=error
        Source: part 00000
```

<!-- signal: log_id, 42968-72411.000001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 42968-72411.000001 s.
```

<!-- signal: value, 42968-72411.000001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 42968-72411.000001 s.
```

```text
      Source: cmdb_id=Mysql01, log_name=slow
        Source: part 00000
```

<!-- signal: log_id, 125-86176.000001 s, 3392 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 125-86176.000001 s.
```

<!-- signal: value, 125-86176.000001 s, 3392 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 125-86176.000001 s.
```

```text
      Source: cmdb_id=Mysql02, log_name=error
        Source: part 00000
```

<!-- signal: log_id, 72-64570.000001 s, 7 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 72-64570.000001 s.
```

<!-- signal: value, 72-64570.000001 s, 7 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 72-64570.000001 s.
```

```text
      Source: cmdb_id=Mysql02, log_name=slow
        Source: part 00000
```

<!-- signal: log_id, 81721-86177.000001 s, 1495 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 81721-86177.000001 s.
```

<!-- signal: value, 81721-86177.000001 s, 1495 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 81721-86177.000001 s.
```

```text
      Source: cmdb_id=Tomcat01, log_name=gc
        Source: part 00000
```

<!-- signal: log_id, 235-85835.000001 s, 603 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 235-85835.000001 s.
```

<!-- signal: value, 235-85835.000001 s, 603 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 235-85835.000001 s.
```

```text
      Source: cmdb_id=Tomcat01, log_name=localhost_access_log
        Source: part 00000
```

<!-- signal: log_id, 60-61620.000001 s, 248321 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 60-61620.000001 s.
```

<!-- signal: value, 60-61620.000001 s, 248321 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 60-61620.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 61620-62885.000001 s, 8323 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 61620-62885.000001 s.
```

<!-- signal: value, 61620-62885.000001 s, 8323 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 61620-62885.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 62885-86162.000001 s, 72999 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 62885-86162.000001 s.
```

<!-- signal: value, 62885-86162.000001 s, 72999 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 62885-86162.000001 s.
```

```text
      Source: cmdb_id=Tomcat02, log_name=catalina
        Source: part 00000
```

<!-- signal: log_id, 66974-66983.000001 s, 6 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 66974-66983.000001 s.
```

<!-- signal: value, 66974-66983.000001 s, 6 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 66974-66983.000001 s.
```

```text
      Source: cmdb_id=Tomcat02, log_name=gc
        Source: part 00000
```

<!-- signal: log_id, 154-86122.000001 s, 2051 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 154-86122.000001 s.
```

<!-- signal: value, 154-86122.000001 s, 2051 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 154-86122.000001 s.
```

```text
      Source: cmdb_id=Tomcat02, log_name=localhost_access_log
        Source: part 00000
```

<!-- signal: log_id, 60-53966.000001 s, 187088 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 60-53966.000001 s.
```

<!-- signal: value, 60-53966.000001 s, 187088 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 60-53966.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 53966-86169.000001 s, 141165 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 53966-86169.000001 s.
```

<!-- signal: value, 53966-86169.000001 s, 141165 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 53966-86169.000001 s.
```

```text
      Source: cmdb_id=Tomcat03, log_name=gc
        Source: part 00000
```

<!-- signal: log_id, 251-85939.000001 s, 588 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 251-85939.000001 s.
```

<!-- signal: value, 251-85939.000001 s, 588 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 251-85939.000001 s.
```

```text
      Source: cmdb_id=Tomcat03, log_name=localhost_access_log
        Source: part 00000
```

<!-- signal: log_id, 60-43678.000001 s, 120391 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 60-43678.000001 s.
```

<!-- signal: value, 60-43678.000001 s, 120391 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 60-43678.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 43679-86172.000001 s, 206116 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 43679-86172.000001 s.
```

<!-- signal: value, 43679-86172.000001 s, 206116 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 43679-86172.000001 s.
```

```text
      Source: cmdb_id=Tomcat04, log_name=gc
        Source: part 00000
```

<!-- signal: log_id, 164-85893.000001 s, 600 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 164-85893.000001 s.
```

<!-- signal: value, 164-85893.000001 s, 600 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 164-85893.000001 s.
```

```text
      Source: cmdb_id=Tomcat04, log_name=localhost_access_log
        Source: part 00000
```

<!-- signal: log_id, 60-36058.000001 s, 55428 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 60-36058.000001 s.
```

<!-- signal: value, 60-36058.000001 s, 55428 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 60-36058.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 36058-74903.000001 s, 248321 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 36058-74903.000001 s.
```

<!-- signal: value, 36058-74903.000001 s, 248321 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 36058-74903.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 74904-74911.000001 s, 30 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 74904-74911.000001 s.
```

<!-- signal: value, 74904-74911.000001 s, 30 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 74904-74911.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 74911-79249.000001 s, 13793 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 74911-79249.000001 s.
```

<!-- signal: value, 74911-79249.000001 s, 13793 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 74911-79249.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: log_id, 79249-86165.000001 s, 11171 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 79249-86165.000001 s.
```

<!-- signal: value, 79249-86165.000001 s, 11171 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 79249-86165.000001 s.
```

```text
      Source: cmdb_id=apache02, log_name=apache_access_log
        Source: part 00000
```

<!-- signal: log_id, 60-43064.000001 s, 232794 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 60-43064.000001 s.
```

<!-- signal: value, 60-43064.000001 s, 232794 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 60-43064.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 43064-44499.000001 s, 18179 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 43064-44499.000001 s.
```

<!-- signal: value, 43064-44499.000001 s, 18179 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 43064-44499.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 44499-60853.000001 s, 232735 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 44499-60853.000001 s.
```

<!-- signal: value, 44499-60853.000001 s, 232735 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 44499-60853.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 60853-60853.000001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 60853-60853.000001 s.
```

<!-- signal: value, 60853-60853.000001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 60853-60853.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: log_id, 60853-62975.000001 s, 29406 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 60853-62975.000001 s.
```

<!-- signal: value, 60853-62975.000001 s, 29406 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 60853-62975.000001 s.
```

```text
        Source: part 00005
```

<!-- signal: log_id, 62975-86167.000001 s, 140606 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 62975-86167.000001 s.
```

<!-- signal: value, 62975-86167.000001 s, 140606 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 62975-86167.000001 s.
```

```text
  Source: metrics
    Source: metric_app.csv
      Source: tc=ServiceTest1
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1308 values -->
![cnt](signal-55-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1308 values -->
![mrt](signal-56-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1308 values -->
![rr](signal-57-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1308 values -->
![sr](signal-58-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
      Source: tc=ServiceTest10
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1257 values -->
![cnt](signal-59-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1257 values -->
![mrt](signal-60-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1257 values -->
![rr](signal-61-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1257 values -->
![sr](signal-62-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
      Source: tc=ServiceTest11
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1250 values -->
![cnt](signal-63-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1250 values -->
![mrt](signal-64-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1250 values -->
![rr](signal-65-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1250 values -->
![sr](signal-66-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
      Source: tc=ServiceTest2
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1256 values -->
![cnt](signal-67-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1256 values -->
![mrt](signal-68-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1256 values -->
![rr](signal-69-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1256 values -->
![sr](signal-70-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
      Source: tc=ServiceTest3
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1263 values -->
![cnt](signal-71-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1263 values -->
![mrt](signal-72-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1263 values -->
![rr](signal-73-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1263 values -->
![sr](signal-74-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
      Source: tc=ServiceTest4
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1264 values -->
![cnt](signal-75-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1264 values -->
![mrt](signal-76-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1264 values -->
![rr](signal-77-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1264 values -->
![sr](signal-78-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
      Source: tc=ServiceTest5
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1279 values -->
![cnt](signal-79-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1279 values -->
![mrt](signal-80-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1279 values -->
![rr](signal-81-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1279 values -->
![sr](signal-82-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
      Source: tc=ServiceTest6
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1266 values -->
![cnt](signal-83-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1266 values -->
![mrt](signal-84-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1266 values -->
![rr](signal-85-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1266 values -->
![sr](signal-86-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
      Source: tc=ServiceTest7
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1259 values -->
![cnt](signal-87-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1259 values -->
![mrt](signal-88-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1259 values -->
![rr](signal-89-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1259 values -->
![sr](signal-90-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
      Source: tc=ServiceTest8
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1270 values -->
![cnt](signal-91-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1270 values -->
![mrt](signal-92-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1270 values -->
![rr](signal-93-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1270 values -->
![sr](signal-94-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
      Source: tc=ServiceTest9
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1244 values -->
![cnt](signal-95-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1244 values -->
![mrt](signal-96-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1244 values -->
![rr](signal-97-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1244 values -->
![sr](signal-98-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
    Source: metric_container.csv
      Source: all rows
        Source: part 00000
```

<!-- signal: cmdb_id, 60-18540.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 60-18540.000001 s.
```

<!-- signal: kpi_name, 60-18540.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 60-18540.000001 s.
```

<!-- signal: value, 60-18540.000001 s, 262144 values -->
![value](signal-101-value.svg)

```text
          Channel value: OpenRCA metric_container value, 60-18540.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: cmdb_id, 18540-36840.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 18540-36840.000001 s.
```

<!-- signal: kpi_name, 18540-36840.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 18540-36840.000001 s.
```

<!-- signal: value, 18540-36840.000001 s, 262144 values -->
![value](signal-104-value.svg)

```text
          Channel value: OpenRCA metric_container value, 18540-36840.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: cmdb_id, 36840-55440.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 36840-55440.000001 s.
```

<!-- signal: kpi_name, 36840-55440.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 36840-55440.000001 s.
```

<!-- signal: value, 36840-55440.000001 s, 262144 values -->
![value](signal-107-value.svg)

```text
          Channel value: OpenRCA metric_container value, 36840-55440.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: cmdb_id, 55440-73920.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 55440-73920.000001 s.
```

<!-- signal: kpi_name, 55440-73920.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 55440-73920.000001 s.
```

<!-- signal: value, 55440-73920.000001 s, 262144 values -->
![value](signal-110-value.svg)

```text
          Channel value: OpenRCA metric_container value, 55440-73920.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: cmdb_id, 73920-86400.000001 s, 180448 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 73920-86400.000001 s.
```

<!-- signal: kpi_name, 73920-86400.000001 s, 180448 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 73920-86400.000001 s.
```

<!-- signal: value, 73920-86400.000001 s, 180448 values -->
![value](signal-113-value.svg)

```text
          Channel value: OpenRCA metric_container value, 73920-86400.000001 s.
```

```text
  Source: traces
    Source: trace_span.csv
      Source: all rows
        Source: part 00000
```

<!-- signal: cmdb_id, 55.912-1971.114001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 55.912-1971.114001 s.
```

<!-- signal: duration, 55.912-1971.114001 s, 262144 values -->
![duration](signal-115-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 55.912-1971.114001 s.
```

<!-- signal: parent_id, 55.912-1971.114001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 55.912-1971.114001 s.
```

<!-- signal: span_id, 55.912-1971.114001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 55.912-1971.114001 s.
```

<!-- signal: trace_id, 55.912-1971.114001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 55.912-1971.114001 s.
```

```text
        Source: part 00001
```

<!-- signal: cmdb_id, 1971.115-9754.007001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 1971.115-9754.007001 s.
```

<!-- signal: duration, 1971.115-9754.007001 s, 262144 values -->
![duration](signal-120-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 1971.115-9754.007001 s.
```

<!-- signal: parent_id, 1971.115-9754.007001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 1971.115-9754.007001 s.
```

<!-- signal: span_id, 1971.115-9754.007001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 1971.115-9754.007001 s.
```

<!-- signal: trace_id, 1971.115-9754.007001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 1971.115-9754.007001 s.
```

```text
        Source: part 00002
```

<!-- signal: cmdb_id, 9754.012-26257.102001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 9754.012-26257.102001 s.
```

<!-- signal: duration, 9754.012-26257.102001 s, 262144 values -->
![duration](signal-125-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 9754.012-26257.102001 s.
```

<!-- signal: parent_id, 9754.012-26257.102001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 9754.012-26257.102001 s.
```

<!-- signal: span_id, 9754.012-26257.102001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 9754.012-26257.102001 s.
```

<!-- signal: trace_id, 9754.012-26257.102001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 9754.012-26257.102001 s.
```

```text
        Source: part 00003
```

<!-- signal: cmdb_id, 26257.102-29115.660001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 26257.102-29115.660001 s.
```

<!-- signal: duration, 26257.102-29115.660001 s, 262144 values -->
![duration](signal-130-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 26257.102-29115.660001 s.
```

<!-- signal: parent_id, 26257.102-29115.660001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 26257.102-29115.660001 s.
```

<!-- signal: span_id, 26257.102-29115.660001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 26257.102-29115.660001 s.
```

<!-- signal: trace_id, 26257.102-29115.660001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 26257.102-29115.660001 s.
```

```text
        Source: part 00004
```

<!-- signal: cmdb_id, 29115.661-30486.745001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 29115.661-30486.745001 s.
```

<!-- signal: duration, 29115.661-30486.745001 s, 262144 values -->
![duration](signal-135-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 29115.661-30486.745001 s.
```

<!-- signal: parent_id, 29115.661-30486.745001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 29115.661-30486.745001 s.
```

<!-- signal: span_id, 29115.661-30486.745001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 29115.661-30486.745001 s.
```

<!-- signal: trace_id, 29115.661-30486.745001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 29115.661-30486.745001 s.
```

```text
        Source: part 00005
```

<!-- signal: cmdb_id, 30486.758-31525.528001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 30486.758-31525.528001 s.
```

<!-- signal: duration, 30486.758-31525.528001 s, 262144 values -->
![duration](signal-140-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 30486.758-31525.528001 s.
```

<!-- signal: parent_id, 30486.758-31525.528001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 30486.758-31525.528001 s.
```

<!-- signal: span_id, 30486.758-31525.528001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 30486.758-31525.528001 s.
```

<!-- signal: trace_id, 30486.758-31525.528001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 30486.758-31525.528001 s.
```

```text
        Source: part 00006
```

<!-- signal: cmdb_id, 31525.532-32344.830001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 31525.532-32344.830001 s.
```

<!-- signal: duration, 31525.532-32344.830001 s, 262144 values -->
![duration](signal-145-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 31525.532-32344.830001 s.
```

<!-- signal: parent_id, 31525.532-32344.830001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 31525.532-32344.830001 s.
```

<!-- signal: span_id, 31525.532-32344.830001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 31525.532-32344.830001 s.
```

<!-- signal: trace_id, 31525.532-32344.830001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 31525.532-32344.830001 s.
```

```text
        Source: part 00007
```

<!-- signal: cmdb_id, 32344.83-32857.484001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 32344.83-32857.484001 s.
```

<!-- signal: duration, 32344.83-32857.484001 s, 262144 values -->
![duration](signal-150-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 32344.83-32857.484001 s.
```

<!-- signal: parent_id, 32344.83-32857.484001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 32344.83-32857.484001 s.
```

<!-- signal: span_id, 32344.83-32857.484001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 32344.83-32857.484001 s.
```

<!-- signal: trace_id, 32344.83-32857.484001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 32344.83-32857.484001 s.
```

```text
        Source: part 00008
```

<!-- signal: cmdb_id, 32857.486-33310.402001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 32857.486-33310.402001 s.
```

<!-- signal: duration, 32857.486-33310.402001 s, 262144 values -->
![duration](signal-155-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 32857.486-33310.402001 s.
```

<!-- signal: parent_id, 32857.486-33310.402001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 32857.486-33310.402001 s.
```

<!-- signal: span_id, 32857.486-33310.402001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 32857.486-33310.402001 s.
```

<!-- signal: trace_id, 32857.486-33310.402001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 32857.486-33310.402001 s.
```

```text
        Source: part 00009
```

<!-- signal: cmdb_id, 33310.403-33777.821001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 33310.403-33777.821001 s.
```

<!-- signal: duration, 33310.403-33777.821001 s, 262144 values -->
![duration](signal-160-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 33310.403-33777.821001 s.
```

<!-- signal: parent_id, 33310.403-33777.821001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 33310.403-33777.821001 s.
```

<!-- signal: span_id, 33310.403-33777.821001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 33310.403-33777.821001 s.
```

<!-- signal: trace_id, 33310.403-33777.821001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 33310.403-33777.821001 s.
```

```text
        Source: part 00010
```

<!-- signal: cmdb_id, 33777.822-34171.152001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 33777.822-34171.152001 s.
```

<!-- signal: duration, 33777.822-34171.152001 s, 262144 values -->
![duration](signal-165-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 33777.822-34171.152001 s.
```

<!-- signal: parent_id, 33777.822-34171.152001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 33777.822-34171.152001 s.
```

<!-- signal: span_id, 33777.822-34171.152001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 33777.822-34171.152001 s.
```

<!-- signal: trace_id, 33777.822-34171.152001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 33777.822-34171.152001 s.
```

```text
        Source: part 00011
```

<!-- signal: cmdb_id, 34171.152-34585.534001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 34171.152-34585.534001 s.
```

<!-- signal: duration, 34171.152-34585.534001 s, 262144 values -->
![duration](signal-170-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 34171.152-34585.534001 s.
```

<!-- signal: parent_id, 34171.152-34585.534001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 34171.152-34585.534001 s.
```

<!-- signal: span_id, 34171.152-34585.534001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 34171.152-34585.534001 s.
```

<!-- signal: trace_id, 34171.152-34585.534001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 34171.152-34585.534001 s.
```

```text
        Source: part 00012
```

<!-- signal: cmdb_id, 34585.535-34949.848001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 34585.535-34949.848001 s.
```

<!-- signal: duration, 34585.535-34949.848001 s, 262144 values -->
![duration](signal-175-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 34585.535-34949.848001 s.
```

<!-- signal: parent_id, 34585.535-34949.848001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 34585.535-34949.848001 s.
```

<!-- signal: span_id, 34585.535-34949.848001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 34585.535-34949.848001 s.
```

<!-- signal: trace_id, 34585.535-34949.848001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 34585.535-34949.848001 s.
```

```text
        Source: part 00013
```

<!-- signal: cmdb_id, 34949.848-35280.499001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 34949.848-35280.499001 s.
```

<!-- signal: duration, 34949.848-35280.499001 s, 262144 values -->
![duration](signal-180-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 34949.848-35280.499001 s.
```

<!-- signal: parent_id, 34949.848-35280.499001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 34949.848-35280.499001 s.
```

<!-- signal: span_id, 34949.848-35280.499001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 34949.848-35280.499001 s.
```

<!-- signal: trace_id, 34949.848-35280.499001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 34949.848-35280.499001 s.
```

```text
        Source: part 00014
```

<!-- signal: cmdb_id, 35280.5-35618.591001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 35280.5-35618.591001 s.
```

<!-- signal: duration, 35280.5-35618.591001 s, 262144 values -->
![duration](signal-185-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 35280.5-35618.591001 s.
```

<!-- signal: parent_id, 35280.5-35618.591001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 35280.5-35618.591001 s.
```

<!-- signal: span_id, 35280.5-35618.591001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 35280.5-35618.591001 s.
```

<!-- signal: trace_id, 35280.5-35618.591001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 35280.5-35618.591001 s.
```

```text
        Source: part 00015
```

<!-- signal: cmdb_id, 35618.591-35938.003001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 35618.591-35938.003001 s.
```

<!-- signal: duration, 35618.591-35938.003001 s, 262144 values -->
![duration](signal-190-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 35618.591-35938.003001 s.
```

<!-- signal: parent_id, 35618.591-35938.003001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 35618.591-35938.003001 s.
```

<!-- signal: span_id, 35618.591-35938.003001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 35618.591-35938.003001 s.
```

<!-- signal: trace_id, 35618.591-35938.003001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 35618.591-35938.003001 s.
```

```text
        Source: part 00016
```

<!-- signal: cmdb_id, 35938.004-36300.253001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 35938.004-36300.253001 s.
```

<!-- signal: duration, 35938.004-36300.253001 s, 262144 values -->
![duration](signal-195-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 35938.004-36300.253001 s.
```

<!-- signal: parent_id, 35938.004-36300.253001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 35938.004-36300.253001 s.
```

<!-- signal: span_id, 35938.004-36300.253001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 35938.004-36300.253001 s.
```

<!-- signal: trace_id, 35938.004-36300.253001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 35938.004-36300.253001 s.
```

```text
        Source: part 00017
```

<!-- signal: cmdb_id, 36300.254-36636.190001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 36300.254-36636.190001 s.
```

<!-- signal: duration, 36300.254-36636.190001 s, 262144 values -->
![duration](signal-200-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 36300.254-36636.190001 s.
```

<!-- signal: parent_id, 36300.254-36636.190001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 36300.254-36636.190001 s.
```

<!-- signal: span_id, 36300.254-36636.190001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 36300.254-36636.190001 s.
```

<!-- signal: trace_id, 36300.254-36636.190001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 36300.254-36636.190001 s.
```

```text
        Source: part 00018
```

<!-- signal: cmdb_id, 36636.19-36973.780001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 36636.19-36973.780001 s.
```

<!-- signal: duration, 36636.19-36973.780001 s, 262144 values -->
![duration](signal-205-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 36636.19-36973.780001 s.
```

<!-- signal: parent_id, 36636.19-36973.780001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 36636.19-36973.780001 s.
```

<!-- signal: span_id, 36636.19-36973.780001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 36636.19-36973.780001 s.
```

<!-- signal: trace_id, 36636.19-36973.780001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 36636.19-36973.780001 s.
```

```text
        Source: part 00019
```

<!-- signal: cmdb_id, 36973.78-37349.221001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 36973.78-37349.221001 s.
```

<!-- signal: duration, 36973.78-37349.221001 s, 262144 values -->
![duration](signal-210-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 36973.78-37349.221001 s.
```

<!-- signal: parent_id, 36973.78-37349.221001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 36973.78-37349.221001 s.
```

<!-- signal: span_id, 36973.78-37349.221001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 36973.78-37349.221001 s.
```

<!-- signal: trace_id, 36973.78-37349.221001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 36973.78-37349.221001 s.
```

```text
        Source: part 00020
```

<!-- signal: cmdb_id, 37349.221-37702.923001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 37349.221-37702.923001 s.
```

<!-- signal: duration, 37349.221-37702.923001 s, 262144 values -->
![duration](signal-215-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 37349.221-37702.923001 s.
```

<!-- signal: parent_id, 37349.221-37702.923001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 37349.221-37702.923001 s.
```

<!-- signal: span_id, 37349.221-37702.923001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 37349.221-37702.923001 s.
```

<!-- signal: trace_id, 37349.221-37702.923001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 37349.221-37702.923001 s.
```

```text
        Source: part 00021
```

<!-- signal: cmdb_id, 37702.924-38064.502001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 37702.924-38064.502001 s.
```

<!-- signal: duration, 37702.924-38064.502001 s, 262144 values -->
![duration](signal-220-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 37702.924-38064.502001 s.
```

<!-- signal: parent_id, 37702.924-38064.502001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 37702.924-38064.502001 s.
```

<!-- signal: span_id, 37702.924-38064.502001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 37702.924-38064.502001 s.
```

<!-- signal: trace_id, 37702.924-38064.502001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 37702.924-38064.502001 s.
```

```text
        Source: part 00022
```

<!-- signal: cmdb_id, 38064.503-38450.970001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 38064.503-38450.970001 s.
```

<!-- signal: duration, 38064.503-38450.970001 s, 262144 values -->
![duration](signal-225-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 38064.503-38450.970001 s.
```

<!-- signal: parent_id, 38064.503-38450.970001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 38064.503-38450.970001 s.
```

<!-- signal: span_id, 38064.503-38450.970001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 38064.503-38450.970001 s.
```

<!-- signal: trace_id, 38064.503-38450.970001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 38064.503-38450.970001 s.
```

```text
        Source: part 00023
```

<!-- signal: cmdb_id, 38450.973-38800.233001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 38450.973-38800.233001 s.
```

<!-- signal: duration, 38450.973-38800.233001 s, 262144 values -->
![duration](signal-230-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 38450.973-38800.233001 s.
```

<!-- signal: parent_id, 38450.973-38800.233001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 38450.973-38800.233001 s.
```

<!-- signal: span_id, 38450.973-38800.233001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 38450.973-38800.233001 s.
```

<!-- signal: trace_id, 38450.973-38800.233001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 38450.973-38800.233001 s.
```

```text
        Source: part 00024
```

<!-- signal: cmdb_id, 38800.242-39193.740001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 38800.242-39193.740001 s.
```

<!-- signal: duration, 38800.242-39193.740001 s, 262144 values -->
![duration](signal-235-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 38800.242-39193.740001 s.
```

<!-- signal: parent_id, 38800.242-39193.740001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 38800.242-39193.740001 s.
```

<!-- signal: span_id, 38800.242-39193.740001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 38800.242-39193.740001 s.
```

<!-- signal: trace_id, 38800.242-39193.740001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 38800.242-39193.740001 s.
```

```text
        Source: part 00025
```

<!-- signal: cmdb_id, 39193.746-39606.339001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 39193.746-39606.339001 s.
```

<!-- signal: duration, 39193.746-39606.339001 s, 262144 values -->
![duration](signal-240-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 39193.746-39606.339001 s.
```

<!-- signal: parent_id, 39193.746-39606.339001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 39193.746-39606.339001 s.
```

<!-- signal: span_id, 39193.746-39606.339001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 39193.746-39606.339001 s.
```

<!-- signal: trace_id, 39193.746-39606.339001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 39193.746-39606.339001 s.
```

```text
        Source: part 00026
```

<!-- signal: cmdb_id, 39606.34-40007.514001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 39606.34-40007.514001 s.
```

<!-- signal: duration, 39606.34-40007.514001 s, 262144 values -->
![duration](signal-245-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 39606.34-40007.514001 s.
```

<!-- signal: parent_id, 39606.34-40007.514001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 39606.34-40007.514001 s.
```

<!-- signal: span_id, 39606.34-40007.514001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 39606.34-40007.514001 s.
```

<!-- signal: trace_id, 39606.34-40007.514001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 39606.34-40007.514001 s.
```

```text
        Source: part 00027
```

<!-- signal: cmdb_id, 40007.514-40372.994001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 40007.514-40372.994001 s.
```

<!-- signal: duration, 40007.514-40372.994001 s, 262144 values -->
![duration](signal-250-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 40007.514-40372.994001 s.
```

<!-- signal: parent_id, 40007.514-40372.994001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 40007.514-40372.994001 s.
```

<!-- signal: span_id, 40007.514-40372.994001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 40007.514-40372.994001 s.
```

<!-- signal: trace_id, 40007.514-40372.994001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 40007.514-40372.994001 s.
```

```text
        Source: part 00028
```

<!-- signal: cmdb_id, 40372.994-40762.477001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 40372.994-40762.477001 s.
```

<!-- signal: duration, 40372.994-40762.477001 s, 262144 values -->
![duration](signal-255-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 40372.994-40762.477001 s.
```

<!-- signal: parent_id, 40372.994-40762.477001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 40372.994-40762.477001 s.
```

<!-- signal: span_id, 40372.994-40762.477001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 40372.994-40762.477001 s.
```

<!-- signal: trace_id, 40372.994-40762.477001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 40372.994-40762.477001 s.
```

```text
        Source: part 00029
```

<!-- signal: cmdb_id, 40762.477-41174.422001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 40762.477-41174.422001 s.
```

<!-- signal: duration, 40762.477-41174.422001 s, 262144 values -->
![duration](signal-260-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 40762.477-41174.422001 s.
```

<!-- signal: parent_id, 40762.477-41174.422001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 40762.477-41174.422001 s.
```

<!-- signal: span_id, 40762.477-41174.422001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 40762.477-41174.422001 s.
```

<!-- signal: trace_id, 40762.477-41174.422001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 40762.477-41174.422001 s.
```

```text
        Source: part 00030
```

<!-- signal: cmdb_id, 41174.428-41593.886001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 41174.428-41593.886001 s.
```

<!-- signal: duration, 41174.428-41593.886001 s, 262144 values -->
![duration](signal-265-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 41174.428-41593.886001 s.
```

<!-- signal: parent_id, 41174.428-41593.886001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 41174.428-41593.886001 s.
```

<!-- signal: span_id, 41174.428-41593.886001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 41174.428-41593.886001 s.
```

<!-- signal: trace_id, 41174.428-41593.886001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 41174.428-41593.886001 s.
```

```text
        Source: part 00031
```

<!-- signal: cmdb_id, 41593.887-42042.402001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 41593.887-42042.402001 s.
```

<!-- signal: duration, 41593.887-42042.402001 s, 262144 values -->
![duration](signal-270-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 41593.887-42042.402001 s.
```

<!-- signal: parent_id, 41593.887-42042.402001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 41593.887-42042.402001 s.
```

<!-- signal: span_id, 41593.887-42042.402001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 41593.887-42042.402001 s.
```

<!-- signal: trace_id, 41593.887-42042.402001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 41593.887-42042.402001 s.
```

```text
        Source: part 00032
```

<!-- signal: cmdb_id, 42042.402-42474.579001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 42042.402-42474.579001 s.
```

<!-- signal: duration, 42042.402-42474.579001 s, 262144 values -->
![duration](signal-275-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 42042.402-42474.579001 s.
```

<!-- signal: parent_id, 42042.402-42474.579001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 42042.402-42474.579001 s.
```

<!-- signal: span_id, 42042.402-42474.579001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 42042.402-42474.579001 s.
```

<!-- signal: trace_id, 42042.402-42474.579001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 42042.402-42474.579001 s.
```

```text
        Source: part 00033
```

<!-- signal: cmdb_id, 42474.58-42980.553001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 42474.58-42980.553001 s.
```

<!-- signal: duration, 42474.58-42980.553001 s, 262144 values -->
![duration](signal-280-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 42474.58-42980.553001 s.
```

<!-- signal: parent_id, 42474.58-42980.553001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 42474.58-42980.553001 s.
```

<!-- signal: span_id, 42474.58-42980.553001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 42474.58-42980.553001 s.
```

<!-- signal: trace_id, 42474.58-42980.553001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 42474.58-42980.553001 s.
```

```text
        Source: part 00034
```

<!-- signal: cmdb_id, 42980.553-43485.328001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 42980.553-43485.328001 s.
```

<!-- signal: duration, 42980.553-43485.328001 s, 262144 values -->
![duration](signal-285-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 42980.553-43485.328001 s.
```

<!-- signal: parent_id, 42980.553-43485.328001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 42980.553-43485.328001 s.
```

<!-- signal: span_id, 42980.553-43485.328001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 42980.553-43485.328001 s.
```

<!-- signal: trace_id, 42980.553-43485.328001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 42980.553-43485.328001 s.
```

```text
        Source: part 00035
```

<!-- signal: cmdb_id, 43485.328-44008.940001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 43485.328-44008.940001 s.
```

<!-- signal: duration, 43485.328-44008.940001 s, 262144 values -->
![duration](signal-290-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 43485.328-44008.940001 s.
```

<!-- signal: parent_id, 43485.328-44008.940001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 43485.328-44008.940001 s.
```

<!-- signal: span_id, 43485.328-44008.940001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 43485.328-44008.940001 s.
```

<!-- signal: trace_id, 43485.328-44008.940001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 43485.328-44008.940001 s.
```

```text
        Source: part 00036
```

<!-- signal: cmdb_id, 44008.943-44554.824001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 44008.943-44554.824001 s.
```

<!-- signal: duration, 44008.943-44554.824001 s, 262144 values -->
![duration](signal-295-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 44008.943-44554.824001 s.
```

<!-- signal: parent_id, 44008.943-44554.824001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 44008.943-44554.824001 s.
```

<!-- signal: span_id, 44008.943-44554.824001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 44008.943-44554.824001 s.
```

<!-- signal: trace_id, 44008.943-44554.824001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 44008.943-44554.824001 s.
```

```text
        Source: part 00037
```

<!-- signal: cmdb_id, 44554.825-45151.055001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 44554.825-45151.055001 s.
```

<!-- signal: duration, 44554.825-45151.055001 s, 262144 values -->
![duration](signal-300-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 44554.825-45151.055001 s.
```

<!-- signal: parent_id, 44554.825-45151.055001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 44554.825-45151.055001 s.
```

<!-- signal: span_id, 44554.825-45151.055001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 44554.825-45151.055001 s.
```

<!-- signal: trace_id, 44554.825-45151.055001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 44554.825-45151.055001 s.
```

```text
        Source: part 00038
```

<!-- signal: cmdb_id, 45151.056-45731.521001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 45151.056-45731.521001 s.
```

<!-- signal: duration, 45151.056-45731.521001 s, 262144 values -->
![duration](signal-305-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 45151.056-45731.521001 s.
```

<!-- signal: parent_id, 45151.056-45731.521001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 45151.056-45731.521001 s.
```

<!-- signal: span_id, 45151.056-45731.521001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 45151.056-45731.521001 s.
```

<!-- signal: trace_id, 45151.056-45731.521001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 45151.056-45731.521001 s.
```

```text
        Source: part 00039
```

<!-- signal: cmdb_id, 45731.524-46367.418001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 45731.524-46367.418001 s.
```

<!-- signal: duration, 45731.524-46367.418001 s, 262144 values -->
![duration](signal-310-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 45731.524-46367.418001 s.
```

<!-- signal: parent_id, 45731.524-46367.418001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 45731.524-46367.418001 s.
```

<!-- signal: span_id, 45731.524-46367.418001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 45731.524-46367.418001 s.
```

<!-- signal: trace_id, 45731.524-46367.418001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 45731.524-46367.418001 s.
```

```text
        Source: part 00040
```

<!-- signal: cmdb_id, 46367.418-46903.862001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 46367.418-46903.862001 s.
```

<!-- signal: duration, 46367.418-46903.862001 s, 262144 values -->
![duration](signal-315-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 46367.418-46903.862001 s.
```

<!-- signal: parent_id, 46367.418-46903.862001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 46367.418-46903.862001 s.
```

<!-- signal: span_id, 46367.418-46903.862001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 46367.418-46903.862001 s.
```

<!-- signal: trace_id, 46367.418-46903.862001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 46367.418-46903.862001 s.
```

```text
        Source: part 00041
```

<!-- signal: cmdb_id, 46903.862-47515.732001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 46903.862-47515.732001 s.
```

<!-- signal: duration, 46903.862-47515.732001 s, 262144 values -->
![duration](signal-320-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 46903.862-47515.732001 s.
```

<!-- signal: parent_id, 46903.862-47515.732001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 46903.862-47515.732001 s.
```

<!-- signal: span_id, 46903.862-47515.732001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 46903.862-47515.732001 s.
```

<!-- signal: trace_id, 46903.862-47515.732001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 46903.862-47515.732001 s.
```

```text
        Source: part 00042
```

<!-- signal: cmdb_id, 47515.733-48073.984001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 47515.733-48073.984001 s.
```

<!-- signal: duration, 47515.733-48073.984001 s, 262144 values -->
![duration](signal-325-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 47515.733-48073.984001 s.
```

<!-- signal: parent_id, 47515.733-48073.984001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 47515.733-48073.984001 s.
```

<!-- signal: span_id, 47515.733-48073.984001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 47515.733-48073.984001 s.
```

<!-- signal: trace_id, 47515.733-48073.984001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 47515.733-48073.984001 s.
```

```text
        Source: part 00043
```

<!-- signal: cmdb_id, 48073.984-48682.327001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 48073.984-48682.327001 s.
```

<!-- signal: duration, 48073.984-48682.327001 s, 262144 values -->
![duration](signal-330-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 48073.984-48682.327001 s.
```

<!-- signal: parent_id, 48073.984-48682.327001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 48073.984-48682.327001 s.
```

<!-- signal: span_id, 48073.984-48682.327001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 48073.984-48682.327001 s.
```

<!-- signal: trace_id, 48073.984-48682.327001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 48073.984-48682.327001 s.
```

```text
        Source: part 00044
```

<!-- signal: cmdb_id, 48682.327-49258.118001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 48682.327-49258.118001 s.
```

<!-- signal: duration, 48682.327-49258.118001 s, 262144 values -->
![duration](signal-335-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 48682.327-49258.118001 s.
```

<!-- signal: parent_id, 48682.327-49258.118001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 48682.327-49258.118001 s.
```

<!-- signal: span_id, 48682.327-49258.118001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 48682.327-49258.118001 s.
```

<!-- signal: trace_id, 48682.327-49258.118001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 48682.327-49258.118001 s.
```

```text
        Source: part 00045
```

<!-- signal: cmdb_id, 49258.119-49813.403001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 49258.119-49813.403001 s.
```

<!-- signal: duration, 49258.119-49813.403001 s, 262144 values -->
![duration](signal-340-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 49258.119-49813.403001 s.
```

<!-- signal: parent_id, 49258.119-49813.403001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 49258.119-49813.403001 s.
```

<!-- signal: span_id, 49258.119-49813.403001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 49258.119-49813.403001 s.
```

<!-- signal: trace_id, 49258.119-49813.403001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 49258.119-49813.403001 s.
```

```text
        Source: part 00046
```

<!-- signal: cmdb_id, 49813.41-50311.219001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 49813.41-50311.219001 s.
```

<!-- signal: duration, 49813.41-50311.219001 s, 262144 values -->
![duration](signal-345-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 49813.41-50311.219001 s.
```

<!-- signal: parent_id, 49813.41-50311.219001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 49813.41-50311.219001 s.
```

<!-- signal: span_id, 49813.41-50311.219001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 49813.41-50311.219001 s.
```

<!-- signal: trace_id, 49813.41-50311.219001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 49813.41-50311.219001 s.
```

```text
        Source: part 00047
```

<!-- signal: cmdb_id, 50311.219-50788.886001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 50311.219-50788.886001 s.
```

<!-- signal: duration, 50311.219-50788.886001 s, 262144 values -->
![duration](signal-350-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 50311.219-50788.886001 s.
```

<!-- signal: parent_id, 50311.219-50788.886001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 50311.219-50788.886001 s.
```

<!-- signal: span_id, 50311.219-50788.886001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 50311.219-50788.886001 s.
```

<!-- signal: trace_id, 50311.219-50788.886001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 50311.219-50788.886001 s.
```

```text
        Source: part 00048
```

<!-- signal: cmdb_id, 50788.886-51258.266001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 50788.886-51258.266001 s.
```

<!-- signal: duration, 50788.886-51258.266001 s, 262144 values -->
![duration](signal-355-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 50788.886-51258.266001 s.
```

<!-- signal: parent_id, 50788.886-51258.266001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 50788.886-51258.266001 s.
```

<!-- signal: span_id, 50788.886-51258.266001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 50788.886-51258.266001 s.
```

<!-- signal: trace_id, 50788.886-51258.266001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 50788.886-51258.266001 s.
```

```text
        Source: part 00049
```

<!-- signal: cmdb_id, 51258.268-51695.519001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 51258.268-51695.519001 s.
```

<!-- signal: duration, 51258.268-51695.519001 s, 262144 values -->
![duration](signal-360-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 51258.268-51695.519001 s.
```

<!-- signal: parent_id, 51258.268-51695.519001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 51258.268-51695.519001 s.
```

<!-- signal: span_id, 51258.268-51695.519001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 51258.268-51695.519001 s.
```

<!-- signal: trace_id, 51258.268-51695.519001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 51258.268-51695.519001 s.
```

```text
        Source: part 00050
```

<!-- signal: cmdb_id, 51695.52-52110.762001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 51695.52-52110.762001 s.
```

<!-- signal: duration, 51695.52-52110.762001 s, 262144 values -->
![duration](signal-365-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 51695.52-52110.762001 s.
```

<!-- signal: parent_id, 51695.52-52110.762001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 51695.52-52110.762001 s.
```

<!-- signal: span_id, 51695.52-52110.762001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 51695.52-52110.762001 s.
```

<!-- signal: trace_id, 51695.52-52110.762001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 51695.52-52110.762001 s.
```

```text
        Source: part 00051
```

<!-- signal: cmdb_id, 52110.762-52526.621001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 52110.762-52526.621001 s.
```

<!-- signal: duration, 52110.762-52526.621001 s, 262144 values -->
![duration](signal-370-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 52110.762-52526.621001 s.
```

<!-- signal: parent_id, 52110.762-52526.621001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 52110.762-52526.621001 s.
```

<!-- signal: span_id, 52110.762-52526.621001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 52110.762-52526.621001 s.
```

<!-- signal: trace_id, 52110.762-52526.621001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 52110.762-52526.621001 s.
```

```text
        Source: part 00052
```

<!-- signal: cmdb_id, 52526.621-52947.528001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 52526.621-52947.528001 s.
```

<!-- signal: duration, 52526.621-52947.528001 s, 262144 values -->
![duration](signal-375-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 52526.621-52947.528001 s.
```

<!-- signal: parent_id, 52526.621-52947.528001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 52526.621-52947.528001 s.
```

<!-- signal: span_id, 52526.621-52947.528001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 52526.621-52947.528001 s.
```

<!-- signal: trace_id, 52526.621-52947.528001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 52526.621-52947.528001 s.
```

```text
        Source: part 00053
```

<!-- signal: cmdb_id, 52947.531-53443.636001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 52947.531-53443.636001 s.
```

<!-- signal: duration, 52947.531-53443.636001 s, 262144 values -->
![duration](signal-380-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 52947.531-53443.636001 s.
```

<!-- signal: parent_id, 52947.531-53443.636001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 52947.531-53443.636001 s.
```

<!-- signal: span_id, 52947.531-53443.636001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 52947.531-53443.636001 s.
```

<!-- signal: trace_id, 52947.531-53443.636001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 52947.531-53443.636001 s.
```

```text
        Source: part 00054
```

<!-- signal: cmdb_id, 53443.637-53903.491001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 53443.637-53903.491001 s.
```

<!-- signal: duration, 53443.637-53903.491001 s, 262144 values -->
![duration](signal-385-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 53443.637-53903.491001 s.
```

<!-- signal: parent_id, 53443.637-53903.491001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 53443.637-53903.491001 s.
```

<!-- signal: span_id, 53443.637-53903.491001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 53443.637-53903.491001 s.
```

<!-- signal: trace_id, 53443.637-53903.491001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 53443.637-53903.491001 s.
```

```text
        Source: part 00055
```

<!-- signal: cmdb_id, 53903.491-54294.623001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 53903.491-54294.623001 s.
```

<!-- signal: duration, 53903.491-54294.623001 s, 262144 values -->
![duration](signal-390-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 53903.491-54294.623001 s.
```

<!-- signal: parent_id, 53903.491-54294.623001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 53903.491-54294.623001 s.
```

<!-- signal: span_id, 53903.491-54294.623001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 53903.491-54294.623001 s.
```

<!-- signal: trace_id, 53903.491-54294.623001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 53903.491-54294.623001 s.
```

```text
        Source: part 00056
```

<!-- signal: cmdb_id, 54294.624-54689.532001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 54294.624-54689.532001 s.
```

<!-- signal: duration, 54294.624-54689.532001 s, 262144 values -->
![duration](signal-395-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 54294.624-54689.532001 s.
```

<!-- signal: parent_id, 54294.624-54689.532001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 54294.624-54689.532001 s.
```

<!-- signal: span_id, 54294.624-54689.532001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 54294.624-54689.532001 s.
```

<!-- signal: trace_id, 54294.624-54689.532001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 54294.624-54689.532001 s.
```

```text
        Source: part 00057
```

<!-- signal: cmdb_id, 54689.533-55129.273001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 54689.533-55129.273001 s.
```

<!-- signal: duration, 54689.533-55129.273001 s, 262144 values -->
![duration](signal-400-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 54689.533-55129.273001 s.
```

<!-- signal: parent_id, 54689.533-55129.273001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 54689.533-55129.273001 s.
```

<!-- signal: span_id, 54689.533-55129.273001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 54689.533-55129.273001 s.
```

<!-- signal: trace_id, 54689.533-55129.273001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 54689.533-55129.273001 s.
```

```text
        Source: part 00058
```

<!-- signal: cmdb_id, 55129.274-55510.921001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 55129.274-55510.921001 s.
```

<!-- signal: duration, 55129.274-55510.921001 s, 262144 values -->
![duration](signal-405-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 55129.274-55510.921001 s.
```

<!-- signal: parent_id, 55129.274-55510.921001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 55129.274-55510.921001 s.
```

<!-- signal: span_id, 55129.274-55510.921001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 55129.274-55510.921001 s.
```

<!-- signal: trace_id, 55129.274-55510.921001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 55129.274-55510.921001 s.
```

```text
        Source: part 00059
```

<!-- signal: cmdb_id, 55510.923-55898.280001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 55510.923-55898.280001 s.
```

<!-- signal: duration, 55510.923-55898.280001 s, 262144 values -->
![duration](signal-410-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 55510.923-55898.280001 s.
```

<!-- signal: parent_id, 55510.923-55898.280001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 55510.923-55898.280001 s.
```

<!-- signal: span_id, 55510.923-55898.280001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 55510.923-55898.280001 s.
```

<!-- signal: trace_id, 55510.923-55898.280001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 55510.923-55898.280001 s.
```

```text
        Source: part 00060
```

<!-- signal: cmdb_id, 55898.28-56262.891001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 55898.28-56262.891001 s.
```

<!-- signal: duration, 55898.28-56262.891001 s, 262144 values -->
![duration](signal-415-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 55898.28-56262.891001 s.
```

<!-- signal: parent_id, 55898.28-56262.891001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 55898.28-56262.891001 s.
```

<!-- signal: span_id, 55898.28-56262.891001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 55898.28-56262.891001 s.
```

<!-- signal: trace_id, 55898.28-56262.891001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 55898.28-56262.891001 s.
```

```text
        Source: part 00061
```

<!-- signal: cmdb_id, 56262.894-56664.464001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 56262.894-56664.464001 s.
```

<!-- signal: duration, 56262.894-56664.464001 s, 262144 values -->
![duration](signal-420-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 56262.894-56664.464001 s.
```

<!-- signal: parent_id, 56262.894-56664.464001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 56262.894-56664.464001 s.
```

<!-- signal: span_id, 56262.894-56664.464001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 56262.894-56664.464001 s.
```

<!-- signal: trace_id, 56262.894-56664.464001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 56262.894-56664.464001 s.
```

```text
        Source: part 00062
```

<!-- signal: cmdb_id, 56664.464-57117.054001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 56664.464-57117.054001 s.
```

<!-- signal: duration, 56664.464-57117.054001 s, 262144 values -->
![duration](signal-425-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 56664.464-57117.054001 s.
```

<!-- signal: parent_id, 56664.464-57117.054001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 56664.464-57117.054001 s.
```

<!-- signal: span_id, 56664.464-57117.054001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 56664.464-57117.054001 s.
```

<!-- signal: trace_id, 56664.464-57117.054001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 56664.464-57117.054001 s.
```

```text
        Source: part 00063
```

<!-- signal: cmdb_id, 57117.055-57576.054001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 57117.055-57576.054001 s.
```

<!-- signal: duration, 57117.055-57576.054001 s, 262144 values -->
![duration](signal-430-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 57117.055-57576.054001 s.
```

<!-- signal: parent_id, 57117.055-57576.054001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 57117.055-57576.054001 s.
```

<!-- signal: span_id, 57117.055-57576.054001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 57117.055-57576.054001 s.
```

<!-- signal: trace_id, 57117.055-57576.054001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 57117.055-57576.054001 s.
```

```text
        Source: part 00064
```

<!-- signal: cmdb_id, 57576.056-58026.963001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 57576.056-58026.963001 s.
```

<!-- signal: duration, 57576.056-58026.963001 s, 262144 values -->
![duration](signal-435-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 57576.056-58026.963001 s.
```

<!-- signal: parent_id, 57576.056-58026.963001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 57576.056-58026.963001 s.
```

<!-- signal: span_id, 57576.056-58026.963001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 57576.056-58026.963001 s.
```

<!-- signal: trace_id, 57576.056-58026.963001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 57576.056-58026.963001 s.
```

```text
        Source: part 00065
```

<!-- signal: cmdb_id, 58026.964-58500.751001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 58026.964-58500.751001 s.
```

<!-- signal: duration, 58026.964-58500.751001 s, 262144 values -->
![duration](signal-440-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 58026.964-58500.751001 s.
```

<!-- signal: parent_id, 58026.964-58500.751001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 58026.964-58500.751001 s.
```

<!-- signal: span_id, 58026.964-58500.751001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 58026.964-58500.751001 s.
```

<!-- signal: trace_id, 58026.964-58500.751001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 58026.964-58500.751001 s.
```

```text
        Source: part 00066
```

<!-- signal: cmdb_id, 58500.752-58976.418001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 58500.752-58976.418001 s.
```

<!-- signal: duration, 58500.752-58976.418001 s, 262144 values -->
![duration](signal-445-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 58500.752-58976.418001 s.
```

<!-- signal: parent_id, 58500.752-58976.418001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 58500.752-58976.418001 s.
```

<!-- signal: span_id, 58500.752-58976.418001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 58500.752-58976.418001 s.
```

<!-- signal: trace_id, 58500.752-58976.418001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 58500.752-58976.418001 s.
```

```text
        Source: part 00067
```

<!-- signal: cmdb_id, 58976.418-59428.088001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 58976.418-59428.088001 s.
```

<!-- signal: duration, 58976.418-59428.088001 s, 262144 values -->
![duration](signal-450-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 58976.418-59428.088001 s.
```

<!-- signal: parent_id, 58976.418-59428.088001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 58976.418-59428.088001 s.
```

<!-- signal: span_id, 58976.418-59428.088001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 58976.418-59428.088001 s.
```

<!-- signal: trace_id, 58976.418-59428.088001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 58976.418-59428.088001 s.
```

```text
        Source: part 00068
```

<!-- signal: cmdb_id, 59428.089-59904.871001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 59428.089-59904.871001 s.
```

<!-- signal: duration, 59428.089-59904.871001 s, 262144 values -->
![duration](signal-455-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 59428.089-59904.871001 s.
```

<!-- signal: parent_id, 59428.089-59904.871001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 59428.089-59904.871001 s.
```

<!-- signal: span_id, 59428.089-59904.871001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 59428.089-59904.871001 s.
```

<!-- signal: trace_id, 59428.089-59904.871001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 59428.089-59904.871001 s.
```

```text
        Source: part 00069
```

<!-- signal: cmdb_id, 59904.874-60392.291001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 59904.874-60392.291001 s.
```

<!-- signal: duration, 59904.874-60392.291001 s, 262144 values -->
![duration](signal-460-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 59904.874-60392.291001 s.
```

<!-- signal: parent_id, 59904.874-60392.291001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 59904.874-60392.291001 s.
```

<!-- signal: span_id, 59904.874-60392.291001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 59904.874-60392.291001 s.
```

<!-- signal: trace_id, 59904.874-60392.291001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 59904.874-60392.291001 s.
```

```text
        Source: part 00070
```

<!-- signal: cmdb_id, 60392.292-60848.923001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 60392.292-60848.923001 s.
```

<!-- signal: duration, 60392.292-60848.923001 s, 262144 values -->
![duration](signal-465-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 60392.292-60848.923001 s.
```

<!-- signal: parent_id, 60392.292-60848.923001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 60392.292-60848.923001 s.
```

<!-- signal: span_id, 60392.292-60848.923001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 60392.292-60848.923001 s.
```

<!-- signal: trace_id, 60392.292-60848.923001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 60392.292-60848.923001 s.
```

```text
        Source: part 00071
```

<!-- signal: cmdb_id, 60848.923-61311.882001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 60848.923-61311.882001 s.
```

<!-- signal: duration, 60848.923-61311.882001 s, 262144 values -->
![duration](signal-470-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 60848.923-61311.882001 s.
```

<!-- signal: parent_id, 60848.923-61311.882001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 60848.923-61311.882001 s.
```

<!-- signal: span_id, 60848.923-61311.882001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 60848.923-61311.882001 s.
```

<!-- signal: trace_id, 60848.923-61311.882001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 60848.923-61311.882001 s.
```

```text
        Source: part 00072
```

<!-- signal: cmdb_id, 61311.883-61737.485001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 61311.883-61737.485001 s.
```

<!-- signal: duration, 61311.883-61737.485001 s, 262144 values -->
![duration](signal-475-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 61311.883-61737.485001 s.
```

<!-- signal: parent_id, 61311.883-61737.485001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 61311.883-61737.485001 s.
```

<!-- signal: span_id, 61311.883-61737.485001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 61311.883-61737.485001 s.
```

<!-- signal: trace_id, 61311.883-61737.485001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 61311.883-61737.485001 s.
```

```text
        Source: part 00073
```

<!-- signal: cmdb_id, 61737.485-62266.861001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 61737.485-62266.861001 s.
```

<!-- signal: duration, 61737.485-62266.861001 s, 262144 values -->
![duration](signal-480-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 61737.485-62266.861001 s.
```

<!-- signal: parent_id, 61737.485-62266.861001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 61737.485-62266.861001 s.
```

<!-- signal: span_id, 61737.485-62266.861001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 61737.485-62266.861001 s.
```

<!-- signal: trace_id, 61737.485-62266.861001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 61737.485-62266.861001 s.
```

```text
        Source: part 00074
```

<!-- signal: cmdb_id, 62266.862-62794.717001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 62266.862-62794.717001 s.
```

<!-- signal: duration, 62266.862-62794.717001 s, 262144 values -->
![duration](signal-485-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 62266.862-62794.717001 s.
```

<!-- signal: parent_id, 62266.862-62794.717001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 62266.862-62794.717001 s.
```

<!-- signal: span_id, 62266.862-62794.717001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 62266.862-62794.717001 s.
```

<!-- signal: trace_id, 62266.862-62794.717001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 62266.862-62794.717001 s.
```

```text
        Source: part 00075
```

<!-- signal: cmdb_id, 62794.717-63296.597001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 62794.717-63296.597001 s.
```

<!-- signal: duration, 62794.717-63296.597001 s, 262144 values -->
![duration](signal-490-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 62794.717-63296.597001 s.
```

<!-- signal: parent_id, 62794.717-63296.597001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 62794.717-63296.597001 s.
```

<!-- signal: span_id, 62794.717-63296.597001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 62794.717-63296.597001 s.
```

<!-- signal: trace_id, 62794.717-63296.597001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 62794.717-63296.597001 s.
```

```text
        Source: part 00076
```

<!-- signal: cmdb_id, 63296.598-64001.607001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 63296.598-64001.607001 s.
```

<!-- signal: duration, 63296.598-64001.607001 s, 262144 values -->
![duration](signal-495-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 63296.598-64001.607001 s.
```

<!-- signal: parent_id, 63296.598-64001.607001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 63296.598-64001.607001 s.
```

<!-- signal: span_id, 63296.598-64001.607001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 63296.598-64001.607001 s.
```

<!-- signal: trace_id, 63296.598-64001.607001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 63296.598-64001.607001 s.
```

```text
        Source: part 00077
```

<!-- signal: cmdb_id, 64001.607-64685.308001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 64001.607-64685.308001 s.
```

<!-- signal: duration, 64001.607-64685.308001 s, 262144 values -->
![duration](signal-500-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 64001.607-64685.308001 s.
```

<!-- signal: parent_id, 64001.607-64685.308001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 64001.607-64685.308001 s.
```

<!-- signal: span_id, 64001.607-64685.308001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 64001.607-64685.308001 s.
```

<!-- signal: trace_id, 64001.607-64685.308001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 64001.607-64685.308001 s.
```

```text
        Source: part 00078
```

<!-- signal: cmdb_id, 64685.309-65376.964001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 64685.309-65376.964001 s.
```

<!-- signal: duration, 64685.309-65376.964001 s, 262144 values -->
![duration](signal-505-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 64685.309-65376.964001 s.
```

<!-- signal: parent_id, 64685.309-65376.964001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 64685.309-65376.964001 s.
```

<!-- signal: span_id, 64685.309-65376.964001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 64685.309-65376.964001 s.
```

<!-- signal: trace_id, 64685.309-65376.964001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 64685.309-65376.964001 s.
```

```text
        Source: part 00079
```

<!-- signal: cmdb_id, 65376.964-66092.988001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 65376.964-66092.988001 s.
```

<!-- signal: duration, 65376.964-66092.988001 s, 262144 values -->
![duration](signal-510-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 65376.964-66092.988001 s.
```

<!-- signal: parent_id, 65376.964-66092.988001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 65376.964-66092.988001 s.
```

<!-- signal: span_id, 65376.964-66092.988001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 65376.964-66092.988001 s.
```

<!-- signal: trace_id, 65376.964-66092.988001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 65376.964-66092.988001 s.
```

```text
        Source: part 00080
```

<!-- signal: cmdb_id, 66092.995-67147.354001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 66092.995-67147.354001 s.
```

<!-- signal: duration, 66092.995-67147.354001 s, 262144 values -->
![duration](signal-515-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 66092.995-67147.354001 s.
```

<!-- signal: parent_id, 66092.995-67147.354001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 66092.995-67147.354001 s.
```

<!-- signal: span_id, 66092.995-67147.354001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 66092.995-67147.354001 s.
```

<!-- signal: trace_id, 66092.995-67147.354001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 66092.995-67147.354001 s.
```

```text
        Source: part 00081
```

<!-- signal: cmdb_id, 67147.36-68000.445001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 67147.36-68000.445001 s.
```

<!-- signal: duration, 67147.36-68000.445001 s, 262144 values -->
![duration](signal-520-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 67147.36-68000.445001 s.
```

<!-- signal: parent_id, 67147.36-68000.445001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 67147.36-68000.445001 s.
```

<!-- signal: span_id, 67147.36-68000.445001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 67147.36-68000.445001 s.
```

<!-- signal: trace_id, 67147.36-68000.445001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 67147.36-68000.445001 s.
```

```text
        Source: part 00082
```

<!-- signal: cmdb_id, 68000.454-68889.829001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 68000.454-68889.829001 s.
```

<!-- signal: duration, 68000.454-68889.829001 s, 262144 values -->
![duration](signal-525-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 68000.454-68889.829001 s.
```

<!-- signal: parent_id, 68000.454-68889.829001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 68000.454-68889.829001 s.
```

<!-- signal: span_id, 68000.454-68889.829001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 68000.454-68889.829001 s.
```

<!-- signal: trace_id, 68000.454-68889.829001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 68000.454-68889.829001 s.
```

```text
        Source: part 00083
```

<!-- signal: cmdb_id, 68889.855-69805.271001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 68889.855-69805.271001 s.
```

<!-- signal: duration, 68889.855-69805.271001 s, 262144 values -->
![duration](signal-530-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 68889.855-69805.271001 s.
```

<!-- signal: parent_id, 68889.855-69805.271001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 68889.855-69805.271001 s.
```

<!-- signal: span_id, 68889.855-69805.271001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 68889.855-69805.271001 s.
```

<!-- signal: trace_id, 68889.855-69805.271001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 68889.855-69805.271001 s.
```

```text
        Source: part 00084
```

<!-- signal: cmdb_id, 69805.271-70686.554001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 69805.271-70686.554001 s.
```

<!-- signal: duration, 69805.271-70686.554001 s, 262144 values -->
![duration](signal-535-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 69805.271-70686.554001 s.
```

<!-- signal: parent_id, 69805.271-70686.554001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 69805.271-70686.554001 s.
```

<!-- signal: span_id, 69805.271-70686.554001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 69805.271-70686.554001 s.
```

<!-- signal: trace_id, 69805.271-70686.554001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 69805.271-70686.554001 s.
```

```text
        Source: part 00085
```

<!-- signal: cmdb_id, 70686.555-71686.599001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 70686.555-71686.599001 s.
```

<!-- signal: duration, 70686.555-71686.599001 s, 262144 values -->
![duration](signal-540-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 70686.555-71686.599001 s.
```

<!-- signal: parent_id, 70686.555-71686.599001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 70686.555-71686.599001 s.
```

<!-- signal: span_id, 70686.555-71686.599001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 70686.555-71686.599001 s.
```

<!-- signal: trace_id, 70686.555-71686.599001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 70686.555-71686.599001 s.
```

```text
        Source: part 00086
```

<!-- signal: cmdb_id, 71686.601-72640.560001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 71686.601-72640.560001 s.
```

<!-- signal: duration, 71686.601-72640.560001 s, 262144 values -->
![duration](signal-545-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 71686.601-72640.560001 s.
```

<!-- signal: parent_id, 71686.601-72640.560001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 71686.601-72640.560001 s.
```

<!-- signal: span_id, 71686.601-72640.560001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 71686.601-72640.560001 s.
```

<!-- signal: trace_id, 71686.601-72640.560001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 71686.601-72640.560001 s.
```

```text
        Source: part 00087
```

<!-- signal: cmdb_id, 72640.563-73529.729001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 72640.563-73529.729001 s.
```

<!-- signal: duration, 72640.563-73529.729001 s, 262144 values -->
![duration](signal-550-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 72640.563-73529.729001 s.
```

<!-- signal: parent_id, 72640.563-73529.729001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 72640.563-73529.729001 s.
```

<!-- signal: span_id, 72640.563-73529.729001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 72640.563-73529.729001 s.
```

<!-- signal: trace_id, 72640.563-73529.729001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 72640.563-73529.729001 s.
```

```text
        Source: part 00088
```

<!-- signal: cmdb_id, 73529.732-74417.576001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 73529.732-74417.576001 s.
```

<!-- signal: duration, 73529.732-74417.576001 s, 262144 values -->
![duration](signal-555-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 73529.732-74417.576001 s.
```

<!-- signal: parent_id, 73529.732-74417.576001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 73529.732-74417.576001 s.
```

<!-- signal: span_id, 73529.732-74417.576001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 73529.732-74417.576001 s.
```

<!-- signal: trace_id, 73529.732-74417.576001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 73529.732-74417.576001 s.
```

```text
        Source: part 00089
```

<!-- signal: cmdb_id, 74417.577-75436.166001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 74417.577-75436.166001 s.
```

<!-- signal: duration, 74417.577-75436.166001 s, 262144 values -->
![duration](signal-560-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 74417.577-75436.166001 s.
```

<!-- signal: parent_id, 74417.577-75436.166001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 74417.577-75436.166001 s.
```

<!-- signal: span_id, 74417.577-75436.166001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 74417.577-75436.166001 s.
```

<!-- signal: trace_id, 74417.577-75436.166001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 74417.577-75436.166001 s.
```

```text
        Source: part 00090
```

<!-- signal: cmdb_id, 75436.166-76423.426001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 75436.166-76423.426001 s.
```

<!-- signal: duration, 75436.166-76423.426001 s, 262144 values -->
![duration](signal-565-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 75436.166-76423.426001 s.
```

<!-- signal: parent_id, 75436.166-76423.426001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 75436.166-76423.426001 s.
```

<!-- signal: span_id, 75436.166-76423.426001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 75436.166-76423.426001 s.
```

<!-- signal: trace_id, 75436.166-76423.426001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 75436.166-76423.426001 s.
```

```text
        Source: part 00091
```

<!-- signal: cmdb_id, 76423.426-77470.113001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 76423.426-77470.113001 s.
```

<!-- signal: duration, 76423.426-77470.113001 s, 262144 values -->
![duration](signal-570-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 76423.426-77470.113001 s.
```

<!-- signal: parent_id, 76423.426-77470.113001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 76423.426-77470.113001 s.
```

<!-- signal: span_id, 76423.426-77470.113001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 76423.426-77470.113001 s.
```

<!-- signal: trace_id, 76423.426-77470.113001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 76423.426-77470.113001 s.
```

```text
        Source: part 00092
```

<!-- signal: cmdb_id, 77470.126-78511.748001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 77470.126-78511.748001 s.
```

<!-- signal: duration, 77470.126-78511.748001 s, 262144 values -->
![duration](signal-575-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 77470.126-78511.748001 s.
```

<!-- signal: parent_id, 77470.126-78511.748001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 77470.126-78511.748001 s.
```

<!-- signal: span_id, 77470.126-78511.748001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 77470.126-78511.748001 s.
```

<!-- signal: trace_id, 77470.126-78511.748001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 77470.126-78511.748001 s.
```

```text
        Source: part 00093
```

<!-- signal: cmdb_id, 78511.748-79896.920001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 78511.748-79896.920001 s.
```

<!-- signal: duration, 78511.748-79896.920001 s, 262144 values -->
![duration](signal-580-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 78511.748-79896.920001 s.
```

<!-- signal: parent_id, 78511.748-79896.920001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 78511.748-79896.920001 s.
```

<!-- signal: span_id, 78511.748-79896.920001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 78511.748-79896.920001 s.
```

<!-- signal: trace_id, 78511.748-79896.920001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 78511.748-79896.920001 s.
```

```text
        Source: part 00094
```

<!-- signal: cmdb_id, 79896.92-81585.308001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 79896.92-81585.308001 s.
```

<!-- signal: duration, 79896.92-81585.308001 s, 262144 values -->
![duration](signal-585-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 79896.92-81585.308001 s.
```

<!-- signal: parent_id, 79896.92-81585.308001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 79896.92-81585.308001 s.
```

<!-- signal: span_id, 79896.92-81585.308001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 79896.92-81585.308001 s.
```

<!-- signal: trace_id, 79896.92-81585.308001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 79896.92-81585.308001 s.
```

```text
        Source: part 00095
```

<!-- signal: cmdb_id, 81585.311-83706.368001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 81585.311-83706.368001 s.
```

<!-- signal: duration, 81585.311-83706.368001 s, 262144 values -->
![duration](signal-590-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 81585.311-83706.368001 s.
```

<!-- signal: parent_id, 81585.311-83706.368001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 81585.311-83706.368001 s.
```

<!-- signal: span_id, 81585.311-83706.368001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 81585.311-83706.368001 s.
```

<!-- signal: trace_id, 81585.311-83706.368001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 81585.311-83706.368001 s.
```

```text
        Source: part 00096
```

<!-- signal: cmdb_id, 83706.368-86371.625001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 83706.368-86371.625001 s.
```

<!-- signal: duration, 83706.368-86371.625001 s, 262144 values -->
![duration](signal-595-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 83706.368-86371.625001 s.
```

<!-- signal: parent_id, 83706.368-86371.625001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 83706.368-86371.625001 s.
```

<!-- signal: span_id, 83706.368-86371.625001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 83706.368-86371.625001 s.
```

<!-- signal: trace_id, 83706.368-86371.625001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 83706.368-86371.625001 s.
```

```text
        Source: part 00097
```

<!-- signal: cmdb_id, 86371.625-86459.917001 s, 13823 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 86371.625-86459.917001 s.
```

<!-- signal: duration, 86371.625-86459.917001 s, 13823 values -->
![duration](signal-600-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 86371.625-86459.917001 s.
```

<!-- signal: parent_id, 86371.625-86459.917001 s, 13823 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 86371.625-86459.917001 s.
```

<!-- signal: span_id, 86371.625-86459.917001 s, 13823 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 86371.625-86459.917001 s.
```

<!-- signal: trace_id, 86371.625-86459.917001 s, 13823 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 86371.625-86459.917001 s.
```

```text
A single failure occurred within the time range of March 6, 2021, from 00:30 to 01:00. The specific component affected by this failure and the reason behind it are currently unknown. You are tasked with identifying the root cause component and the root cause reason for this failure.
```

## Target

```text
{"1":{"root cause component":"Tomcat04","root cause reason":"network latency"}}
```
