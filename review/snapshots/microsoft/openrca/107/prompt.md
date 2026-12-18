# microsoft/openrca@1.0.0 · Task 107 · AnswerTask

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
  incident_window (Thirty-minute incident interval stated in the source question.) (66660-68460 s)
  Source: logs
    Source: log_service.csv
      Source: cmdb_id=Mysql01, log_name=error
        Source: part 00000
```

<!-- signal: log_id, 42969-64568.000001 s, 6 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 42969-64568.000001 s.
```

<!-- signal: value, 42969-64568.000001 s, 6 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 42969-64568.000001 s.
```

```text
      Source: cmdb_id=Mysql01, log_name=slow
        Source: part 00000
```

<!-- signal: log_id, 59402-68471.000001 s, 1181 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 59402-68471.000001 s.
```

<!-- signal: value, 59402-68471.000001 s, 1181 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 59402-68471.000001 s.
```

```text
      Source: cmdb_id=Mysql02, log_name=error
        Source: part 00000
```

<!-- signal: log_id, 85-64571.000001 s, 19 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 85-64571.000001 s.
```

<!-- signal: value, 85-64571.000001 s, 19 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 85-64571.000001 s.
```

```text
      Source: cmdb_id=Mysql02, log_name=slow
        Source: part 00000
```

<!-- signal: log_id, 68342-68478.000001 s, 2788 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 68342-68478.000001 s.
```

<!-- signal: value, 68342-68478.000001 s, 2788 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 68342-68478.000001 s.
```

```text
      Source: cmdb_id=Tomcat01, log_name=gc
        Source: part 00000
```

<!-- signal: log_id, 337-86085.000001 s, 529 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 337-86085.000001 s.
```

<!-- signal: value, 337-86085.000001 s, 529 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 337-86085.000001 s.
```

```text
      Source: cmdb_id=Tomcat01, log_name=localhost_access_log
        Source: part 00000
```

<!-- signal: log_id, 60-61470.000001 s, 248496 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 60-61470.000001 s.
```

<!-- signal: value, 60-61470.000001 s, 248496 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 60-61470.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 61470-61470.000001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 61470-61470.000001 s.
```

<!-- signal: value, 61470-61470.000001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 61470-61470.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 61470-62821.000001 s, 9123 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 61470-62821.000001 s.
```

<!-- signal: value, 61470-62821.000001 s, 9123 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 61470-62821.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 62822-86174.000001 s, 73899 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 62822-86174.000001 s.
```

<!-- signal: value, 62822-86174.000001 s, 73899 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 62822-86174.000001 s.
```

```text
      Source: cmdb_id=Tomcat02, log_name=gc
        Source: part 00000
```

<!-- signal: log_id, 103-86130.000001 s, 529 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 103-86130.000001 s.
```

<!-- signal: value, 103-86130.000001 s, 529 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 103-86130.000001 s.
```

```text
      Source: cmdb_id=Tomcat02, log_name=localhost_access_log
        Source: part 00000
```

<!-- signal: log_id, 60-53743.000001 s, 187716 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 60-53743.000001 s.
```

<!-- signal: value, 60-53743.000001 s, 187716 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 60-53743.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 53743-86180.000001 s, 143715 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 53743-86180.000001 s.
```

<!-- signal: value, 53743-86180.000001 s, 143715 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 53743-86180.000001 s.
```

```text
      Source: cmdb_id=Tomcat03, log_name=gc
        Source: part 00000
```

<!-- signal: log_id, 195-85875.000001 s, 529 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 195-85875.000001 s.
```

<!-- signal: value, 195-85875.000001 s, 529 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 195-85875.000001 s.
```

```text
      Source: cmdb_id=Tomcat03, log_name=localhost_access_log
        Source: part 00000
```

<!-- signal: log_id, 60-43082.000001 s, 117900 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 60-43082.000001 s.
```

<!-- signal: value, 60-43082.000001 s, 117900 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 60-43082.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 43082-86162.000001 s, 214152 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 43082-86162.000001 s.
```

<!-- signal: value, 43082-86162.000001 s, 214152 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 43082-86162.000001 s.
```

```text
      Source: cmdb_id=Tomcat04, log_name=gc
        Source: part 00000
```

<!-- signal: log_id, 127-86155.000001 s, 600 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 127-86155.000001 s.
```

<!-- signal: value, 127-86155.000001 s, 600 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 127-86155.000001 s.
```

```text
      Source: cmdb_id=Tomcat04, log_name=localhost_access_log
        Source: part 00000
```

<!-- signal: log_id, 60-35256.000001 s, 47392 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 60-35256.000001 s.
```

<!-- signal: value, 60-35256.000001 s, 47392 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 60-35256.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 35256-72077.000001 s, 248474 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 35256-72077.000001 s.
```

<!-- signal: value, 35256-72077.000001 s, 248474 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 35256-72077.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 72077-72082.000001 s, 22 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 72077-72082.000001 s.
```

<!-- signal: value, 72077-72082.000001 s, 22 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 72077-72082.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 72082-75924.000001 s, 13648 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 72082-75924.000001 s.
```

<!-- signal: value, 72082-75924.000001 s, 13648 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 72082-75924.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: log_id, 75924-86177.000001 s, 20762 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 75924-86177.000001 s.
```

<!-- signal: value, 75924-86177.000001 s, 20762 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 75924-86177.000001 s.
```

```text
      Source: cmdb_id=apache01, log_name=apache_access_log
        Source: part 00000
```

<!-- signal: log_id, 60-42959.000001 s, 232967 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 60-42959.000001 s.
```

<!-- signal: value, 60-42959.000001 s, 232967 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 60-42959.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 42959-42959.000001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 42959-42959.000001 s.
```

<!-- signal: value, 42959-42959.000001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 42959-42959.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 42959-43586.000001 s, 8413 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 42959-43586.000001 s.
```

<!-- signal: value, 42959-43586.000001 s, 8413 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 42959-43586.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 43586-59925.000001 s, 232902 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 43586-59925.000001 s.
```

<!-- signal: value, 43586-59925.000001 s, 232902 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 43586-59925.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: log_id, 59926-59926.000001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 59926-59926.000001 s.
```

<!-- signal: value, 59926-59926.000001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 59926-59926.000001 s.
```

```text
        Source: part 00005
```

<!-- signal: log_id, 59926-61893.000001 s, 29241 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 59926-61893.000001 s.
```

<!-- signal: value, 59926-61893.000001 s, 29241 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 59926-61893.000001 s.
```

```text
        Source: part 00006
```

<!-- signal: log_id, 61893-86162.000001 s, 156323 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 61893-86162.000001 s.
```

<!-- signal: value, 61893-86162.000001 s, 156323 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 61893-86162.000001 s.
```

```text
      Source: cmdb_id=apache02, log_name=apache_access_log
        Source: part 00000
```

<!-- signal: log_id, 60-35772.000001 s, 105821 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 60-35772.000001 s.
```

<!-- signal: value, 60-35772.000001 s, 105821 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 60-35772.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 35772-51435.000001 s, 232929 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 35772-51435.000001 s.
```

<!-- signal: value, 35772-51435.000001 s, 232929 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 35772-51435.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 51435-53224.000001 s, 29215 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 51435-53224.000001 s.
```

<!-- signal: value, 51435-53224.000001 s, 29215 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 51435-53224.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 53224-72817.000001 s, 232995 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 53224-72817.000001 s.
```

<!-- signal: value, 53224-72817.000001 s, 232995 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 53224-72817.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: log_id, 72817-72821.000001 s, 29 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 72817-72821.000001 s.
```

<!-- signal: value, 72817-72821.000001 s, 29 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 72817-72821.000001 s.
```

```text
        Source: part 00005
```

<!-- signal: log_id, 72821-77135.000001 s, 29120 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 72821-77135.000001 s.
```

<!-- signal: value, 72821-77135.000001 s, 29120 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 72821-77135.000001 s.
```

```text
        Source: part 00006
```

<!-- signal: log_id, 77136-86171.000001 s, 36015 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 77136-86171.000001 s.
```

<!-- signal: value, 77136-86171.000001 s, 36015 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 77136-86171.000001 s.
```

```text
  Source: metrics
    Source: metric_app.csv
      Source: tc=ServiceTest1
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1294 values -->
![cnt](../103/signal-71-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1294 values -->
![mrt](../103/signal-72-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1294 values -->
![rr](../103/signal-73-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1294 values -->
![sr](../103/signal-74-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
      Source: tc=ServiceTest10
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1245 values -->
![cnt](../103/signal-75-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1245 values -->
![mrt](../103/signal-76-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1245 values -->
![rr](../103/signal-77-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1245 values -->
![sr](../103/signal-78-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
      Source: tc=ServiceTest11
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1235 values -->
![cnt](../103/signal-79-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1235 values -->
![mrt](../103/signal-80-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1235 values -->
![rr](../103/signal-81-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1235 values -->
![sr](../103/signal-82-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
      Source: tc=ServiceTest2
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1243 values -->
![cnt](../103/signal-83-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1243 values -->
![mrt](../103/signal-84-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1243 values -->
![rr](../103/signal-85-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1243 values -->
![sr](../103/signal-86-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
      Source: tc=ServiceTest3
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1250 values -->
![cnt](../103/signal-87-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1250 values -->
![mrt](../103/signal-88-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1250 values -->
![rr](../103/signal-89-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1250 values -->
![sr](../103/signal-90-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
      Source: tc=ServiceTest4
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1251 values -->
![cnt](../103/signal-91-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1251 values -->
![mrt](../103/signal-92-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1251 values -->
![rr](../103/signal-93-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1251 values -->
![sr](../103/signal-94-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
      Source: tc=ServiceTest5
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1264 values -->
![cnt](../103/signal-95-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1264 values -->
![mrt](../103/signal-96-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1264 values -->
![rr](../103/signal-97-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1264 values -->
![sr](../103/signal-98-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
      Source: tc=ServiceTest6
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1254 values -->
![cnt](../103/signal-99-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1254 values -->
![mrt](../103/signal-100-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1254 values -->
![rr](../103/signal-101-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1254 values -->
![sr](../103/signal-102-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
      Source: tc=ServiceTest7
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1246 values -->
![cnt](../103/signal-103-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1246 values -->
![mrt](../103/signal-104-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1246 values -->
![rr](../103/signal-105-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1246 values -->
![sr](../103/signal-106-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
      Source: tc=ServiceTest8
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1252 values -->
![cnt](../103/signal-107-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1252 values -->
![mrt](../103/signal-108-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1252 values -->
![rr](../103/signal-109-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1252 values -->
![sr](../103/signal-110-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
      Source: tc=ServiceTest9
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1229 values -->
![cnt](../103/signal-111-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1229 values -->
![mrt](../103/signal-112-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1229 values -->
![rr](../103/signal-113-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1229 values -->
![sr](../103/signal-114-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
    Source: metric_container.csv
      Source: all rows
        Source: part 00000
```

<!-- signal: cmdb_id, 60-16560.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 60-16560.000001 s.
```

<!-- signal: kpi_name, 60-16560.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 60-16560.000001 s.
```

<!-- signal: value, 60-16560.000001 s, 262144 values -->
![value](../103/signal-117-value.svg)

```text
          Channel value: OpenRCA metric_container value, 60-16560.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: cmdb_id, 16560-33180.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 16560-33180.000001 s.
```

<!-- signal: kpi_name, 16560-33180.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 16560-33180.000001 s.
```

<!-- signal: value, 16560-33180.000001 s, 262144 values -->
![value](../103/signal-120-value.svg)

```text
          Channel value: OpenRCA metric_container value, 16560-33180.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: cmdb_id, 33180-55860.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 33180-55860.000001 s.
```

<!-- signal: kpi_name, 33180-55860.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 33180-55860.000001 s.
```

<!-- signal: value, 33180-55860.000001 s, 262144 values -->
![value](../103/signal-123-value.svg)

```text
          Channel value: OpenRCA metric_container value, 33180-55860.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: cmdb_id, 55860-79500.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 55860-79500.000001 s.
```

<!-- signal: kpi_name, 55860-79500.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 55860-79500.000001 s.
```

<!-- signal: value, 55860-79500.000001 s, 262144 values -->
![value](../103/signal-126-value.svg)

```text
          Channel value: OpenRCA metric_container value, 55860-79500.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: cmdb_id, 79500-86400.000001 s, 78933 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 79500-86400.000001 s.
```

<!-- signal: kpi_name, 79500-86400.000001 s, 78933 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 79500-86400.000001 s.
```

<!-- signal: value, 79500-86400.000001 s, 78933 values -->
![value](../103/signal-129-value.svg)

```text
          Channel value: OpenRCA metric_container value, 79500-86400.000001 s.
```

```text
  Source: traces
    Source: trace_span.csv
      Source: all rows
        Source: part 00000
```

<!-- signal: cmdb_id, 58-2005.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 58-2005.000001 s.
```

<!-- signal: duration, 58-2005.000001 s, 262144 values -->
![duration](../103/signal-131-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 58-2005.000001 s.
```

<!-- signal: parent_id, 58-2005.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 58-2005.000001 s.
```

<!-- signal: span_id, 58-2005.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 58-2005.000001 s.
```

<!-- signal: trace_id, 58-2005.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 58-2005.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: cmdb_id, 2005-9814.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 2005-9814.000001 s.
```

<!-- signal: duration, 2005-9814.000001 s, 262144 values -->
![duration](../103/signal-136-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 2005-9814.000001 s.
```

<!-- signal: parent_id, 2005-9814.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 2005-9814.000001 s.
```

<!-- signal: span_id, 2005-9814.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 2005-9814.000001 s.
```

<!-- signal: trace_id, 2005-9814.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 2005-9814.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: cmdb_id, 9814-26270.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 9814-26270.000001 s.
```

<!-- signal: duration, 9814-26270.000001 s, 262144 values -->
![duration](../103/signal-141-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 9814-26270.000001 s.
```

<!-- signal: parent_id, 9814-26270.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 9814-26270.000001 s.
```

<!-- signal: span_id, 9814-26270.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 9814-26270.000001 s.
```

<!-- signal: trace_id, 9814-26270.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 9814-26270.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: cmdb_id, 26270-29123.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 26270-29123.000001 s.
```

<!-- signal: duration, 26270-29123.000001 s, 262144 values -->
![duration](../103/signal-146-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 26270-29123.000001 s.
```

<!-- signal: parent_id, 26270-29123.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 26270-29123.000001 s.
```

<!-- signal: span_id, 26270-29123.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 26270-29123.000001 s.
```

<!-- signal: trace_id, 26270-29123.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 26270-29123.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: cmdb_id, 29123-30496.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 29123-30496.000001 s.
```

<!-- signal: duration, 29123-30496.000001 s, 262144 values -->
![duration](../103/signal-151-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 29123-30496.000001 s.
```

<!-- signal: parent_id, 29123-30496.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 29123-30496.000001 s.
```

<!-- signal: span_id, 29123-30496.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 29123-30496.000001 s.
```

<!-- signal: trace_id, 29123-30496.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 29123-30496.000001 s.
```

```text
        Source: part 00005
```

<!-- signal: cmdb_id, 30496-31530.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 30496-31530.000001 s.
```

<!-- signal: duration, 30496-31530.000001 s, 262144 values -->
![duration](../103/signal-156-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 30496-31530.000001 s.
```

<!-- signal: parent_id, 30496-31530.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 30496-31530.000001 s.
```

<!-- signal: span_id, 30496-31530.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 30496-31530.000001 s.
```

<!-- signal: trace_id, 30496-31530.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 30496-31530.000001 s.
```

```text
        Source: part 00006
```

<!-- signal: cmdb_id, 31530-32345.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 31530-32345.000001 s.
```

<!-- signal: duration, 31530-32345.000001 s, 262144 values -->
![duration](../103/signal-161-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 31530-32345.000001 s.
```

<!-- signal: parent_id, 31530-32345.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 31530-32345.000001 s.
```

<!-- signal: span_id, 31530-32345.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 31530-32345.000001 s.
```

<!-- signal: trace_id, 31530-32345.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 31530-32345.000001 s.
```

```text
        Source: part 00007
```

<!-- signal: cmdb_id, 32345-32852.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 32345-32852.000001 s.
```

<!-- signal: duration, 32345-32852.000001 s, 262144 values -->
![duration](../103/signal-166-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 32345-32852.000001 s.
```

<!-- signal: parent_id, 32345-32852.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 32345-32852.000001 s.
```

<!-- signal: span_id, 32345-32852.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 32345-32852.000001 s.
```

<!-- signal: trace_id, 32345-32852.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 32345-32852.000001 s.
```

```text
        Source: part 00008
```

<!-- signal: cmdb_id, 32852-33297.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 32852-33297.000001 s.
```

<!-- signal: duration, 32852-33297.000001 s, 262144 values -->
![duration](../103/signal-171-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 32852-33297.000001 s.
```

<!-- signal: parent_id, 32852-33297.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 32852-33297.000001 s.
```

<!-- signal: span_id, 32852-33297.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 32852-33297.000001 s.
```

<!-- signal: trace_id, 32852-33297.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 32852-33297.000001 s.
```

```text
        Source: part 00009
```

<!-- signal: cmdb_id, 33297-33759.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 33297-33759.000001 s.
```

<!-- signal: duration, 33297-33759.000001 s, 262144 values -->
![duration](../103/signal-176-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 33297-33759.000001 s.
```

<!-- signal: parent_id, 33297-33759.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 33297-33759.000001 s.
```

<!-- signal: span_id, 33297-33759.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 33297-33759.000001 s.
```

<!-- signal: trace_id, 33297-33759.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 33297-33759.000001 s.
```

```text
        Source: part 00010
```

<!-- signal: cmdb_id, 33759-34149.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 33759-34149.000001 s.
```

<!-- signal: duration, 33759-34149.000001 s, 262144 values -->
![duration](../103/signal-181-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 33759-34149.000001 s.
```

<!-- signal: parent_id, 33759-34149.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 33759-34149.000001 s.
```

<!-- signal: span_id, 33759-34149.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 33759-34149.000001 s.
```

<!-- signal: trace_id, 33759-34149.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 33759-34149.000001 s.
```

```text
        Source: part 00011
```

<!-- signal: cmdb_id, 34149-34562.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 34149-34562.000001 s.
```

<!-- signal: duration, 34149-34562.000001 s, 262144 values -->
![duration](../103/signal-186-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 34149-34562.000001 s.
```

<!-- signal: parent_id, 34149-34562.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 34149-34562.000001 s.
```

<!-- signal: span_id, 34149-34562.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 34149-34562.000001 s.
```

<!-- signal: trace_id, 34149-34562.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 34149-34562.000001 s.
```

```text
        Source: part 00012
```

<!-- signal: cmdb_id, 34562-36226.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 34562-36226.000001 s.
```

<!-- signal: duration, 34562-36226.000001 s, 262144 values -->
![duration](../103/signal-191-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 34562-36226.000001 s.
```

<!-- signal: parent_id, 34562-36226.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 34562-36226.000001 s.
```

<!-- signal: span_id, 34562-36226.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 34562-36226.000001 s.
```

<!-- signal: trace_id, 34562-36226.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 34562-36226.000001 s.
```

```text
        Source: part 00013
```

<!-- signal: cmdb_id, 36226-36574.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 36226-36574.000001 s.
```

<!-- signal: duration, 36226-36574.000001 s, 262144 values -->
![duration](../103/signal-196-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 36226-36574.000001 s.
```

<!-- signal: parent_id, 36226-36574.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 36226-36574.000001 s.
```

<!-- signal: span_id, 36226-36574.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 36226-36574.000001 s.
```

<!-- signal: trace_id, 36226-36574.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 36226-36574.000001 s.
```

```text
        Source: part 00014
```

<!-- signal: cmdb_id, 36574-36907.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 36574-36907.000001 s.
```

<!-- signal: duration, 36574-36907.000001 s, 262144 values -->
![duration](../103/signal-201-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 36574-36907.000001 s.
```

<!-- signal: parent_id, 36574-36907.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 36574-36907.000001 s.
```

<!-- signal: span_id, 36574-36907.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 36574-36907.000001 s.
```

<!-- signal: trace_id, 36574-36907.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 36574-36907.000001 s.
```

```text
        Source: part 00015
```

<!-- signal: cmdb_id, 36907-37267.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 36907-37267.000001 s.
```

<!-- signal: duration, 36907-37267.000001 s, 262144 values -->
![duration](../103/signal-206-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 36907-37267.000001 s.
```

<!-- signal: parent_id, 36907-37267.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 36907-37267.000001 s.
```

<!-- signal: span_id, 36907-37267.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 36907-37267.000001 s.
```

<!-- signal: trace_id, 36907-37267.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 36907-37267.000001 s.
```

```text
        Source: part 00016
```

<!-- signal: cmdb_id, 37267-37619.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 37267-37619.000001 s.
```

<!-- signal: duration, 37267-37619.000001 s, 262144 values -->
![duration](../103/signal-211-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 37267-37619.000001 s.
```

<!-- signal: parent_id, 37267-37619.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 37267-37619.000001 s.
```

<!-- signal: span_id, 37267-37619.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 37267-37619.000001 s.
```

<!-- signal: trace_id, 37267-37619.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 37267-37619.000001 s.
```

```text
        Source: part 00017
```

<!-- signal: cmdb_id, 37619-37967.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 37619-37967.000001 s.
```

<!-- signal: duration, 37619-37967.000001 s, 262144 values -->
![duration](../103/signal-216-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 37619-37967.000001 s.
```

<!-- signal: parent_id, 37619-37967.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 37619-37967.000001 s.
```

<!-- signal: span_id, 37619-37967.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 37619-37967.000001 s.
```

<!-- signal: trace_id, 37619-37967.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 37619-37967.000001 s.
```

```text
        Source: part 00018
```

<!-- signal: cmdb_id, 37967-38351.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 37967-38351.000001 s.
```

<!-- signal: duration, 37967-38351.000001 s, 262144 values -->
![duration](../103/signal-221-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 37967-38351.000001 s.
```

<!-- signal: parent_id, 37967-38351.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 37967-38351.000001 s.
```

<!-- signal: span_id, 37967-38351.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 37967-38351.000001 s.
```

<!-- signal: trace_id, 37967-38351.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 37967-38351.000001 s.
```

```text
        Source: part 00019
```

<!-- signal: cmdb_id, 38351-38705.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 38351-38705.000001 s.
```

<!-- signal: duration, 38351-38705.000001 s, 262144 values -->
![duration](../103/signal-226-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 38351-38705.000001 s.
```

<!-- signal: parent_id, 38351-38705.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 38351-38705.000001 s.
```

<!-- signal: span_id, 38351-38705.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 38351-38705.000001 s.
```

<!-- signal: trace_id, 38351-38705.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 38351-38705.000001 s.
```

```text
        Source: part 00020
```

<!-- signal: cmdb_id, 38705-39078.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 38705-39078.000001 s.
```

<!-- signal: duration, 38705-39078.000001 s, 262144 values -->
![duration](../103/signal-231-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 38705-39078.000001 s.
```

<!-- signal: parent_id, 38705-39078.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 38705-39078.000001 s.
```

<!-- signal: span_id, 38705-39078.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 38705-39078.000001 s.
```

<!-- signal: trace_id, 38705-39078.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 38705-39078.000001 s.
```

```text
        Source: part 00021
```

<!-- signal: cmdb_id, 39078-39477.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 39078-39477.000001 s.
```

<!-- signal: duration, 39078-39477.000001 s, 262144 values -->
![duration](../103/signal-236-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 39078-39477.000001 s.
```

<!-- signal: parent_id, 39078-39477.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 39078-39477.000001 s.
```

<!-- signal: span_id, 39078-39477.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 39078-39477.000001 s.
```

<!-- signal: trace_id, 39078-39477.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 39078-39477.000001 s.
```

```text
        Source: part 00022
```

<!-- signal: cmdb_id, 39477-39892.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 39477-39892.000001 s.
```

<!-- signal: duration, 39477-39892.000001 s, 262144 values -->
![duration](../103/signal-241-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 39477-39892.000001 s.
```

<!-- signal: parent_id, 39477-39892.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 39477-39892.000001 s.
```

<!-- signal: span_id, 39477-39892.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 39477-39892.000001 s.
```

<!-- signal: trace_id, 39477-39892.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 39477-39892.000001 s.
```

```text
        Source: part 00023
```

<!-- signal: cmdb_id, 39892-40259.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 39892-40259.000001 s.
```

<!-- signal: duration, 39892-40259.000001 s, 262144 values -->
![duration](../103/signal-246-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 39892-40259.000001 s.
```

<!-- signal: parent_id, 39892-40259.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 39892-40259.000001 s.
```

<!-- signal: span_id, 39892-40259.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 39892-40259.000001 s.
```

<!-- signal: trace_id, 39892-40259.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 39892-40259.000001 s.
```

```text
        Source: part 00024
```

<!-- signal: cmdb_id, 40259-40634.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 40259-40634.000001 s.
```

<!-- signal: duration, 40259-40634.000001 s, 262144 values -->
![duration](../103/signal-251-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 40259-40634.000001 s.
```

<!-- signal: parent_id, 40259-40634.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 40259-40634.000001 s.
```

<!-- signal: span_id, 40259-40634.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 40259-40634.000001 s.
```

<!-- signal: trace_id, 40259-40634.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 40259-40634.000001 s.
```

```text
        Source: part 00025
```

<!-- signal: cmdb_id, 40634-41041.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 40634-41041.000001 s.
```

<!-- signal: duration, 40634-41041.000001 s, 262144 values -->
![duration](../103/signal-256-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 40634-41041.000001 s.
```

<!-- signal: parent_id, 40634-41041.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 40634-41041.000001 s.
```

<!-- signal: span_id, 40634-41041.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 40634-41041.000001 s.
```

<!-- signal: trace_id, 40634-41041.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 40634-41041.000001 s.
```

```text
        Source: part 00026
```

<!-- signal: cmdb_id, 41041-41450.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 41041-41450.000001 s.
```

<!-- signal: duration, 41041-41450.000001 s, 262144 values -->
![duration](../103/signal-261-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 41041-41450.000001 s.
```

<!-- signal: parent_id, 41041-41450.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 41041-41450.000001 s.
```

<!-- signal: span_id, 41041-41450.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 41041-41450.000001 s.
```

<!-- signal: trace_id, 41041-41450.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 41041-41450.000001 s.
```

```text
        Source: part 00027
```

<!-- signal: cmdb_id, 41450-41884.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 41450-41884.000001 s.
```

<!-- signal: duration, 41450-41884.000001 s, 262144 values -->
![duration](../103/signal-266-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 41450-41884.000001 s.
```

<!-- signal: parent_id, 41450-41884.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 41450-41884.000001 s.
```

<!-- signal: span_id, 41450-41884.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 41450-41884.000001 s.
```

<!-- signal: trace_id, 41450-41884.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 41450-41884.000001 s.
```

```text
        Source: part 00028
```

<!-- signal: cmdb_id, 41884-42304.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 41884-42304.000001 s.
```

<!-- signal: duration, 41884-42304.000001 s, 262144 values -->
![duration](../103/signal-271-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 41884-42304.000001 s.
```

<!-- signal: parent_id, 41884-42304.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 41884-42304.000001 s.
```

<!-- signal: span_id, 41884-42304.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 41884-42304.000001 s.
```

<!-- signal: trace_id, 41884-42304.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 41884-42304.000001 s.
```

```text
        Source: part 00029
```

<!-- signal: cmdb_id, 42304-42775.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 42304-42775.000001 s.
```

<!-- signal: duration, 42304-42775.000001 s, 262144 values -->
![duration](../103/signal-276-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 42304-42775.000001 s.
```

<!-- signal: parent_id, 42304-42775.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 42304-42775.000001 s.
```

<!-- signal: span_id, 42304-42775.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 42304-42775.000001 s.
```

<!-- signal: trace_id, 42304-42775.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 42304-42775.000001 s.
```

```text
        Source: part 00030
```

<!-- signal: cmdb_id, 42775-43277.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 42775-43277.000001 s.
```

<!-- signal: duration, 42775-43277.000001 s, 262144 values -->
![duration](../103/signal-281-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 42775-43277.000001 s.
```

<!-- signal: parent_id, 42775-43277.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 42775-43277.000001 s.
```

<!-- signal: span_id, 42775-43277.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 42775-43277.000001 s.
```

<!-- signal: trace_id, 42775-43277.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 42775-43277.000001 s.
```

```text
        Source: part 00031
```

<!-- signal: cmdb_id, 43277-43791.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 43277-43791.000001 s.
```

<!-- signal: duration, 43277-43791.000001 s, 262144 values -->
![duration](../103/signal-286-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 43277-43791.000001 s.
```

<!-- signal: parent_id, 43277-43791.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 43277-43791.000001 s.
```

<!-- signal: span_id, 43277-43791.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 43277-43791.000001 s.
```

<!-- signal: trace_id, 43277-43791.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 43277-43791.000001 s.
```

```text
        Source: part 00032
```

<!-- signal: cmdb_id, 43791-44304.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 43791-44304.000001 s.
```

<!-- signal: duration, 43791-44304.000001 s, 262144 values -->
![duration](../103/signal-291-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 43791-44304.000001 s.
```

<!-- signal: parent_id, 43791-44304.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 43791-44304.000001 s.
```

<!-- signal: span_id, 43791-44304.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 43791-44304.000001 s.
```

<!-- signal: trace_id, 43791-44304.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 43791-44304.000001 s.
```

```text
        Source: part 00033
```

<!-- signal: cmdb_id, 44304-44873.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 44304-44873.000001 s.
```

<!-- signal: duration, 44304-44873.000001 s, 262144 values -->
![duration](../103/signal-296-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 44304-44873.000001 s.
```

<!-- signal: parent_id, 44304-44873.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 44304-44873.000001 s.
```

<!-- signal: span_id, 44304-44873.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 44304-44873.000001 s.
```

<!-- signal: trace_id, 44304-44873.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 44304-44873.000001 s.
```

```text
        Source: part 00034
```

<!-- signal: cmdb_id, 44873-45455.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 44873-45455.000001 s.
```

<!-- signal: duration, 44873-45455.000001 s, 262144 values -->
![duration](../103/signal-301-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 44873-45455.000001 s.
```

<!-- signal: parent_id, 44873-45455.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 44873-45455.000001 s.
```

<!-- signal: span_id, 44873-45455.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 44873-45455.000001 s.
```

<!-- signal: trace_id, 44873-45455.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 44873-45455.000001 s.
```

```text
        Source: part 00035
```

<!-- signal: cmdb_id, 45455-46057.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 45455-46057.000001 s.
```

<!-- signal: duration, 45455-46057.000001 s, 262144 values -->
![duration](../103/signal-306-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 45455-46057.000001 s.
```

<!-- signal: parent_id, 45455-46057.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 45455-46057.000001 s.
```

<!-- signal: span_id, 45455-46057.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 45455-46057.000001 s.
```

<!-- signal: trace_id, 45455-46057.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 45455-46057.000001 s.
```

```text
        Source: part 00036
```

<!-- signal: cmdb_id, 46057-46637.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 46057-46637.000001 s.
```

<!-- signal: duration, 46057-46637.000001 s, 262144 values -->
![duration](../103/signal-311-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 46057-46637.000001 s.
```

<!-- signal: parent_id, 46057-46637.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 46057-46637.000001 s.
```

<!-- signal: span_id, 46057-46637.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 46057-46637.000001 s.
```

<!-- signal: trace_id, 46057-46637.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 46057-46637.000001 s.
```

```text
        Source: part 00037
```

<!-- signal: cmdb_id, 46637-47193.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 46637-47193.000001 s.
```

<!-- signal: duration, 46637-47193.000001 s, 262144 values -->
![duration](../103/signal-316-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 46637-47193.000001 s.
```

<!-- signal: parent_id, 46637-47193.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 46637-47193.000001 s.
```

<!-- signal: span_id, 46637-47193.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 46637-47193.000001 s.
```

<!-- signal: trace_id, 46637-47193.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 46637-47193.000001 s.
```

```text
        Source: part 00038
```

<!-- signal: cmdb_id, 47193-47790.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 47193-47790.000001 s.
```

<!-- signal: duration, 47193-47790.000001 s, 262144 values -->
![duration](../103/signal-321-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 47193-47790.000001 s.
```

<!-- signal: parent_id, 47193-47790.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 47193-47790.000001 s.
```

<!-- signal: span_id, 47193-47790.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 47193-47790.000001 s.
```

<!-- signal: trace_id, 47193-47790.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 47193-47790.000001 s.
```

```text
        Source: part 00039
```

<!-- signal: cmdb_id, 47790-48360.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 47790-48360.000001 s.
```

<!-- signal: duration, 47790-48360.000001 s, 262144 values -->
![duration](../103/signal-326-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 47790-48360.000001 s.
```

<!-- signal: parent_id, 47790-48360.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 47790-48360.000001 s.
```

<!-- signal: span_id, 47790-48360.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 47790-48360.000001 s.
```

<!-- signal: trace_id, 47790-48360.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 47790-48360.000001 s.
```

```text
        Source: part 00040
```

<!-- signal: cmdb_id, 48360-48931.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 48360-48931.000001 s.
```

<!-- signal: duration, 48360-48931.000001 s, 262144 values -->
![duration](../103/signal-331-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 48360-48931.000001 s.
```

<!-- signal: parent_id, 48360-48931.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 48360-48931.000001 s.
```

<!-- signal: span_id, 48360-48931.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 48360-48931.000001 s.
```

<!-- signal: trace_id, 48360-48931.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 48360-48931.000001 s.
```

```text
        Source: part 00041
```

<!-- signal: cmdb_id, 48931-49494.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 48931-49494.000001 s.
```

<!-- signal: duration, 48931-49494.000001 s, 262144 values -->
![duration](../103/signal-336-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 48931-49494.000001 s.
```

<!-- signal: parent_id, 48931-49494.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 48931-49494.000001 s.
```

<!-- signal: span_id, 48931-49494.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 48931-49494.000001 s.
```

<!-- signal: trace_id, 48931-49494.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 48931-49494.000001 s.
```

```text
        Source: part 00042
```

<!-- signal: cmdb_id, 49494-50025.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 49494-50025.000001 s.
```

<!-- signal: duration, 49494-50025.000001 s, 262144 values -->
![duration](../103/signal-341-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 49494-50025.000001 s.
```

<!-- signal: parent_id, 49494-50025.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 49494-50025.000001 s.
```

<!-- signal: span_id, 49494-50025.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 49494-50025.000001 s.
```

<!-- signal: trace_id, 49494-50025.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 49494-50025.000001 s.
```

```text
        Source: part 00043
```

<!-- signal: cmdb_id, 50025-50500.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 50025-50500.000001 s.
```

<!-- signal: duration, 50025-50500.000001 s, 262144 values -->
![duration](../103/signal-346-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 50025-50500.000001 s.
```

<!-- signal: parent_id, 50025-50500.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 50025-50500.000001 s.
```

<!-- signal: span_id, 50025-50500.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 50025-50500.000001 s.
```

<!-- signal: trace_id, 50025-50500.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 50025-50500.000001 s.
```

```text
        Source: part 00044
```

<!-- signal: cmdb_id, 50500-50984.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 50500-50984.000001 s.
```

<!-- signal: duration, 50500-50984.000001 s, 262144 values -->
![duration](../103/signal-351-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 50500-50984.000001 s.
```

<!-- signal: parent_id, 50500-50984.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 50500-50984.000001 s.
```

<!-- signal: span_id, 50500-50984.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 50500-50984.000001 s.
```

<!-- signal: trace_id, 50500-50984.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 50500-50984.000001 s.
```

```text
        Source: part 00045
```

<!-- signal: cmdb_id, 50984-51453.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 50984-51453.000001 s.
```

<!-- signal: duration, 50984-51453.000001 s, 262144 values -->
![duration](../103/signal-356-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 50984-51453.000001 s.
```

<!-- signal: parent_id, 50984-51453.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 50984-51453.000001 s.
```

<!-- signal: span_id, 50984-51453.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 50984-51453.000001 s.
```

<!-- signal: trace_id, 50984-51453.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 50984-51453.000001 s.
```

```text
        Source: part 00046
```

<!-- signal: cmdb_id, 51453-51880.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 51453-51880.000001 s.
```

<!-- signal: duration, 51453-51880.000001 s, 262144 values -->
![duration](../103/signal-361-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 51453-51880.000001 s.
```

<!-- signal: parent_id, 51453-51880.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 51453-51880.000001 s.
```

<!-- signal: span_id, 51453-51880.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 51453-51880.000001 s.
```

<!-- signal: trace_id, 51453-51880.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 51453-51880.000001 s.
```

```text
        Source: part 00047
```

<!-- signal: cmdb_id, 51880-52306.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 51880-52306.000001 s.
```

<!-- signal: duration, 51880-52306.000001 s, 262144 values -->
![duration](../103/signal-366-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 51880-52306.000001 s.
```

<!-- signal: parent_id, 51880-52306.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 51880-52306.000001 s.
```

<!-- signal: span_id, 51880-52306.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 51880-52306.000001 s.
```

<!-- signal: trace_id, 51880-52306.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 51880-52306.000001 s.
```

```text
        Source: part 00048
```

<!-- signal: cmdb_id, 52306-52689.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 52306-52689.000001 s.
```

<!-- signal: duration, 52306-52689.000001 s, 262144 values -->
![duration](../103/signal-371-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 52306-52689.000001 s.
```

<!-- signal: parent_id, 52306-52689.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 52306-52689.000001 s.
```

<!-- signal: span_id, 52306-52689.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 52306-52689.000001 s.
```

<!-- signal: trace_id, 52306-52689.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 52306-52689.000001 s.
```

```text
        Source: part 00049
```

<!-- signal: cmdb_id, 52689-53096.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 52689-53096.000001 s.
```

<!-- signal: duration, 52689-53096.000001 s, 262144 values -->
![duration](../103/signal-376-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 52689-53096.000001 s.
```

<!-- signal: parent_id, 52689-53096.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 52689-53096.000001 s.
```

<!-- signal: span_id, 52689-53096.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 52689-53096.000001 s.
```

<!-- signal: trace_id, 52689-53096.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 52689-53096.000001 s.
```

```text
        Source: part 00050
```

<!-- signal: cmdb_id, 53096-53510.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 53096-53510.000001 s.
```

<!-- signal: duration, 53096-53510.000001 s, 262144 values -->
![duration](../103/signal-381-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 53096-53510.000001 s.
```

<!-- signal: parent_id, 53096-53510.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 53096-53510.000001 s.
```

<!-- signal: span_id, 53096-53510.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 53096-53510.000001 s.
```

<!-- signal: trace_id, 53096-53510.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 53096-53510.000001 s.
```

```text
        Source: part 00051
```

<!-- signal: cmdb_id, 53510-53932.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 53510-53932.000001 s.
```

<!-- signal: duration, 53510-53932.000001 s, 262144 values -->
![duration](../103/signal-386-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 53510-53932.000001 s.
```

<!-- signal: parent_id, 53510-53932.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 53510-53932.000001 s.
```

<!-- signal: span_id, 53510-53932.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 53510-53932.000001 s.
```

<!-- signal: trace_id, 53510-53932.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 53510-53932.000001 s.
```

```text
        Source: part 00052
```

<!-- signal: cmdb_id, 53932-54334.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 53932-54334.000001 s.
```

<!-- signal: duration, 53932-54334.000001 s, 262144 values -->
![duration](../103/signal-391-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 53932-54334.000001 s.
```

<!-- signal: parent_id, 53932-54334.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 53932-54334.000001 s.
```

<!-- signal: span_id, 53932-54334.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 53932-54334.000001 s.
```

<!-- signal: trace_id, 53932-54334.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 53932-54334.000001 s.
```

```text
        Source: part 00053
```

<!-- signal: cmdb_id, 54334-54739.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 54334-54739.000001 s.
```

<!-- signal: duration, 54334-54739.000001 s, 262144 values -->
![duration](../103/signal-396-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 54334-54739.000001 s.
```

<!-- signal: parent_id, 54334-54739.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 54334-54739.000001 s.
```

<!-- signal: span_id, 54334-54739.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 54334-54739.000001 s.
```

<!-- signal: trace_id, 54334-54739.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 54334-54739.000001 s.
```

```text
        Source: part 00054
```

<!-- signal: cmdb_id, 54739-55172.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 54739-55172.000001 s.
```

<!-- signal: duration, 54739-55172.000001 s, 262144 values -->
![duration](../103/signal-401-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 54739-55172.000001 s.
```

<!-- signal: parent_id, 54739-55172.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 54739-55172.000001 s.
```

<!-- signal: span_id, 54739-55172.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 54739-55172.000001 s.
```

<!-- signal: trace_id, 54739-55172.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 54739-55172.000001 s.
```

```text
        Source: part 00055
```

<!-- signal: cmdb_id, 55172-55556.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 55172-55556.000001 s.
```

<!-- signal: duration, 55172-55556.000001 s, 262144 values -->
![duration](../103/signal-406-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 55172-55556.000001 s.
```

<!-- signal: parent_id, 55172-55556.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 55172-55556.000001 s.
```

<!-- signal: span_id, 55172-55556.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 55172-55556.000001 s.
```

<!-- signal: trace_id, 55172-55556.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 55172-55556.000001 s.
```

```text
        Source: part 00056
```

<!-- signal: cmdb_id, 55556-55939.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 55556-55939.000001 s.
```

<!-- signal: duration, 55556-55939.000001 s, 262144 values -->
![duration](../103/signal-411-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 55556-55939.000001 s.
```

<!-- signal: parent_id, 55556-55939.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 55556-55939.000001 s.
```

<!-- signal: span_id, 55556-55939.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 55556-55939.000001 s.
```

<!-- signal: trace_id, 55556-55939.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 55556-55939.000001 s.
```

```text
        Source: part 00057
```

<!-- signal: cmdb_id, 55939-56305.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 55939-56305.000001 s.
```

<!-- signal: duration, 55939-56305.000001 s, 262144 values -->
![duration](../103/signal-416-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 55939-56305.000001 s.
```

<!-- signal: parent_id, 55939-56305.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 55939-56305.000001 s.
```

<!-- signal: span_id, 55939-56305.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 55939-56305.000001 s.
```

<!-- signal: trace_id, 55939-56305.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 55939-56305.000001 s.
```

```text
        Source: part 00058
```

<!-- signal: cmdb_id, 56305-56716.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 56305-56716.000001 s.
```

<!-- signal: duration, 56305-56716.000001 s, 262144 values -->
![duration](../103/signal-421-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 56305-56716.000001 s.
```

<!-- signal: parent_id, 56305-56716.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 56305-56716.000001 s.
```

<!-- signal: span_id, 56305-56716.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 56305-56716.000001 s.
```

<!-- signal: trace_id, 56305-56716.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 56305-56716.000001 s.
```

```text
        Source: part 00059
```

<!-- signal: cmdb_id, 56716-57162.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 56716-57162.000001 s.
```

<!-- signal: duration, 56716-57162.000001 s, 262144 values -->
![duration](../103/signal-426-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 56716-57162.000001 s.
```

<!-- signal: parent_id, 56716-57162.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 56716-57162.000001 s.
```

<!-- signal: span_id, 56716-57162.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 56716-57162.000001 s.
```

<!-- signal: trace_id, 56716-57162.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 56716-57162.000001 s.
```

```text
        Source: part 00060
```

<!-- signal: cmdb_id, 57162-57617.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 57162-57617.000001 s.
```

<!-- signal: duration, 57162-57617.000001 s, 262144 values -->
![duration](../103/signal-431-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 57162-57617.000001 s.
```

<!-- signal: parent_id, 57162-57617.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 57162-57617.000001 s.
```

<!-- signal: span_id, 57162-57617.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 57162-57617.000001 s.
```

<!-- signal: trace_id, 57162-57617.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 57162-57617.000001 s.
```

```text
        Source: part 00061
```

<!-- signal: cmdb_id, 57617-58065.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 57617-58065.000001 s.
```

<!-- signal: duration, 57617-58065.000001 s, 262144 values -->
![duration](../103/signal-436-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 57617-58065.000001 s.
```

<!-- signal: parent_id, 57617-58065.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 57617-58065.000001 s.
```

<!-- signal: span_id, 57617-58065.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 57617-58065.000001 s.
```

<!-- signal: trace_id, 57617-58065.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 57617-58065.000001 s.
```

```text
        Source: part 00062
```

<!-- signal: cmdb_id, 58065-58539.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 58065-58539.000001 s.
```

<!-- signal: duration, 58065-58539.000001 s, 262144 values -->
![duration](../103/signal-441-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 58065-58539.000001 s.
```

<!-- signal: parent_id, 58065-58539.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 58065-58539.000001 s.
```

<!-- signal: span_id, 58065-58539.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 58065-58539.000001 s.
```

<!-- signal: trace_id, 58065-58539.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 58065-58539.000001 s.
```

```text
        Source: part 00063
```

<!-- signal: cmdb_id, 58539-59010.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 58539-59010.000001 s.
```

<!-- signal: duration, 58539-59010.000001 s, 262144 values -->
![duration](../103/signal-446-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 58539-59010.000001 s.
```

<!-- signal: parent_id, 58539-59010.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 58539-59010.000001 s.
```

<!-- signal: span_id, 58539-59010.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 58539-59010.000001 s.
```

<!-- signal: trace_id, 58539-59010.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 58539-59010.000001 s.
```

```text
        Source: part 00064
```

<!-- signal: cmdb_id, 59010-59542.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 59010-59542.000001 s.
```

<!-- signal: duration, 59010-59542.000001 s, 262144 values -->
![duration](../103/signal-451-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 59010-59542.000001 s.
```

<!-- signal: parent_id, 59010-59542.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 59010-59542.000001 s.
```

<!-- signal: span_id, 59010-59542.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 59010-59542.000001 s.
```

<!-- signal: trace_id, 59010-59542.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 59010-59542.000001 s.
```

```text
        Source: part 00065
```

<!-- signal: cmdb_id, 59542-60011.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 59542-60011.000001 s.
```

<!-- signal: duration, 59542-60011.000001 s, 262144 values -->
![duration](../103/signal-456-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 59542-60011.000001 s.
```

<!-- signal: parent_id, 59542-60011.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 59542-60011.000001 s.
```

<!-- signal: span_id, 59542-60011.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 59542-60011.000001 s.
```

<!-- signal: trace_id, 59542-60011.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 59542-60011.000001 s.
```

```text
        Source: part 00066
```

<!-- signal: cmdb_id, 60011-60494.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 60011-60494.000001 s.
```

<!-- signal: duration, 60011-60494.000001 s, 262144 values -->
![duration](../103/signal-461-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 60011-60494.000001 s.
```

<!-- signal: parent_id, 60011-60494.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 60011-60494.000001 s.
```

<!-- signal: span_id, 60011-60494.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 60011-60494.000001 s.
```

<!-- signal: trace_id, 60011-60494.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 60011-60494.000001 s.
```

```text
        Source: part 00067
```

<!-- signal: cmdb_id, 60494-60952.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 60494-60952.000001 s.
```

<!-- signal: duration, 60494-60952.000001 s, 262144 values -->
![duration](../103/signal-466-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 60494-60952.000001 s.
```

<!-- signal: parent_id, 60494-60952.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 60494-60952.000001 s.
```

<!-- signal: span_id, 60494-60952.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 60494-60952.000001 s.
```

<!-- signal: trace_id, 60494-60952.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 60494-60952.000001 s.
```

```text
        Source: part 00068
```

<!-- signal: cmdb_id, 60952-61401.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 60952-61401.000001 s.
```

<!-- signal: duration, 60952-61401.000001 s, 262144 values -->
![duration](../103/signal-471-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 60952-61401.000001 s.
```

<!-- signal: parent_id, 60952-61401.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 60952-61401.000001 s.
```

<!-- signal: span_id, 60952-61401.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 60952-61401.000001 s.
```

<!-- signal: trace_id, 60952-61401.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 60952-61401.000001 s.
```

```text
        Source: part 00069
```

<!-- signal: cmdb_id, 61401-61827.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 61401-61827.000001 s.
```

<!-- signal: duration, 61401-61827.000001 s, 262144 values -->
![duration](../103/signal-476-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 61401-61827.000001 s.
```

<!-- signal: parent_id, 61401-61827.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 61401-61827.000001 s.
```

<!-- signal: span_id, 61401-61827.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 61401-61827.000001 s.
```

<!-- signal: trace_id, 61401-61827.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 61401-61827.000001 s.
```

```text
        Source: part 00070
```

<!-- signal: cmdb_id, 61827-62364.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 61827-62364.000001 s.
```

<!-- signal: duration, 61827-62364.000001 s, 262144 values -->
![duration](../103/signal-481-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 61827-62364.000001 s.
```

<!-- signal: parent_id, 61827-62364.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 61827-62364.000001 s.
```

<!-- signal: span_id, 61827-62364.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 61827-62364.000001 s.
```

<!-- signal: trace_id, 61827-62364.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 61827-62364.000001 s.
```

```text
        Source: part 00071
```

<!-- signal: cmdb_id, 62364-62875.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 62364-62875.000001 s.
```

<!-- signal: duration, 62364-62875.000001 s, 262144 values -->
![duration](../103/signal-486-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 62364-62875.000001 s.
```

<!-- signal: parent_id, 62364-62875.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 62364-62875.000001 s.
```

<!-- signal: span_id, 62364-62875.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 62364-62875.000001 s.
```

<!-- signal: trace_id, 62364-62875.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 62364-62875.000001 s.
```

```text
        Source: part 00072
```

<!-- signal: cmdb_id, 62875-63415.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 62875-63415.000001 s.
```

<!-- signal: duration, 62875-63415.000001 s, 262144 values -->
![duration](../103/signal-491-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 62875-63415.000001 s.
```

<!-- signal: parent_id, 62875-63415.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 62875-63415.000001 s.
```

<!-- signal: span_id, 62875-63415.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 62875-63415.000001 s.
```

<!-- signal: trace_id, 62875-63415.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 62875-63415.000001 s.
```

```text
        Source: part 00073
```

<!-- signal: cmdb_id, 63415-64113.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 63415-64113.000001 s.
```

<!-- signal: duration, 63415-64113.000001 s, 262144 values -->
![duration](../103/signal-496-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 63415-64113.000001 s.
```

<!-- signal: parent_id, 63415-64113.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 63415-64113.000001 s.
```

<!-- signal: span_id, 63415-64113.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 63415-64113.000001 s.
```

<!-- signal: trace_id, 63415-64113.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 63415-64113.000001 s.
```

```text
        Source: part 00074
```

<!-- signal: cmdb_id, 64113-64791.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 64113-64791.000001 s.
```

<!-- signal: duration, 64113-64791.000001 s, 262144 values -->
![duration](../103/signal-501-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 64113-64791.000001 s.
```

<!-- signal: parent_id, 64113-64791.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 64113-64791.000001 s.
```

<!-- signal: span_id, 64113-64791.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 64113-64791.000001 s.
```

<!-- signal: trace_id, 64113-64791.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 64113-64791.000001 s.
```

```text
        Source: part 00075
```

<!-- signal: cmdb_id, 64791-65495.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 64791-65495.000001 s.
```

<!-- signal: duration, 64791-65495.000001 s, 262144 values -->
![duration](../103/signal-506-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 64791-65495.000001 s.
```

<!-- signal: parent_id, 64791-65495.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 64791-65495.000001 s.
```

<!-- signal: span_id, 64791-65495.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 64791-65495.000001 s.
```

<!-- signal: trace_id, 64791-65495.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 64791-65495.000001 s.
```

```text
        Source: part 00076
```

<!-- signal: cmdb_id, 65495-66235.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 65495-66235.000001 s.
```

<!-- signal: duration, 65495-66235.000001 s, 262144 values -->
![duration](../103/signal-511-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 65495-66235.000001 s.
```

<!-- signal: parent_id, 65495-66235.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 65495-66235.000001 s.
```

<!-- signal: span_id, 65495-66235.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 65495-66235.000001 s.
```

<!-- signal: trace_id, 65495-66235.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 65495-66235.000001 s.
```

```text
        Source: part 00077
```

<!-- signal: cmdb_id, 66235-67098.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 66235-67098.000001 s.
```

<!-- signal: duration, 66235-67098.000001 s, 262144 values -->
![duration](../103/signal-516-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 66235-67098.000001 s.
```

<!-- signal: parent_id, 66235-67098.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 66235-67098.000001 s.
```

<!-- signal: span_id, 66235-67098.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 66235-67098.000001 s.
```

<!-- signal: trace_id, 66235-67098.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 66235-67098.000001 s.
```

```text
        Source: part 00078
```

<!-- signal: cmdb_id, 67098-67967.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 67098-67967.000001 s.
```

<!-- signal: duration, 67098-67967.000001 s, 262144 values -->
![duration](../103/signal-521-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 67098-67967.000001 s.
```

<!-- signal: parent_id, 67098-67967.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 67098-67967.000001 s.
```

<!-- signal: span_id, 67098-67967.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 67098-67967.000001 s.
```

<!-- signal: trace_id, 67098-67967.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 67098-67967.000001 s.
```

```text
        Source: part 00079
```

<!-- signal: cmdb_id, 67967-68870.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 67967-68870.000001 s.
```

<!-- signal: duration, 67967-68870.000001 s, 262144 values -->
![duration](../103/signal-526-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 67967-68870.000001 s.
```

<!-- signal: parent_id, 67967-68870.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 67967-68870.000001 s.
```

<!-- signal: span_id, 67967-68870.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 67967-68870.000001 s.
```

<!-- signal: trace_id, 67967-68870.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 67967-68870.000001 s.
```

```text
        Source: part 00080
```

<!-- signal: cmdb_id, 68870-69858.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 68870-69858.000001 s.
```

<!-- signal: duration, 68870-69858.000001 s, 262144 values -->
![duration](../103/signal-531-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 68870-69858.000001 s.
```

<!-- signal: parent_id, 68870-69858.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 68870-69858.000001 s.
```

<!-- signal: span_id, 68870-69858.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 68870-69858.000001 s.
```

<!-- signal: trace_id, 68870-69858.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 68870-69858.000001 s.
```

```text
        Source: part 00081
```

<!-- signal: cmdb_id, 69858-70763.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 69858-70763.000001 s.
```

<!-- signal: duration, 69858-70763.000001 s, 262144 values -->
![duration](../103/signal-536-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 69858-70763.000001 s.
```

<!-- signal: parent_id, 69858-70763.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 69858-70763.000001 s.
```

<!-- signal: span_id, 69858-70763.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 69858-70763.000001 s.
```

<!-- signal: trace_id, 69858-70763.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 69858-70763.000001 s.
```

```text
        Source: part 00082
```

<!-- signal: cmdb_id, 70763-71744.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 70763-71744.000001 s.
```

<!-- signal: duration, 70763-71744.000001 s, 262144 values -->
![duration](../103/signal-541-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 70763-71744.000001 s.
```

<!-- signal: parent_id, 70763-71744.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 70763-71744.000001 s.
```

<!-- signal: span_id, 70763-71744.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 70763-71744.000001 s.
```

<!-- signal: trace_id, 70763-71744.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 70763-71744.000001 s.
```

```text
        Source: part 00083
```

<!-- signal: cmdb_id, 71744-72701.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 71744-72701.000001 s.
```

<!-- signal: duration, 71744-72701.000001 s, 262144 values -->
![duration](../103/signal-546-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 71744-72701.000001 s.
```

<!-- signal: parent_id, 71744-72701.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 71744-72701.000001 s.
```

<!-- signal: span_id, 71744-72701.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 71744-72701.000001 s.
```

<!-- signal: trace_id, 71744-72701.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 71744-72701.000001 s.
```

```text
        Source: part 00084
```

<!-- signal: cmdb_id, 72701-73621.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 72701-73621.000001 s.
```

<!-- signal: duration, 72701-73621.000001 s, 262144 values -->
![duration](../103/signal-551-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 72701-73621.000001 s.
```

<!-- signal: parent_id, 72701-73621.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 72701-73621.000001 s.
```

<!-- signal: span_id, 72701-73621.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 72701-73621.000001 s.
```

<!-- signal: trace_id, 72701-73621.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 72701-73621.000001 s.
```

```text
        Source: part 00085
```

<!-- signal: cmdb_id, 73621-74532.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 73621-74532.000001 s.
```

<!-- signal: duration, 73621-74532.000001 s, 262144 values -->
![duration](../103/signal-556-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 73621-74532.000001 s.
```

<!-- signal: parent_id, 73621-74532.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 73621-74532.000001 s.
```

<!-- signal: span_id, 73621-74532.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 73621-74532.000001 s.
```

<!-- signal: trace_id, 73621-74532.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 73621-74532.000001 s.
```

```text
        Source: part 00086
```

<!-- signal: cmdb_id, 74532-75520.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 74532-75520.000001 s.
```

<!-- signal: duration, 74532-75520.000001 s, 262144 values -->
![duration](../103/signal-561-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 74532-75520.000001 s.
```

<!-- signal: parent_id, 74532-75520.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 74532-75520.000001 s.
```

<!-- signal: span_id, 74532-75520.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 74532-75520.000001 s.
```

<!-- signal: trace_id, 74532-75520.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 74532-75520.000001 s.
```

```text
        Source: part 00087
```

<!-- signal: cmdb_id, 75520-76720.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 75520-76720.000001 s.
```

<!-- signal: duration, 75520-76720.000001 s, 262144 values -->
![duration](../103/signal-566-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 75520-76720.000001 s.
```

<!-- signal: parent_id, 75520-76720.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 75520-76720.000001 s.
```

<!-- signal: span_id, 75520-76720.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 75520-76720.000001 s.
```

<!-- signal: trace_id, 75520-76720.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 75520-76720.000001 s.
```

```text
        Source: part 00088
```

<!-- signal: cmdb_id, 76720-77664.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 76720-77664.000001 s.
```

<!-- signal: duration, 76720-77664.000001 s, 262144 values -->
![duration](../103/signal-571-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 76720-77664.000001 s.
```

<!-- signal: parent_id, 76720-77664.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 76720-77664.000001 s.
```

<!-- signal: span_id, 76720-77664.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 76720-77664.000001 s.
```

<!-- signal: trace_id, 76720-77664.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 76720-77664.000001 s.
```

```text
        Source: part 00089
```

<!-- signal: cmdb_id, 77664-78753.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 77664-78753.000001 s.
```

<!-- signal: duration, 77664-78753.000001 s, 262144 values -->
![duration](../103/signal-576-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 77664-78753.000001 s.
```

<!-- signal: parent_id, 77664-78753.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 77664-78753.000001 s.
```

<!-- signal: span_id, 77664-78753.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 77664-78753.000001 s.
```

<!-- signal: trace_id, 77664-78753.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 77664-78753.000001 s.
```

```text
        Source: part 00090
```

<!-- signal: cmdb_id, 78753-80211.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 78753-80211.000001 s.
```

<!-- signal: duration, 78753-80211.000001 s, 262144 values -->
![duration](../103/signal-581-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 78753-80211.000001 s.
```

<!-- signal: parent_id, 78753-80211.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 78753-80211.000001 s.
```

<!-- signal: span_id, 78753-80211.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 78753-80211.000001 s.
```

<!-- signal: trace_id, 78753-80211.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 78753-80211.000001 s.
```

```text
        Source: part 00091
```

<!-- signal: cmdb_id, 80211-81987.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 80211-81987.000001 s.
```

<!-- signal: duration, 80211-81987.000001 s, 262144 values -->
![duration](../103/signal-586-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 80211-81987.000001 s.
```

<!-- signal: parent_id, 80211-81987.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 80211-81987.000001 s.
```

<!-- signal: span_id, 80211-81987.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 80211-81987.000001 s.
```

<!-- signal: trace_id, 80211-81987.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 80211-81987.000001 s.
```

```text
        Source: part 00092
```

<!-- signal: cmdb_id, 81987-84180.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 81987-84180.000001 s.
```

<!-- signal: duration, 81987-84180.000001 s, 262144 values -->
![duration](../103/signal-591-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 81987-84180.000001 s.
```

<!-- signal: parent_id, 81987-84180.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 81987-84180.000001 s.
```

<!-- signal: span_id, 81987-84180.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 81987-84180.000001 s.
```

<!-- signal: trace_id, 81987-84180.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 81987-84180.000001 s.
```

```text
        Source: part 00093
```

<!-- signal: cmdb_id, 84180-86459.000001 s, 236542 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 84180-86459.000001 s.
```

<!-- signal: duration, 84180-86459.000001 s, 236542 values -->
![duration](../103/signal-596-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 84180-86459.000001 s.
```

<!-- signal: parent_id, 84180-86459.000001 s, 236542 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 84180-86459.000001 s.
```

<!-- signal: span_id, 84180-86459.000001 s, 236542 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 84180-86459.000001 s.
```

<!-- signal: trace_id, 84180-86459.000001 s, 236542 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 84180-86459.000001 s.
```

```text
On March 23, 2021, between 18:30 and 19:00, the system experienced a single failure. The components affected and the reasons behind this failure are currently unknown. Your task is to identify the root cause component and the underlying reason for this failure.
```

## Target

```text
{"1":{"root cause component":"Tomcat03","root cause reason":"high CPU usage"}}
```
