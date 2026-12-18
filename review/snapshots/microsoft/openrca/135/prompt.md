# microsoft/openrca@1.0.0 · Task 135 · AnswerTask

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
    [{"file":"metric/metric_app.csv","source_timestamp_unit":"seconds","timestamp_factor_to_us":1000000,"group_columns":["tc"],"signal_columns":["rr","sr","cnt","mrt"]},{"file":"metric/metric_container.csv","source_timestamp_unit":"seconds","timestamp_factor_to_us":1000000,"group_columns":[],"signal_columns":["cmdb_id","kpi_name","value"]},{"file":"trace/trace_span.csv","source_timestamp_unit":"seconds_or_milliseconds","timestamp_factor_to_us":1000000,"group_columns":[],"signal_columns":["cmdb_id","parent_id","span_id","trace_id","duration"]},{"file":"log/log_service.csv","source_timestamp_unit":"seconds","timestamp_factor_to_us":1000000,"group_columns":["cmdb_id","log_name"],"signal_columns":["log_id","value"]}]
  timezone (Timezone required by the benchmark for incident timestamps.):
    Asia/Shanghai
  incident_window (Thirty-minute incident interval stated in the source question.) (70260-72060 s)
  Source: logs
    Source: log_service.csv
      Source: cmdb_id=Mysql01, log_name=error
        Source: part 00000
```

<!-- signal: log_id, 71-64573.000001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 71-64573.000001 s.
```

<!-- signal: value, 71-64573.000001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 71-64573.000001 s.
```

```text
      Source: cmdb_id=Mysql01, log_name=slow
        Source: part 00000
```

<!-- signal: log_id, 39696-68461.000001 s, 2894 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 39696-68461.000001 s.
```

<!-- signal: value, 39696-68461.000001 s, 2894 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 39696-68461.000001 s.
```

```text
      Source: cmdb_id=Mysql02, log_name=error
        Source: part 00000
```

<!-- signal: log_id, 84-64579.000001 s, 16 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 84-64579.000001 s.
```

<!-- signal: value, 84-64579.000001 s, 16 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 84-64579.000001 s.
```

```text
      Source: cmdb_id=Mysql02, log_name=slow
        Source: part 00000
```

<!-- signal: log_id, 68164-68477.000001 s, 1384 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 68164-68477.000001 s.
```

<!-- signal: value, 68164-68477.000001 s, 1384 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 68164-68477.000001 s.
```

```text
      Source: cmdb_id=Tomcat01, log_name=gc
        Source: part 00000
```

<!-- signal: log_id, 264-85912.000001 s, 527 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 264-85912.000001 s.
```

<!-- signal: value, 264-85912.000001 s, 527 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 264-85912.000001 s.
```

```text
      Source: cmdb_id=Tomcat01, log_name=localhost_access_log
        Source: part 00000
```

<!-- signal: log_id, 60-61317.000001 s, 248517 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 60-61317.000001 s.
```

<!-- signal: value, 60-61317.000001 s, 248517 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 60-61317.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 61317-62595.000001 s, 8803 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 61317-62595.000001 s.
```

<!-- signal: value, 61317-62595.000001 s, 8803 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 61317-62595.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 62595-86175.000001 s, 74573 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 62595-86175.000001 s.
```

<!-- signal: value, 62595-86175.000001 s, 74573 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 62595-86175.000001 s.
```

```text
      Source: cmdb_id=Tomcat02, log_name=gc
        Source: part 00000
```

<!-- signal: log_id, 190-86086.000001 s, 530 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 190-86086.000001 s.
```

<!-- signal: value, 190-86086.000001 s, 530 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 190-86086.000001 s.
```

```text
      Source: cmdb_id=Tomcat02, log_name=localhost_access_log
        Source: part 00000
```

<!-- signal: log_id, 60-53662.000001 s, 187041 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 60-53662.000001 s.
```

<!-- signal: value, 60-53662.000001 s, 187041 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 60-53662.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 53662-86181.000001 s, 143310 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 53662-86181.000001 s.
```

<!-- signal: value, 53662-86181.000001 s, 143310 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 53662-86181.000001 s.
```

```text
      Source: cmdb_id=Tomcat03, log_name=gc
        Source: part 00000
```

<!-- signal: log_id, 115-85798.000001 s, 528 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 115-85798.000001 s.
```

<!-- signal: value, 115-85798.000001 s, 528 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 115-85798.000001 s.
```

```text
      Source: cmdb_id=Tomcat03, log_name=localhost_access_log
        Source: part 00000
```

<!-- signal: log_id, 60-43205.000001 s, 118306 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 60-43205.000001 s.
```

<!-- signal: value, 60-43205.000001 s, 118306 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 60-43205.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 43205-86177.000001 s, 213275 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 43205-86177.000001 s.
```

<!-- signal: value, 43205-86177.000001 s, 213275 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 43205-86177.000001 s.
```

```text
      Source: cmdb_id=Tomcat04, log_name=gc
        Source: part 00000
```

<!-- signal: log_id, 148-85966.000001 s, 606 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 148-85966.000001 s.
```

<!-- signal: value, 148-85966.000001 s, 606 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 148-85966.000001 s.
```

```text
      Source: cmdb_id=Tomcat04, log_name=localhost_access_log
        Source: part 00000
```

<!-- signal: log_id, 60-35348.000001 s, 48263 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 60-35348.000001 s.
```

<!-- signal: value, 60-35348.000001 s, 48263 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 60-35348.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 35348-72170.000001 s, 248501 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 35348-72170.000001 s.
```

<!-- signal: value, 35348-72170.000001 s, 248501 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 35348-72170.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 72170-72177.000001 s, 22 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 72170-72177.000001 s.
```

<!-- signal: value, 72170-72177.000001 s, 22 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 72170-72177.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 72177-76066.000001 s, 13621 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 72177-76066.000001 s.
```

<!-- signal: value, 72177-76066.000001 s, 13621 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 72177-76066.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: log_id, 76066-86184.000001 s, 20767 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 76066-86184.000001 s.
```

<!-- signal: value, 76066-86184.000001 s, 20767 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 76066-86184.000001 s.
```

```text
      Source: cmdb_id=apache01, log_name=apache_access_log
        Source: part 00000
```

<!-- signal: log_id, 60-42955.000001 s, 232997 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 60-42955.000001 s.
```

<!-- signal: value, 60-42955.000001 s, 232997 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 60-42955.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 42955-42955.000001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 42955-42955.000001 s.
```

<!-- signal: value, 42955-42955.000001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 42955-42955.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 42955-43582.000001 s, 8379 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 42955-43582.000001 s.
```

<!-- signal: value, 42955-43582.000001 s, 8379 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 42955-43582.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 43582-59879.000001 s, 232897 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 43582-59879.000001 s.
```

<!-- signal: value, 43582-59879.000001 s, 232897 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 43582-59879.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: log_id, 59879-59880.000001 s, 10 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 59879-59880.000001 s.
```

<!-- signal: value, 59879-59880.000001 s, 10 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 59879-59880.000001 s.
```

```text
        Source: part 00005
```

<!-- signal: log_id, 59880-61836.000001 s, 29237 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 59880-61836.000001 s.
```

<!-- signal: value, 59880-61836.000001 s, 29237 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 59880-61836.000001 s.
```

```text
        Source: part 00006
```

<!-- signal: log_id, 61836-86170.000001 s, 156389 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 61836-86170.000001 s.
```

<!-- signal: value, 61836-86170.000001 s, 156389 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 61836-86170.000001 s.
```

```text
      Source: cmdb_id=apache02, log_name=apache_access_log
        Source: part 00000
```

<!-- signal: log_id, 60-35783.000001 s, 105755 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 60-35783.000001 s.
```

<!-- signal: value, 60-35783.000001 s, 105755 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 60-35783.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 35783-51387.000001 s, 232955 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 35783-51387.000001 s.
```

<!-- signal: value, 35783-51387.000001 s, 232955 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 35783-51387.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 51387-53171.000001 s, 29189 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 51387-53171.000001 s.
```

<!-- signal: value, 51387-53171.000001 s, 29189 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 51387-53171.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 53171-73100.000001 s, 233003 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 53171-73100.000001 s.
```

<!-- signal: value, 53171-73100.000001 s, 233003 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 53171-73100.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: log_id, 73100-73106.000001 s, 39 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 73100-73106.000001 s.
```

<!-- signal: value, 73100-73106.000001 s, 39 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 73100-73106.000001 s.
```

```text
        Source: part 00005
```

<!-- signal: log_id, 73106-77074.000001 s, 29102 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 73106-77074.000001 s.
```

<!-- signal: value, 73106-77074.000001 s, 29102 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 73106-77074.000001 s.
```

```text
        Source: part 00006
```

<!-- signal: log_id, 77075-86163.000001 s, 36120 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 77075-86163.000001 s.
```

<!-- signal: value, 77075-86163.000001 s, 36120 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 77075-86163.000001 s.
```

```text
  Source: metrics
    Source: metric_app.csv
      Source: tc=ServiceTest1
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1298 values -->
![cnt](../131/signal-69-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1298 values -->
![mrt](../131/signal-70-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1298 values -->
![rr](../131/signal-71-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1298 values -->
![sr](../131/signal-72-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
      Source: tc=ServiceTest10
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1247 values -->
![cnt](../131/signal-73-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1247 values -->
![mrt](../131/signal-74-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1247 values -->
![rr](../131/signal-75-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1247 values -->
![sr](../131/signal-76-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
      Source: tc=ServiceTest11
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1241 values -->
![cnt](../131/signal-77-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1241 values -->
![mrt](../131/signal-78-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1241 values -->
![rr](../131/signal-79-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1241 values -->
![sr](../131/signal-80-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
      Source: tc=ServiceTest2
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1246 values -->
![cnt](../131/signal-81-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1246 values -->
![mrt](../131/signal-82-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1246 values -->
![rr](../131/signal-83-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1246 values -->
![sr](../131/signal-84-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
      Source: tc=ServiceTest3
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1254 values -->
![cnt](../131/signal-85-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1254 values -->
![mrt](../131/signal-86-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1254 values -->
![rr](../131/signal-87-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1254 values -->
![sr](../131/signal-88-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
      Source: tc=ServiceTest4
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1256 values -->
![cnt](../131/signal-89-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1256 values -->
![mrt](../131/signal-90-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1256 values -->
![rr](../131/signal-91-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1256 values -->
![sr](../131/signal-92-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
      Source: tc=ServiceTest5
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1272 values -->
![cnt](../131/signal-93-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1272 values -->
![mrt](../131/signal-94-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1272 values -->
![rr](../131/signal-95-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1272 values -->
![sr](../131/signal-96-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
      Source: tc=ServiceTest6
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1257 values -->
![cnt](../131/signal-97-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1257 values -->
![mrt](../131/signal-98-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1257 values -->
![rr](../131/signal-99-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1257 values -->
![sr](../131/signal-100-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
      Source: tc=ServiceTest7
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1246 values -->
![cnt](../131/signal-101-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1246 values -->
![mrt](../131/signal-102-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1246 values -->
![rr](../131/signal-103-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1246 values -->
![sr](../131/signal-104-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
      Source: tc=ServiceTest8
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1263 values -->
![cnt](../131/signal-105-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1263 values -->
![mrt](../131/signal-106-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1263 values -->
![rr](../131/signal-107-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1263 values -->
![sr](../131/signal-108-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
      Source: tc=ServiceTest9
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1235 values -->
![cnt](../131/signal-109-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1235 values -->
![mrt](../131/signal-110-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1235 values -->
![rr](../131/signal-111-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1235 values -->
![sr](../131/signal-112-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
    Source: metric_container.csv
      Source: all rows
        Source: part 00000
```

<!-- signal: cmdb_id, 60-17640.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 60-17640.000001 s.
```

<!-- signal: kpi_name, 60-17640.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 60-17640.000001 s.
```

<!-- signal: value, 60-17640.000001 s, 262144 values -->
![value](../131/signal-115-value.svg)

```text
          Channel value: OpenRCA metric_container value, 60-17640.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: cmdb_id, 17640-34980.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 17640-34980.000001 s.
```

<!-- signal: kpi_name, 17640-34980.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 17640-34980.000001 s.
```

<!-- signal: value, 17640-34980.000001 s, 262144 values -->
![value](../131/signal-118-value.svg)

```text
          Channel value: OpenRCA metric_container value, 17640-34980.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: cmdb_id, 34980-52200.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 34980-52200.000001 s.
```

<!-- signal: kpi_name, 34980-52200.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 34980-52200.000001 s.
```

<!-- signal: value, 34980-52200.000001 s, 262144 values -->
![value](../131/signal-121-value.svg)

```text
          Channel value: OpenRCA metric_container value, 34980-52200.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: cmdb_id, 52200-69420.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 52200-69420.000001 s.
```

<!-- signal: kpi_name, 52200-69420.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 52200-69420.000001 s.
```

<!-- signal: value, 52200-69420.000001 s, 262144 values -->
![value](../131/signal-124-value.svg)

```text
          Channel value: OpenRCA metric_container value, 52200-69420.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: cmdb_id, 69420-86400.000001 s, 259176 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 69420-86400.000001 s.
```

<!-- signal: kpi_name, 69420-86400.000001 s, 259176 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 69420-86400.000001 s.
```

<!-- signal: value, 69420-86400.000001 s, 259176 values -->
![value](../131/signal-127-value.svg)

```text
          Channel value: OpenRCA metric_container value, 69420-86400.000001 s.
```

```text
  Source: traces
    Source: trace_span.csv
      Source: all rows
        Source: part 00000
```

<!-- signal: cmdb_id, 59-1991.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 59-1991.000001 s.
```

<!-- signal: duration, 59-1991.000001 s, 262144 values -->
![duration](../131/signal-129-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 59-1991.000001 s.
```

<!-- signal: parent_id, 59-1991.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 59-1991.000001 s.
```

<!-- signal: span_id, 59-1991.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 59-1991.000001 s.
```

<!-- signal: trace_id, 59-1991.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 59-1991.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: cmdb_id, 1991-9761.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 1991-9761.000001 s.
```

<!-- signal: duration, 1991-9761.000001 s, 262144 values -->
![duration](../131/signal-134-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 1991-9761.000001 s.
```

<!-- signal: parent_id, 1991-9761.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 1991-9761.000001 s.
```

<!-- signal: span_id, 1991-9761.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 1991-9761.000001 s.
```

<!-- signal: trace_id, 1991-9761.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 1991-9761.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: cmdb_id, 9761-26250.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 9761-26250.000001 s.
```

<!-- signal: duration, 9761-26250.000001 s, 262144 values -->
![duration](../131/signal-139-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 9761-26250.000001 s.
```

<!-- signal: parent_id, 9761-26250.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 9761-26250.000001 s.
```

<!-- signal: span_id, 9761-26250.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 9761-26250.000001 s.
```

<!-- signal: trace_id, 9761-26250.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 9761-26250.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: cmdb_id, 26250-29173.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 26250-29173.000001 s.
```

<!-- signal: duration, 26250-29173.000001 s, 262144 values -->
![duration](../131/signal-144-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 26250-29173.000001 s.
```

<!-- signal: parent_id, 26250-29173.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 26250-29173.000001 s.
```

<!-- signal: span_id, 26250-29173.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 26250-29173.000001 s.
```

<!-- signal: trace_id, 26250-29173.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 26250-29173.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: cmdb_id, 29173-30537.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 29173-30537.000001 s.
```

<!-- signal: duration, 29173-30537.000001 s, 262144 values -->
![duration](../131/signal-149-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 29173-30537.000001 s.
```

<!-- signal: parent_id, 29173-30537.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 29173-30537.000001 s.
```

<!-- signal: span_id, 29173-30537.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 29173-30537.000001 s.
```

<!-- signal: trace_id, 29173-30537.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 29173-30537.000001 s.
```

```text
        Source: part 00005
```

<!-- signal: cmdb_id, 30537-31553.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 30537-31553.000001 s.
```

<!-- signal: duration, 30537-31553.000001 s, 262144 values -->
![duration](../131/signal-154-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 30537-31553.000001 s.
```

<!-- signal: parent_id, 30537-31553.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 30537-31553.000001 s.
```

<!-- signal: span_id, 30537-31553.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 30537-31553.000001 s.
```

<!-- signal: trace_id, 30537-31553.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 30537-31553.000001 s.
```

```text
        Source: part 00006
```

<!-- signal: cmdb_id, 31553-32360.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 31553-32360.000001 s.
```

<!-- signal: duration, 31553-32360.000001 s, 262144 values -->
![duration](../131/signal-159-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 31553-32360.000001 s.
```

<!-- signal: parent_id, 31553-32360.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 31553-32360.000001 s.
```

<!-- signal: span_id, 31553-32360.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 31553-32360.000001 s.
```

<!-- signal: trace_id, 31553-32360.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 31553-32360.000001 s.
```

```text
        Source: part 00007
```

<!-- signal: cmdb_id, 32360-32870.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 32360-32870.000001 s.
```

<!-- signal: duration, 32360-32870.000001 s, 262144 values -->
![duration](../131/signal-164-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 32360-32870.000001 s.
```

<!-- signal: parent_id, 32360-32870.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 32360-32870.000001 s.
```

<!-- signal: span_id, 32360-32870.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 32360-32870.000001 s.
```

<!-- signal: trace_id, 32360-32870.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 32360-32870.000001 s.
```

```text
        Source: part 00008
```

<!-- signal: cmdb_id, 32870-33320.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 32870-33320.000001 s.
```

<!-- signal: duration, 32870-33320.000001 s, 262144 values -->
![duration](../131/signal-169-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 32870-33320.000001 s.
```

<!-- signal: parent_id, 32870-33320.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 32870-33320.000001 s.
```

<!-- signal: span_id, 32870-33320.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 32870-33320.000001 s.
```

<!-- signal: trace_id, 32870-33320.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 32870-33320.000001 s.
```

```text
        Source: part 00009
```

<!-- signal: cmdb_id, 33320-33780.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 33320-33780.000001 s.
```

<!-- signal: duration, 33320-33780.000001 s, 262144 values -->
![duration](../131/signal-174-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 33320-33780.000001 s.
```

<!-- signal: parent_id, 33320-33780.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 33320-33780.000001 s.
```

<!-- signal: span_id, 33320-33780.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 33320-33780.000001 s.
```

<!-- signal: trace_id, 33320-33780.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 33320-33780.000001 s.
```

```text
        Source: part 00010
```

<!-- signal: cmdb_id, 33780-34168.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 33780-34168.000001 s.
```

<!-- signal: duration, 33780-34168.000001 s, 262144 values -->
![duration](../131/signal-179-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 33780-34168.000001 s.
```

<!-- signal: parent_id, 33780-34168.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 33780-34168.000001 s.
```

<!-- signal: span_id, 33780-34168.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 33780-34168.000001 s.
```

<!-- signal: trace_id, 33780-34168.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 33780-34168.000001 s.
```

```text
        Source: part 00011
```

<!-- signal: cmdb_id, 34168-34580.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 34168-34580.000001 s.
```

<!-- signal: duration, 34168-34580.000001 s, 262144 values -->
![duration](../131/signal-184-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 34168-34580.000001 s.
```

<!-- signal: parent_id, 34168-34580.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 34168-34580.000001 s.
```

<!-- signal: span_id, 34168-34580.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 34168-34580.000001 s.
```

<!-- signal: trace_id, 34168-34580.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 34168-34580.000001 s.
```

```text
        Source: part 00012
```

<!-- signal: cmdb_id, 34580-34938.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 34580-34938.000001 s.
```

<!-- signal: duration, 34580-34938.000001 s, 262144 values -->
![duration](../131/signal-189-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 34580-34938.000001 s.
```

<!-- signal: parent_id, 34580-34938.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 34580-34938.000001 s.
```

<!-- signal: span_id, 34580-34938.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 34580-34938.000001 s.
```

<!-- signal: trace_id, 34580-34938.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 34580-34938.000001 s.
```

```text
        Source: part 00013
```

<!-- signal: cmdb_id, 34938-35264.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 34938-35264.000001 s.
```

<!-- signal: duration, 34938-35264.000001 s, 262144 values -->
![duration](../131/signal-194-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 34938-35264.000001 s.
```

<!-- signal: parent_id, 34938-35264.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 34938-35264.000001 s.
```

<!-- signal: span_id, 34938-35264.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 34938-35264.000001 s.
```

<!-- signal: trace_id, 34938-35264.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 34938-35264.000001 s.
```

```text
        Source: part 00014
```

<!-- signal: cmdb_id, 35264-35595.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 35264-35595.000001 s.
```

<!-- signal: duration, 35264-35595.000001 s, 262144 values -->
![duration](../131/signal-199-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 35264-35595.000001 s.
```

<!-- signal: parent_id, 35264-35595.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 35264-35595.000001 s.
```

<!-- signal: span_id, 35264-35595.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 35264-35595.000001 s.
```

<!-- signal: trace_id, 35264-35595.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 35264-35595.000001 s.
```

```text
        Source: part 00015
```

<!-- signal: cmdb_id, 35595-35901.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 35595-35901.000001 s.
```

<!-- signal: duration, 35595-35901.000001 s, 262144 values -->
![duration](../131/signal-204-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 35595-35901.000001 s.
```

<!-- signal: parent_id, 35595-35901.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 35595-35901.000001 s.
```

<!-- signal: span_id, 35595-35901.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 35595-35901.000001 s.
```

<!-- signal: trace_id, 35595-35901.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 35595-35901.000001 s.
```

```text
        Source: part 00016
```

<!-- signal: cmdb_id, 35901-36258.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 35901-36258.000001 s.
```

<!-- signal: duration, 35901-36258.000001 s, 262144 values -->
![duration](../131/signal-209-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 35901-36258.000001 s.
```

<!-- signal: parent_id, 35901-36258.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 35901-36258.000001 s.
```

<!-- signal: span_id, 35901-36258.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 35901-36258.000001 s.
```

<!-- signal: trace_id, 35901-36258.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 35901-36258.000001 s.
```

```text
        Source: part 00017
```

<!-- signal: cmdb_id, 36258-36590.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 36258-36590.000001 s.
```

<!-- signal: duration, 36258-36590.000001 s, 262144 values -->
![duration](../131/signal-214-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 36258-36590.000001 s.
```

<!-- signal: parent_id, 36258-36590.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 36258-36590.000001 s.
```

<!-- signal: span_id, 36258-36590.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 36258-36590.000001 s.
```

<!-- signal: trace_id, 36258-36590.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 36258-36590.000001 s.
```

```text
        Source: part 00018
```

<!-- signal: cmdb_id, 36590-36918.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 36590-36918.000001 s.
```

<!-- signal: duration, 36590-36918.000001 s, 262144 values -->
![duration](../131/signal-219-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 36590-36918.000001 s.
```

<!-- signal: parent_id, 36590-36918.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 36590-36918.000001 s.
```

<!-- signal: span_id, 36590-36918.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 36590-36918.000001 s.
```

<!-- signal: trace_id, 36590-36918.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 36590-36918.000001 s.
```

```text
        Source: part 00019
```

<!-- signal: cmdb_id, 36918-37280.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 36918-37280.000001 s.
```

<!-- signal: duration, 36918-37280.000001 s, 262144 values -->
![duration](../131/signal-224-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 36918-37280.000001 s.
```

<!-- signal: parent_id, 36918-37280.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 36918-37280.000001 s.
```

<!-- signal: span_id, 36918-37280.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 36918-37280.000001 s.
```

<!-- signal: trace_id, 36918-37280.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 36918-37280.000001 s.
```

```text
        Source: part 00020
```

<!-- signal: cmdb_id, 37280-37631.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 37280-37631.000001 s.
```

<!-- signal: duration, 37280-37631.000001 s, 262144 values -->
![duration](../131/signal-229-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 37280-37631.000001 s.
```

<!-- signal: parent_id, 37280-37631.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 37280-37631.000001 s.
```

<!-- signal: span_id, 37280-37631.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 37280-37631.000001 s.
```

<!-- signal: trace_id, 37280-37631.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 37280-37631.000001 s.
```

```text
        Source: part 00021
```

<!-- signal: cmdb_id, 37631-37978.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 37631-37978.000001 s.
```

<!-- signal: duration, 37631-37978.000001 s, 262144 values -->
![duration](../131/signal-234-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 37631-37978.000001 s.
```

<!-- signal: parent_id, 37631-37978.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 37631-37978.000001 s.
```

<!-- signal: span_id, 37631-37978.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 37631-37978.000001 s.
```

<!-- signal: trace_id, 37631-37978.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 37631-37978.000001 s.
```

```text
        Source: part 00022
```

<!-- signal: cmdb_id, 37978-38362.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 37978-38362.000001 s.
```

<!-- signal: duration, 37978-38362.000001 s, 262144 values -->
![duration](../131/signal-239-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 37978-38362.000001 s.
```

<!-- signal: parent_id, 37978-38362.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 37978-38362.000001 s.
```

<!-- signal: span_id, 37978-38362.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 37978-38362.000001 s.
```

<!-- signal: trace_id, 37978-38362.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 37978-38362.000001 s.
```

```text
        Source: part 00023
```

<!-- signal: cmdb_id, 38362-38715.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 38362-38715.000001 s.
```

<!-- signal: duration, 38362-38715.000001 s, 262144 values -->
![duration](../131/signal-244-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 38362-38715.000001 s.
```

<!-- signal: parent_id, 38362-38715.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 38362-38715.000001 s.
```

<!-- signal: span_id, 38362-38715.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 38362-38715.000001 s.
```

<!-- signal: trace_id, 38362-38715.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 38362-38715.000001 s.
```

```text
        Source: part 00024
```

<!-- signal: cmdb_id, 38715-39088.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 38715-39088.000001 s.
```

<!-- signal: duration, 38715-39088.000001 s, 262144 values -->
![duration](../131/signal-249-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 38715-39088.000001 s.
```

<!-- signal: parent_id, 38715-39088.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 38715-39088.000001 s.
```

<!-- signal: span_id, 38715-39088.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 38715-39088.000001 s.
```

<!-- signal: trace_id, 38715-39088.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 38715-39088.000001 s.
```

```text
        Source: part 00025
```

<!-- signal: cmdb_id, 39088-39490.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 39088-39490.000001 s.
```

<!-- signal: duration, 39088-39490.000001 s, 262144 values -->
![duration](../131/signal-254-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 39088-39490.000001 s.
```

<!-- signal: parent_id, 39088-39490.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 39088-39490.000001 s.
```

<!-- signal: span_id, 39088-39490.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 39088-39490.000001 s.
```

<!-- signal: trace_id, 39088-39490.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 39088-39490.000001 s.
```

```text
        Source: part 00026
```

<!-- signal: cmdb_id, 39490-39901.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 39490-39901.000001 s.
```

<!-- signal: duration, 39490-39901.000001 s, 262144 values -->
![duration](../131/signal-259-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 39490-39901.000001 s.
```

<!-- signal: parent_id, 39490-39901.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 39490-39901.000001 s.
```

<!-- signal: span_id, 39490-39901.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 39490-39901.000001 s.
```

<!-- signal: trace_id, 39490-39901.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 39490-39901.000001 s.
```

```text
        Source: part 00027
```

<!-- signal: cmdb_id, 39901-40267.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 39901-40267.000001 s.
```

<!-- signal: duration, 39901-40267.000001 s, 262144 values -->
![duration](../131/signal-264-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 39901-40267.000001 s.
```

<!-- signal: parent_id, 39901-40267.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 39901-40267.000001 s.
```

<!-- signal: span_id, 39901-40267.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 39901-40267.000001 s.
```

<!-- signal: trace_id, 39901-40267.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 39901-40267.000001 s.
```

```text
        Source: part 00028
```

<!-- signal: cmdb_id, 40267-40641.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 40267-40641.000001 s.
```

<!-- signal: duration, 40267-40641.000001 s, 262144 values -->
![duration](../131/signal-269-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 40267-40641.000001 s.
```

<!-- signal: parent_id, 40267-40641.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 40267-40641.000001 s.
```

<!-- signal: span_id, 40267-40641.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 40267-40641.000001 s.
```

<!-- signal: trace_id, 40267-40641.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 40267-40641.000001 s.
```

```text
        Source: part 00029
```

<!-- signal: cmdb_id, 40641-41046.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 40641-41046.000001 s.
```

<!-- signal: duration, 40641-41046.000001 s, 262144 values -->
![duration](../131/signal-274-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 40641-41046.000001 s.
```

<!-- signal: parent_id, 40641-41046.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 40641-41046.000001 s.
```

<!-- signal: span_id, 40641-41046.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 40641-41046.000001 s.
```

<!-- signal: trace_id, 40641-41046.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 40641-41046.000001 s.
```

```text
        Source: part 00030
```

<!-- signal: cmdb_id, 41046-41456.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 41046-41456.000001 s.
```

<!-- signal: duration, 41046-41456.000001 s, 262144 values -->
![duration](../131/signal-279-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 41046-41456.000001 s.
```

<!-- signal: parent_id, 41046-41456.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 41046-41456.000001 s.
```

<!-- signal: span_id, 41046-41456.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 41046-41456.000001 s.
```

<!-- signal: trace_id, 41046-41456.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 41046-41456.000001 s.
```

```text
        Source: part 00031
```

<!-- signal: cmdb_id, 41456-41893.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 41456-41893.000001 s.
```

<!-- signal: duration, 41456-41893.000001 s, 262144 values -->
![duration](../131/signal-284-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 41456-41893.000001 s.
```

<!-- signal: parent_id, 41456-41893.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 41456-41893.000001 s.
```

<!-- signal: span_id, 41456-41893.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 41456-41893.000001 s.
```

<!-- signal: trace_id, 41456-41893.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 41456-41893.000001 s.
```

```text
        Source: part 00032
```

<!-- signal: cmdb_id, 41893-42313.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 41893-42313.000001 s.
```

<!-- signal: duration, 41893-42313.000001 s, 262144 values -->
![duration](../131/signal-289-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 41893-42313.000001 s.
```

<!-- signal: parent_id, 41893-42313.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 41893-42313.000001 s.
```

<!-- signal: span_id, 41893-42313.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 41893-42313.000001 s.
```

<!-- signal: trace_id, 41893-42313.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 41893-42313.000001 s.
```

```text
        Source: part 00033
```

<!-- signal: cmdb_id, 42313-42788.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 42313-42788.000001 s.
```

<!-- signal: duration, 42313-42788.000001 s, 262144 values -->
![duration](../131/signal-294-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 42313-42788.000001 s.
```

<!-- signal: parent_id, 42313-42788.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 42313-42788.000001 s.
```

<!-- signal: span_id, 42313-42788.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 42313-42788.000001 s.
```

<!-- signal: trace_id, 42313-42788.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 42313-42788.000001 s.
```

```text
        Source: part 00034
```

<!-- signal: cmdb_id, 42788-43283.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 42788-43283.000001 s.
```

<!-- signal: duration, 42788-43283.000001 s, 262144 values -->
![duration](../131/signal-299-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 42788-43283.000001 s.
```

<!-- signal: parent_id, 42788-43283.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 42788-43283.000001 s.
```

<!-- signal: span_id, 42788-43283.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 42788-43283.000001 s.
```

<!-- signal: trace_id, 42788-43283.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 42788-43283.000001 s.
```

```text
        Source: part 00035
```

<!-- signal: cmdb_id, 43283-43795.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 43283-43795.000001 s.
```

<!-- signal: duration, 43283-43795.000001 s, 262144 values -->
![duration](../131/signal-304-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 43283-43795.000001 s.
```

<!-- signal: parent_id, 43283-43795.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 43283-43795.000001 s.
```

<!-- signal: span_id, 43283-43795.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 43283-43795.000001 s.
```

<!-- signal: trace_id, 43283-43795.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 43283-43795.000001 s.
```

```text
        Source: part 00036
```

<!-- signal: cmdb_id, 43795-44305.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 43795-44305.000001 s.
```

<!-- signal: duration, 43795-44305.000001 s, 262144 values -->
![duration](../131/signal-309-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 43795-44305.000001 s.
```

<!-- signal: parent_id, 43795-44305.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 43795-44305.000001 s.
```

<!-- signal: span_id, 43795-44305.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 43795-44305.000001 s.
```

<!-- signal: trace_id, 43795-44305.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 43795-44305.000001 s.
```

```text
        Source: part 00037
```

<!-- signal: cmdb_id, 44305-44872.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 44305-44872.000001 s.
```

<!-- signal: duration, 44305-44872.000001 s, 262144 values -->
![duration](../131/signal-314-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 44305-44872.000001 s.
```

<!-- signal: parent_id, 44305-44872.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 44305-44872.000001 s.
```

<!-- signal: span_id, 44305-44872.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 44305-44872.000001 s.
```

<!-- signal: trace_id, 44305-44872.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 44305-44872.000001 s.
```

```text
        Source: part 00038
```

<!-- signal: cmdb_id, 44872-45457.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 44872-45457.000001 s.
```

<!-- signal: duration, 44872-45457.000001 s, 262144 values -->
![duration](../131/signal-319-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 44872-45457.000001 s.
```

<!-- signal: parent_id, 44872-45457.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 44872-45457.000001 s.
```

<!-- signal: span_id, 44872-45457.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 44872-45457.000001 s.
```

<!-- signal: trace_id, 44872-45457.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 44872-45457.000001 s.
```

```text
        Source: part 00039
```

<!-- signal: cmdb_id, 45457-46069.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 45457-46069.000001 s.
```

<!-- signal: duration, 45457-46069.000001 s, 262144 values -->
![duration](../131/signal-324-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 45457-46069.000001 s.
```

<!-- signal: parent_id, 45457-46069.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 45457-46069.000001 s.
```

<!-- signal: span_id, 45457-46069.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 45457-46069.000001 s.
```

<!-- signal: trace_id, 45457-46069.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 45457-46069.000001 s.
```

```text
        Source: part 00040
```

<!-- signal: cmdb_id, 46069-46638.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 46069-46638.000001 s.
```

<!-- signal: duration, 46069-46638.000001 s, 262144 values -->
![duration](../131/signal-329-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 46069-46638.000001 s.
```

<!-- signal: parent_id, 46069-46638.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 46069-46638.000001 s.
```

<!-- signal: span_id, 46069-46638.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 46069-46638.000001 s.
```

<!-- signal: trace_id, 46069-46638.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 46069-46638.000001 s.
```

```text
        Source: part 00041
```

<!-- signal: cmdb_id, 46638-47194.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 46638-47194.000001 s.
```

<!-- signal: duration, 46638-47194.000001 s, 262144 values -->
![duration](../131/signal-334-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 46638-47194.000001 s.
```

<!-- signal: parent_id, 46638-47194.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 46638-47194.000001 s.
```

<!-- signal: span_id, 46638-47194.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 46638-47194.000001 s.
```

<!-- signal: trace_id, 46638-47194.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 46638-47194.000001 s.
```

```text
        Source: part 00042
```

<!-- signal: cmdb_id, 47194-47796.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 47194-47796.000001 s.
```

<!-- signal: duration, 47194-47796.000001 s, 262144 values -->
![duration](../131/signal-339-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 47194-47796.000001 s.
```

<!-- signal: parent_id, 47194-47796.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 47194-47796.000001 s.
```

<!-- signal: span_id, 47194-47796.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 47194-47796.000001 s.
```

<!-- signal: trace_id, 47194-47796.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 47194-47796.000001 s.
```

```text
        Source: part 00043
```

<!-- signal: cmdb_id, 47796-48369.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 47796-48369.000001 s.
```

<!-- signal: duration, 47796-48369.000001 s, 262144 values -->
![duration](../131/signal-344-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 47796-48369.000001 s.
```

<!-- signal: parent_id, 47796-48369.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 47796-48369.000001 s.
```

<!-- signal: span_id, 47796-48369.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 47796-48369.000001 s.
```

<!-- signal: trace_id, 47796-48369.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 47796-48369.000001 s.
```

```text
        Source: part 00044
```

<!-- signal: cmdb_id, 48369-48935.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 48369-48935.000001 s.
```

<!-- signal: duration, 48369-48935.000001 s, 262144 values -->
![duration](../131/signal-349-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 48369-48935.000001 s.
```

<!-- signal: parent_id, 48369-48935.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 48369-48935.000001 s.
```

<!-- signal: span_id, 48369-48935.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 48369-48935.000001 s.
```

<!-- signal: trace_id, 48369-48935.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 48369-48935.000001 s.
```

```text
        Source: part 00045
```

<!-- signal: cmdb_id, 48935-49496.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 48935-49496.000001 s.
```

<!-- signal: duration, 48935-49496.000001 s, 262144 values -->
![duration](../131/signal-354-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 48935-49496.000001 s.
```

<!-- signal: parent_id, 48935-49496.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 48935-49496.000001 s.
```

<!-- signal: span_id, 48935-49496.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 48935-49496.000001 s.
```

<!-- signal: trace_id, 48935-49496.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 48935-49496.000001 s.
```

```text
        Source: part 00046
```

<!-- signal: cmdb_id, 49496-50022.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 49496-50022.000001 s.
```

<!-- signal: duration, 49496-50022.000001 s, 262144 values -->
![duration](../131/signal-359-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 49496-50022.000001 s.
```

<!-- signal: parent_id, 49496-50022.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 49496-50022.000001 s.
```

<!-- signal: span_id, 49496-50022.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 49496-50022.000001 s.
```

<!-- signal: trace_id, 49496-50022.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 49496-50022.000001 s.
```

```text
        Source: part 00047
```

<!-- signal: cmdb_id, 50022-50493.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 50022-50493.000001 s.
```

<!-- signal: duration, 50022-50493.000001 s, 262144 values -->
![duration](../131/signal-364-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 50022-50493.000001 s.
```

<!-- signal: parent_id, 50022-50493.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 50022-50493.000001 s.
```

<!-- signal: span_id, 50022-50493.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 50022-50493.000001 s.
```

<!-- signal: trace_id, 50022-50493.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 50022-50493.000001 s.
```

```text
        Source: part 00048
```

<!-- signal: cmdb_id, 50493-50968.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 50493-50968.000001 s.
```

<!-- signal: duration, 50493-50968.000001 s, 262144 values -->
![duration](../131/signal-369-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 50493-50968.000001 s.
```

<!-- signal: parent_id, 50493-50968.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 50493-50968.000001 s.
```

<!-- signal: span_id, 50493-50968.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 50493-50968.000001 s.
```

<!-- signal: trace_id, 50493-50968.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 50493-50968.000001 s.
```

```text
        Source: part 00049
```

<!-- signal: cmdb_id, 50968-51429.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 50968-51429.000001 s.
```

<!-- signal: duration, 50968-51429.000001 s, 262144 values -->
![duration](../131/signal-374-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 50968-51429.000001 s.
```

<!-- signal: parent_id, 50968-51429.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 50968-51429.000001 s.
```

<!-- signal: span_id, 50968-51429.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 50968-51429.000001 s.
```

<!-- signal: trace_id, 50968-51429.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 50968-51429.000001 s.
```

```text
        Source: part 00050
```

<!-- signal: cmdb_id, 51429-51847.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 51429-51847.000001 s.
```

<!-- signal: duration, 51429-51847.000001 s, 262144 values -->
![duration](../131/signal-379-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 51429-51847.000001 s.
```

<!-- signal: parent_id, 51429-51847.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 51429-51847.000001 s.
```

<!-- signal: span_id, 51429-51847.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 51429-51847.000001 s.
```

<!-- signal: trace_id, 51429-51847.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 51429-51847.000001 s.
```

```text
        Source: part 00051
```

<!-- signal: cmdb_id, 51847-52273.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 51847-52273.000001 s.
```

<!-- signal: duration, 51847-52273.000001 s, 262144 values -->
![duration](../131/signal-384-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 51847-52273.000001 s.
```

<!-- signal: parent_id, 51847-52273.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 51847-52273.000001 s.
```

<!-- signal: span_id, 51847-52273.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 51847-52273.000001 s.
```

<!-- signal: trace_id, 51847-52273.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 51847-52273.000001 s.
```

```text
        Source: part 00052
```

<!-- signal: cmdb_id, 52273-52661.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 52273-52661.000001 s.
```

<!-- signal: duration, 52273-52661.000001 s, 262144 values -->
![duration](../131/signal-389-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 52273-52661.000001 s.
```

<!-- signal: parent_id, 52273-52661.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 52273-52661.000001 s.
```

<!-- signal: span_id, 52273-52661.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 52273-52661.000001 s.
```

<!-- signal: trace_id, 52273-52661.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 52273-52661.000001 s.
```

```text
        Source: part 00053
```

<!-- signal: cmdb_id, 52661-53067.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 52661-53067.000001 s.
```

<!-- signal: duration, 52661-53067.000001 s, 262144 values -->
![duration](../131/signal-394-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 52661-53067.000001 s.
```

<!-- signal: parent_id, 52661-53067.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 52661-53067.000001 s.
```

<!-- signal: span_id, 52661-53067.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 52661-53067.000001 s.
```

<!-- signal: trace_id, 52661-53067.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 52661-53067.000001 s.
```

```text
        Source: part 00054
```

<!-- signal: cmdb_id, 53067-53482.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 53067-53482.000001 s.
```

<!-- signal: duration, 53067-53482.000001 s, 262144 values -->
![duration](../131/signal-399-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 53067-53482.000001 s.
```

<!-- signal: parent_id, 53067-53482.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 53067-53482.000001 s.
```

<!-- signal: span_id, 53067-53482.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 53067-53482.000001 s.
```

<!-- signal: trace_id, 53067-53482.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 53067-53482.000001 s.
```

```text
        Source: part 00055
```

<!-- signal: cmdb_id, 53482-53914.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 53482-53914.000001 s.
```

<!-- signal: duration, 53482-53914.000001 s, 262144 values -->
![duration](../131/signal-404-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 53482-53914.000001 s.
```

<!-- signal: parent_id, 53482-53914.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 53482-53914.000001 s.
```

<!-- signal: span_id, 53482-53914.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 53482-53914.000001 s.
```

<!-- signal: trace_id, 53482-53914.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 53482-53914.000001 s.
```

```text
        Source: part 00056
```

<!-- signal: cmdb_id, 53914-54303.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 53914-54303.000001 s.
```

<!-- signal: duration, 53914-54303.000001 s, 262144 values -->
![duration](../131/signal-409-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 53914-54303.000001 s.
```

<!-- signal: parent_id, 53914-54303.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 53914-54303.000001 s.
```

<!-- signal: span_id, 53914-54303.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 53914-54303.000001 s.
```

<!-- signal: trace_id, 53914-54303.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 53914-54303.000001 s.
```

```text
        Source: part 00057
```

<!-- signal: cmdb_id, 54303-54693.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 54303-54693.000001 s.
```

<!-- signal: duration, 54303-54693.000001 s, 262144 values -->
![duration](../131/signal-414-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 54303-54693.000001 s.
```

<!-- signal: parent_id, 54303-54693.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 54303-54693.000001 s.
```

<!-- signal: span_id, 54303-54693.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 54303-54693.000001 s.
```

<!-- signal: trace_id, 54303-54693.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 54303-54693.000001 s.
```

```text
        Source: part 00058
```

<!-- signal: cmdb_id, 54693-55128.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 54693-55128.000001 s.
```

<!-- signal: duration, 54693-55128.000001 s, 262144 values -->
![duration](../131/signal-419-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 54693-55128.000001 s.
```

<!-- signal: parent_id, 54693-55128.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 54693-55128.000001 s.
```

<!-- signal: span_id, 54693-55128.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 54693-55128.000001 s.
```

<!-- signal: trace_id, 54693-55128.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 54693-55128.000001 s.
```

```text
        Source: part 00059
```

<!-- signal: cmdb_id, 55128-55505.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 55128-55505.000001 s.
```

<!-- signal: duration, 55128-55505.000001 s, 262144 values -->
![duration](../131/signal-424-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 55128-55505.000001 s.
```

<!-- signal: parent_id, 55128-55505.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 55128-55505.000001 s.
```

<!-- signal: span_id, 55128-55505.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 55128-55505.000001 s.
```

<!-- signal: trace_id, 55128-55505.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 55128-55505.000001 s.
```

```text
        Source: part 00060
```

<!-- signal: cmdb_id, 55505-55888.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 55505-55888.000001 s.
```

<!-- signal: duration, 55505-55888.000001 s, 262144 values -->
![duration](../131/signal-429-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 55505-55888.000001 s.
```

<!-- signal: parent_id, 55505-55888.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 55505-55888.000001 s.
```

<!-- signal: span_id, 55505-55888.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 55505-55888.000001 s.
```

<!-- signal: trace_id, 55505-55888.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 55505-55888.000001 s.
```

```text
        Source: part 00061
```

<!-- signal: cmdb_id, 55888-56246.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 55888-56246.000001 s.
```

<!-- signal: duration, 55888-56246.000001 s, 262144 values -->
![duration](../131/signal-434-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 55888-56246.000001 s.
```

<!-- signal: parent_id, 55888-56246.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 55888-56246.000001 s.
```

<!-- signal: span_id, 55888-56246.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 55888-56246.000001 s.
```

<!-- signal: trace_id, 55888-56246.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 55888-56246.000001 s.
```

```text
        Source: part 00062
```

<!-- signal: cmdb_id, 56246-56635.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 56246-56635.000001 s.
```

<!-- signal: duration, 56246-56635.000001 s, 262144 values -->
![duration](../131/signal-439-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 56246-56635.000001 s.
```

<!-- signal: parent_id, 56246-56635.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 56246-56635.000001 s.
```

<!-- signal: span_id, 56246-56635.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 56246-56635.000001 s.
```

<!-- signal: trace_id, 56246-56635.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 56246-56635.000001 s.
```

```text
        Source: part 00063
```

<!-- signal: cmdb_id, 56635-57076.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 56635-57076.000001 s.
```

<!-- signal: duration, 56635-57076.000001 s, 262144 values -->
![duration](../131/signal-444-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 56635-57076.000001 s.
```

<!-- signal: parent_id, 56635-57076.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 56635-57076.000001 s.
```

<!-- signal: span_id, 56635-57076.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 56635-57076.000001 s.
```

<!-- signal: trace_id, 56635-57076.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 56635-57076.000001 s.
```

```text
        Source: part 00064
```

<!-- signal: cmdb_id, 57076-57527.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 57076-57527.000001 s.
```

<!-- signal: duration, 57076-57527.000001 s, 262144 values -->
![duration](../131/signal-449-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 57076-57527.000001 s.
```

<!-- signal: parent_id, 57076-57527.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 57076-57527.000001 s.
```

<!-- signal: span_id, 57076-57527.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 57076-57527.000001 s.
```

<!-- signal: trace_id, 57076-57527.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 57076-57527.000001 s.
```

```text
        Source: part 00065
```

<!-- signal: cmdb_id, 57527-57976.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 57527-57976.000001 s.
```

<!-- signal: duration, 57527-57976.000001 s, 262144 values -->
![duration](../131/signal-454-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 57527-57976.000001 s.
```

<!-- signal: parent_id, 57527-57976.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 57527-57976.000001 s.
```

<!-- signal: span_id, 57527-57976.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 57527-57976.000001 s.
```

<!-- signal: trace_id, 57527-57976.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 57527-57976.000001 s.
```

```text
        Source: part 00066
```

<!-- signal: cmdb_id, 57976-58442.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 57976-58442.000001 s.
```

<!-- signal: duration, 57976-58442.000001 s, 262144 values -->
![duration](../131/signal-459-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 57976-58442.000001 s.
```

<!-- signal: parent_id, 57976-58442.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 57976-58442.000001 s.
```

<!-- signal: span_id, 57976-58442.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 57976-58442.000001 s.
```

<!-- signal: trace_id, 57976-58442.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 57976-58442.000001 s.
```

```text
        Source: part 00067
```

<!-- signal: cmdb_id, 58442-58907.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 58442-58907.000001 s.
```

<!-- signal: duration, 58442-58907.000001 s, 262144 values -->
![duration](../131/signal-464-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 58442-58907.000001 s.
```

<!-- signal: parent_id, 58442-58907.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 58442-58907.000001 s.
```

<!-- signal: span_id, 58442-58907.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 58442-58907.000001 s.
```

<!-- signal: trace_id, 58442-58907.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 58442-58907.000001 s.
```

```text
        Source: part 00068
```

<!-- signal: cmdb_id, 58907-59424.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 58907-59424.000001 s.
```

<!-- signal: duration, 58907-59424.000001 s, 262144 values -->
![duration](../131/signal-469-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 58907-59424.000001 s.
```

<!-- signal: parent_id, 58907-59424.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 58907-59424.000001 s.
```

<!-- signal: span_id, 58907-59424.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 58907-59424.000001 s.
```

<!-- signal: trace_id, 58907-59424.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 58907-59424.000001 s.
```

```text
        Source: part 00069
```

<!-- signal: cmdb_id, 59424-59905.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 59424-59905.000001 s.
```

<!-- signal: duration, 59424-59905.000001 s, 262144 values -->
![duration](../131/signal-474-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 59424-59905.000001 s.
```

<!-- signal: parent_id, 59424-59905.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 59424-59905.000001 s.
```

<!-- signal: span_id, 59424-59905.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 59424-59905.000001 s.
```

<!-- signal: trace_id, 59424-59905.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 59424-59905.000001 s.
```

```text
        Source: part 00070
```

<!-- signal: cmdb_id, 59905-60390.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 59905-60390.000001 s.
```

<!-- signal: duration, 59905-60390.000001 s, 262144 values -->
![duration](../131/signal-479-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 59905-60390.000001 s.
```

<!-- signal: parent_id, 59905-60390.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 59905-60390.000001 s.
```

<!-- signal: span_id, 59905-60390.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 59905-60390.000001 s.
```

<!-- signal: trace_id, 59905-60390.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 59905-60390.000001 s.
```

```text
        Source: part 00071
```

<!-- signal: cmdb_id, 60390-60840.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 60390-60840.000001 s.
```

<!-- signal: duration, 60390-60840.000001 s, 262144 values -->
![duration](../131/signal-484-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 60390-60840.000001 s.
```

<!-- signal: parent_id, 60390-60840.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 60390-60840.000001 s.
```

<!-- signal: span_id, 60390-60840.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 60390-60840.000001 s.
```

<!-- signal: trace_id, 60390-60840.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 60390-60840.000001 s.
```

```text
        Source: part 00072
```

<!-- signal: cmdb_id, 60840-61295.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 60840-61295.000001 s.
```

<!-- signal: duration, 60840-61295.000001 s, 262144 values -->
![duration](../131/signal-489-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 60840-61295.000001 s.
```

<!-- signal: parent_id, 60840-61295.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 60840-61295.000001 s.
```

<!-- signal: span_id, 60840-61295.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 60840-61295.000001 s.
```

<!-- signal: trace_id, 60840-61295.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 60840-61295.000001 s.
```

```text
        Source: part 00073
```

<!-- signal: cmdb_id, 61295-61716.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 61295-61716.000001 s.
```

<!-- signal: duration, 61295-61716.000001 s, 262144 values -->
![duration](../131/signal-494-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 61295-61716.000001 s.
```

<!-- signal: parent_id, 61295-61716.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 61295-61716.000001 s.
```

<!-- signal: span_id, 61295-61716.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 61295-61716.000001 s.
```

<!-- signal: trace_id, 61295-61716.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 61295-61716.000001 s.
```

```text
        Source: part 00074
```

<!-- signal: cmdb_id, 61716-62237.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 61716-62237.000001 s.
```

<!-- signal: duration, 61716-62237.000001 s, 262144 values -->
![duration](../131/signal-499-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 61716-62237.000001 s.
```

<!-- signal: parent_id, 61716-62237.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 61716-62237.000001 s.
```

<!-- signal: span_id, 61716-62237.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 61716-62237.000001 s.
```

<!-- signal: trace_id, 61716-62237.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 61716-62237.000001 s.
```

```text
        Source: part 00075
```

<!-- signal: cmdb_id, 62237-62870.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 62237-62870.000001 s.
```

<!-- signal: duration, 62237-62870.000001 s, 262144 values -->
![duration](../131/signal-504-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 62237-62870.000001 s.
```

<!-- signal: parent_id, 62237-62870.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 62237-62870.000001 s.
```

<!-- signal: span_id, 62237-62870.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 62237-62870.000001 s.
```

<!-- signal: trace_id, 62237-62870.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 62237-62870.000001 s.
```

```text
        Source: part 00076
```

<!-- signal: cmdb_id, 62870-63412.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 62870-63412.000001 s.
```

<!-- signal: duration, 62870-63412.000001 s, 262144 values -->
![duration](../131/signal-509-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 62870-63412.000001 s.
```

<!-- signal: parent_id, 62870-63412.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 62870-63412.000001 s.
```

<!-- signal: span_id, 62870-63412.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 62870-63412.000001 s.
```

<!-- signal: trace_id, 62870-63412.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 62870-63412.000001 s.
```

```text
        Source: part 00077
```

<!-- signal: cmdb_id, 63412-64102.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 63412-64102.000001 s.
```

<!-- signal: duration, 63412-64102.000001 s, 262144 values -->
![duration](../131/signal-514-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 63412-64102.000001 s.
```

<!-- signal: parent_id, 63412-64102.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 63412-64102.000001 s.
```

<!-- signal: span_id, 63412-64102.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 63412-64102.000001 s.
```

<!-- signal: trace_id, 63412-64102.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 63412-64102.000001 s.
```

```text
        Source: part 00078
```

<!-- signal: cmdb_id, 64102-64787.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 64102-64787.000001 s.
```

<!-- signal: duration, 64102-64787.000001 s, 262144 values -->
![duration](../131/signal-519-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 64102-64787.000001 s.
```

<!-- signal: parent_id, 64102-64787.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 64102-64787.000001 s.
```

<!-- signal: span_id, 64102-64787.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 64102-64787.000001 s.
```

<!-- signal: trace_id, 64102-64787.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 64102-64787.000001 s.
```

```text
        Source: part 00079
```

<!-- signal: cmdb_id, 64787-65482.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 64787-65482.000001 s.
```

<!-- signal: duration, 64787-65482.000001 s, 262144 values -->
![duration](../131/signal-524-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 64787-65482.000001 s.
```

<!-- signal: parent_id, 64787-65482.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 64787-65482.000001 s.
```

<!-- signal: span_id, 64787-65482.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 64787-65482.000001 s.
```

<!-- signal: trace_id, 64787-65482.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 64787-65482.000001 s.
```

```text
        Source: part 00080
```

<!-- signal: cmdb_id, 65482-66217.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 65482-66217.000001 s.
```

<!-- signal: duration, 65482-66217.000001 s, 262144 values -->
![duration](../131/signal-529-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 65482-66217.000001 s.
```

<!-- signal: parent_id, 65482-66217.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 65482-66217.000001 s.
```

<!-- signal: span_id, 65482-66217.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 65482-66217.000001 s.
```

<!-- signal: trace_id, 65482-66217.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 65482-66217.000001 s.
```

```text
        Source: part 00081
```

<!-- signal: cmdb_id, 66217-67073.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 66217-67073.000001 s.
```

<!-- signal: duration, 66217-67073.000001 s, 262144 values -->
![duration](../131/signal-534-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 66217-67073.000001 s.
```

<!-- signal: parent_id, 66217-67073.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 66217-67073.000001 s.
```

<!-- signal: span_id, 66217-67073.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 66217-67073.000001 s.
```

<!-- signal: trace_id, 66217-67073.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 66217-67073.000001 s.
```

```text
        Source: part 00082
```

<!-- signal: cmdb_id, 67073-67946.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 67073-67946.000001 s.
```

<!-- signal: duration, 67073-67946.000001 s, 262144 values -->
![duration](../131/signal-539-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 67073-67946.000001 s.
```

<!-- signal: parent_id, 67073-67946.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 67073-67946.000001 s.
```

<!-- signal: span_id, 67073-67946.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 67073-67946.000001 s.
```

<!-- signal: trace_id, 67073-67946.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 67073-67946.000001 s.
```

```text
        Source: part 00083
```

<!-- signal: cmdb_id, 67946-68784.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 67946-68784.000001 s.
```

<!-- signal: duration, 67946-68784.000001 s, 262144 values -->
![duration](../131/signal-544-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 67946-68784.000001 s.
```

<!-- signal: parent_id, 67946-68784.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 67946-68784.000001 s.
```

<!-- signal: span_id, 67946-68784.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 67946-68784.000001 s.
```

<!-- signal: trace_id, 67946-68784.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 67946-68784.000001 s.
```

```text
        Source: part 00084
```

<!-- signal: cmdb_id, 68784-69823.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 68784-69823.000001 s.
```

<!-- signal: duration, 68784-69823.000001 s, 262144 values -->
![duration](../131/signal-549-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 68784-69823.000001 s.
```

<!-- signal: parent_id, 68784-69823.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 68784-69823.000001 s.
```

<!-- signal: span_id, 68784-69823.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 68784-69823.000001 s.
```

<!-- signal: trace_id, 68784-69823.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 68784-69823.000001 s.
```

```text
        Source: part 00085
```

<!-- signal: cmdb_id, 69823-70702.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 69823-70702.000001 s.
```

<!-- signal: duration, 69823-70702.000001 s, 262144 values -->
![duration](../131/signal-554-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 69823-70702.000001 s.
```

<!-- signal: parent_id, 69823-70702.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 69823-70702.000001 s.
```

<!-- signal: span_id, 69823-70702.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 69823-70702.000001 s.
```

<!-- signal: trace_id, 69823-70702.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 69823-70702.000001 s.
```

```text
        Source: part 00086
```

<!-- signal: cmdb_id, 70702-71699.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 70702-71699.000001 s.
```

<!-- signal: duration, 70702-71699.000001 s, 262144 values -->
![duration](../131/signal-559-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 70702-71699.000001 s.
```

<!-- signal: parent_id, 70702-71699.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 70702-71699.000001 s.
```

<!-- signal: span_id, 70702-71699.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 70702-71699.000001 s.
```

<!-- signal: trace_id, 70702-71699.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 70702-71699.000001 s.
```

```text
        Source: part 00087
```

<!-- signal: cmdb_id, 71699-72646.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 71699-72646.000001 s.
```

<!-- signal: duration, 71699-72646.000001 s, 262144 values -->
![duration](../131/signal-564-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 71699-72646.000001 s.
```

<!-- signal: parent_id, 71699-72646.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 71699-72646.000001 s.
```

<!-- signal: span_id, 71699-72646.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 71699-72646.000001 s.
```

<!-- signal: trace_id, 71699-72646.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 71699-72646.000001 s.
```

```text
        Source: part 00088
```

<!-- signal: cmdb_id, 72646-73533.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 72646-73533.000001 s.
```

<!-- signal: duration, 72646-73533.000001 s, 262144 values -->
![duration](../131/signal-569-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 72646-73533.000001 s.
```

<!-- signal: parent_id, 72646-73533.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 72646-73533.000001 s.
```

<!-- signal: span_id, 72646-73533.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 72646-73533.000001 s.
```

<!-- signal: trace_id, 72646-73533.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 72646-73533.000001 s.
```

```text
        Source: part 00089
```

<!-- signal: cmdb_id, 73533-74420.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 73533-74420.000001 s.
```

<!-- signal: duration, 73533-74420.000001 s, 262144 values -->
![duration](../131/signal-574-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 73533-74420.000001 s.
```

<!-- signal: parent_id, 73533-74420.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 73533-74420.000001 s.
```

<!-- signal: span_id, 73533-74420.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 73533-74420.000001 s.
```

<!-- signal: trace_id, 73533-74420.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 73533-74420.000001 s.
```

```text
        Source: part 00090
```

<!-- signal: cmdb_id, 74420-75450.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 74420-75450.000001 s.
```

<!-- signal: duration, 74420-75450.000001 s, 262144 values -->
![duration](../131/signal-579-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 74420-75450.000001 s.
```

<!-- signal: parent_id, 74420-75450.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 74420-75450.000001 s.
```

<!-- signal: span_id, 74420-75450.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 74420-75450.000001 s.
```

<!-- signal: trace_id, 74420-75450.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 74420-75450.000001 s.
```

```text
        Source: part 00091
```

<!-- signal: cmdb_id, 75450-76490.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 75450-76490.000001 s.
```

<!-- signal: duration, 75450-76490.000001 s, 262144 values -->
![duration](../131/signal-584-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 75450-76490.000001 s.
```

<!-- signal: parent_id, 75450-76490.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 75450-76490.000001 s.
```

<!-- signal: span_id, 75450-76490.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 75450-76490.000001 s.
```

<!-- signal: trace_id, 75450-76490.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 75450-76490.000001 s.
```

```text
        Source: part 00092
```

<!-- signal: cmdb_id, 76490-77507.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 76490-77507.000001 s.
```

<!-- signal: duration, 76490-77507.000001 s, 262144 values -->
![duration](../131/signal-589-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 76490-77507.000001 s.
```

<!-- signal: parent_id, 76490-77507.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 76490-77507.000001 s.
```

<!-- signal: span_id, 76490-77507.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 76490-77507.000001 s.
```

<!-- signal: trace_id, 76490-77507.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 76490-77507.000001 s.
```

```text
        Source: part 00093
```

<!-- signal: cmdb_id, 77507-78575.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 77507-78575.000001 s.
```

<!-- signal: duration, 77507-78575.000001 s, 262144 values -->
![duration](../131/signal-594-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 77507-78575.000001 s.
```

<!-- signal: parent_id, 77507-78575.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 77507-78575.000001 s.
```

<!-- signal: span_id, 77507-78575.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 77507-78575.000001 s.
```

<!-- signal: trace_id, 77507-78575.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 77507-78575.000001 s.
```

```text
        Source: part 00094
```

<!-- signal: cmdb_id, 78575-79990.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 78575-79990.000001 s.
```

<!-- signal: duration, 78575-79990.000001 s, 262144 values -->
![duration](../131/signal-599-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 78575-79990.000001 s.
```

<!-- signal: parent_id, 78575-79990.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 78575-79990.000001 s.
```

<!-- signal: span_id, 78575-79990.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 78575-79990.000001 s.
```

<!-- signal: trace_id, 78575-79990.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 78575-79990.000001 s.
```

```text
        Source: part 00095
```

<!-- signal: cmdb_id, 79990-81696.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 79990-81696.000001 s.
```

<!-- signal: duration, 79990-81696.000001 s, 262144 values -->
![duration](../131/signal-604-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 79990-81696.000001 s.
```

<!-- signal: parent_id, 79990-81696.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 79990-81696.000001 s.
```

<!-- signal: span_id, 79990-81696.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 79990-81696.000001 s.
```

<!-- signal: trace_id, 79990-81696.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 79990-81696.000001 s.
```

```text
        Source: part 00096
```

<!-- signal: cmdb_id, 81696-83850.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 81696-83850.000001 s.
```

<!-- signal: duration, 81696-83850.000001 s, 262144 values -->
![duration](../131/signal-609-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 81696-83850.000001 s.
```

<!-- signal: parent_id, 81696-83850.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 81696-83850.000001 s.
```

<!-- signal: span_id, 81696-83850.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 81696-83850.000001 s.
```

<!-- signal: trace_id, 81696-83850.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 81696-83850.000001 s.
```

```text
        Source: part 00097
```

<!-- signal: cmdb_id, 83850-86402.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 83850-86402.000001 s.
```

<!-- signal: duration, 83850-86402.000001 s, 262144 values -->
![duration](../131/signal-614-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 83850-86402.000001 s.
```

<!-- signal: parent_id, 83850-86402.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 83850-86402.000001 s.
```

<!-- signal: span_id, 83850-86402.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 83850-86402.000001 s.
```

<!-- signal: trace_id, 83850-86402.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 83850-86402.000001 s.
```

```text
        Source: part 00098
```

<!-- signal: cmdb_id, 86402-86459.000001 s, 9727 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 86402-86459.000001 s.
```

<!-- signal: duration, 86402-86459.000001 s, 9727 values -->
![duration](../131/signal-619-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 86402-86459.000001 s.
```

<!-- signal: parent_id, 86402-86459.000001 s, 9727 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 86402-86459.000001 s.
```

<!-- signal: span_id, 86402-86459.000001 s, 9727 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 86402-86459.000001 s.
```

<!-- signal: trace_id, 86402-86459.000001 s, 9727 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 86402-86459.000001 s.
```

```text
A failure was reported within the time range of March 25, 2021, from 19:30 to 20:00. Currently, the root cause component, the exact time of root cause occurrence, and the underlying reason for the failure are unknown. Please identify the root cause occurrence time, the affected component, and the reason for this failure.
```

## Target

```text
{"1":{"root cause component":"Tomcat04","root cause occurrence datetime":"2021-03-25 19:40:00","root cause reason":"high CPU usage"}}
```
