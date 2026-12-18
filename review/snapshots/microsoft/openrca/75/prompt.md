# microsoft/openrca@1.0.0 · Task 75 · AnswerTask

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
  incident_window (Thirty-minute incident interval stated in the source question.) (79260-81060 s)
  Source: logs
    Source: log_service.csv
      Source: cmdb_id=Mysql01, log_name=error
        Source: part 00000
```

<!-- signal: log_id, 42969-86167.000001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 42969-86167.000001 s.
```

<!-- signal: value, 42969-86167.000001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 42969-86167.000001 s.
```

```text
      Source: cmdb_id=Mysql01, log_name=slow
        Source: part 00000
```

<!-- signal: log_id, 129-86167.000001 s, 3908 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 129-86167.000001 s.
```

<!-- signal: value, 129-86167.000001 s, 3908 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 129-86167.000001 s.
```

```text
      Source: cmdb_id=Mysql02, log_name=error
        Source: part 00000
```

<!-- signal: log_id, 68-67908.000001 s, 22 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 68-67908.000001 s.
```

<!-- signal: value, 68-67908.000001 s, 22 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 68-67908.000001 s.
```

```text
      Source: cmdb_id=Mysql02, log_name=slow
        Source: part 00000
```

<!-- signal: log_id, 82741-86178.000001 s, 2966 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 82741-86178.000001 s.
```

<!-- signal: value, 82741-86178.000001 s, 2966 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 82741-86178.000001 s.
```

```text
      Source: cmdb_id=Tomcat01, log_name=gc
        Source: part 00000
```

<!-- signal: log_id, 113-86098.000001 s, 597 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 113-86098.000001 s.
```

<!-- signal: value, 113-86098.000001 s, 597 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 113-86098.000001 s.
```

```text
      Source: cmdb_id=Tomcat01, log_name=localhost_access_log
        Source: part 00000
```

<!-- signal: log_id, 60-62809.000001 s, 248214 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 60-62809.000001 s.
```

<!-- signal: value, 60-62809.000001 s, 248214 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 60-62809.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 62809-64344.000001 s, 6433 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 62809-64344.000001 s.
```

<!-- signal: value, 62809-64344.000001 s, 6433 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 62809-64344.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 64344-86166.000001 s, 64590 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 64344-86166.000001 s.
```

<!-- signal: value, 64344-86166.000001 s, 64590 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 64344-86166.000001 s.
```

```text
      Source: cmdb_id=Tomcat02, log_name=gc
        Source: part 00000
```

<!-- signal: log_id, 187-86114.000001 s, 1333 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 187-86114.000001 s.
```

<!-- signal: value, 187-86114.000001 s, 1333 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 187-86114.000001 s.
```

```text
      Source: cmdb_id=Tomcat02, log_name=localhost_access_log
        Source: part 00000
```

<!-- signal: log_id, 60-55328.000001 s, 196221 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 60-55328.000001 s.
```

<!-- signal: value, 60-55328.000001 s, 196221 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 60-55328.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 55328-86170.000001 s, 125280 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 55328-86170.000001 s.
```

<!-- signal: value, 55328-86170.000001 s, 125280 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 55328-86170.000001 s.
```

```text
      Source: cmdb_id=Tomcat03, log_name=gc
        Source: part 00000
```

<!-- signal: log_id, 158-86116.000001 s, 595 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 158-86116.000001 s.
```

<!-- signal: value, 158-86116.000001 s, 595 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 158-86116.000001 s.
```

```text
      Source: cmdb_id=Tomcat03, log_name=localhost_access_log
        Source: part 00000
```

<!-- signal: log_id, 60-46518.000001 s, 136269 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 60-46518.000001 s.
```

<!-- signal: value, 60-46518.000001 s, 136269 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 60-46518.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 46518-86161.000001 s, 184274 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 46518-86161.000001 s.
```

<!-- signal: value, 46518-86161.000001 s, 184274 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 46518-86161.000001 s.
```

```text
      Source: cmdb_id=Tomcat04, log_name=gc
        Source: part 00000
```

<!-- signal: log_id, 179-86021.000001 s, 589 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 179-86021.000001 s.
```

<!-- signal: value, 179-86021.000001 s, 589 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 179-86021.000001 s.
```

```text
      Source: cmdb_id=Tomcat04, log_name=localhost_access_log
        Source: part 00000
```

<!-- signal: log_id, 60-38351.000001 s, 77281 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 60-38351.000001 s.
```

<!-- signal: value, 60-38351.000001 s, 77281 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 60-38351.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 38351-86175.000001 s, 244504 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 38351-86175.000001 s.
```

<!-- signal: value, 38351-86175.000001 s, 244504 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 38351-86175.000001 s.
```

```text
      Source: cmdb_id=apache01, log_name=apache_access_log
        Source: part 00000
```

<!-- signal: log_id, 60-24590.000001 s, 17640 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 60-24590.000001 s.
```

<!-- signal: value, 60-24590.000001 s, 17640 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 60-24590.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 24591-44584.000001 s, 232744 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 24591-44584.000001 s.
```

<!-- signal: value, 24591-44584.000001 s, 232744 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 24591-44584.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 44584-44585.000001 s, 14 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 44584-44585.000001 s.
```

<!-- signal: value, 44584-44585.000001 s, 14 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 44584-44585.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 44585-47057.000001 s, 29386 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 44585-47057.000001 s.
```

<!-- signal: value, 44585-47057.000001 s, 29386 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 44585-47057.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: log_id, 47057-62804.000001 s, 232489 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 47057-62804.000001 s.
```

<!-- signal: value, 47057-62804.000001 s, 232489 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 47057-62804.000001 s.
```

```text
        Source: part 00005
```

<!-- signal: log_id, 62804-66231.000001 s, 29655 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 62804-66231.000001 s.
```

<!-- signal: value, 62804-66231.000001 s, 29655 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 62804-66231.000001 s.
```

```text
        Source: part 00006
```

<!-- signal: log_id, 66231-86169.000001 s, 112654 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 66231-86169.000001 s.
```

<!-- signal: value, 66231-86169.000001 s, 112654 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 66231-86169.000001 s.
```

```text
      Source: cmdb_id=apache02, log_name=apache_access_log
        Source: part 00000
```

<!-- signal: log_id, 60-38132.000001 s, 149490 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 60-38132.000001 s.
```

<!-- signal: value, 60-38132.000001 s, 149490 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 60-38132.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 38132-54962.000001 s, 232689 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 38132-54962.000001 s.
```

<!-- signal: value, 38132-54962.000001 s, 232689 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 38132-54962.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 54963-57284.000001 s, 29455 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 54963-57284.000001 s.
```

<!-- signal: value, 54963-57284.000001 s, 29455 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 54963-57284.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 57284-86168.000001 s, 219241 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 57284-86168.000001 s.
```

<!-- signal: value, 57284-86168.000001 s, 219241 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 57284-86168.000001 s.
```

```text
  Source: metrics
    Source: metric_app.csv
      Source: tc=ServiceTest1
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1308 values -->
![cnt](../78/signal-57-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1308 values -->
![mrt](../78/signal-58-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1308 values -->
![rr](../78/signal-59-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1308 values -->
![sr](../78/signal-60-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
      Source: tc=ServiceTest10
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1257 values -->
![cnt](../78/signal-61-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1257 values -->
![mrt](../78/signal-62-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1257 values -->
![rr](../78/signal-63-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1257 values -->
![sr](../78/signal-64-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
      Source: tc=ServiceTest11
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1250 values -->
![cnt](../78/signal-65-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1250 values -->
![mrt](../78/signal-66-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1250 values -->
![rr](../78/signal-67-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1250 values -->
![sr](../78/signal-68-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
      Source: tc=ServiceTest2
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1256 values -->
![cnt](../78/signal-69-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1256 values -->
![mrt](../78/signal-70-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1256 values -->
![rr](../78/signal-71-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1256 values -->
![sr](../78/signal-72-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
      Source: tc=ServiceTest3
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1262 values -->
![cnt](../78/signal-73-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1262 values -->
![mrt](../78/signal-74-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1262 values -->
![rr](../78/signal-75-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1262 values -->
![sr](../78/signal-76-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
      Source: tc=ServiceTest4
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1264 values -->
![cnt](../78/signal-77-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1264 values -->
![mrt](../78/signal-78-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1264 values -->
![rr](../78/signal-79-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1264 values -->
![sr](../78/signal-80-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
      Source: tc=ServiceTest5
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1279 values -->
![cnt](../78/signal-81-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1279 values -->
![mrt](../78/signal-82-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1279 values -->
![rr](../78/signal-83-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1279 values -->
![sr](../78/signal-84-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
      Source: tc=ServiceTest6
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1265 values -->
![cnt](../78/signal-85-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1265 values -->
![mrt](../78/signal-86-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1265 values -->
![rr](../78/signal-87-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1265 values -->
![sr](../78/signal-88-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
      Source: tc=ServiceTest7
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1259 values -->
![cnt](../78/signal-89-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1259 values -->
![mrt](../78/signal-90-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1259 values -->
![rr](../78/signal-91-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1259 values -->
![sr](../78/signal-92-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
      Source: tc=ServiceTest8
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1270 values -->
![cnt](../78/signal-93-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1270 values -->
![mrt](../78/signal-94-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1270 values -->
![rr](../78/signal-95-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1270 values -->
![sr](../78/signal-96-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
      Source: tc=ServiceTest9
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1244 values -->
![cnt](../78/signal-97-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1244 values -->
![mrt](../78/signal-98-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1244 values -->
![rr](../78/signal-99-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1244 values -->
![sr](../78/signal-100-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
    Source: metric_container.csv
      Source: all rows
        Source: part 00000
```

<!-- signal: cmdb_id, 60-18300.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 60-18300.000001 s.
```

<!-- signal: kpi_name, 60-18300.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 60-18300.000001 s.
```

<!-- signal: value, 60-18300.000001 s, 262144 values -->
![value](../78/signal-103-value.svg)

```text
          Channel value: OpenRCA metric_container value, 60-18300.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: cmdb_id, 18300-36600.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 18300-36600.000001 s.
```

<!-- signal: kpi_name, 18300-36600.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 18300-36600.000001 s.
```

<!-- signal: value, 18300-36600.000001 s, 262144 values -->
![value](../78/signal-106-value.svg)

```text
          Channel value: OpenRCA metric_container value, 18300-36600.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: cmdb_id, 36600-54960.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 36600-54960.000001 s.
```

<!-- signal: kpi_name, 36600-54960.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 36600-54960.000001 s.
```

<!-- signal: value, 36600-54960.000001 s, 262144 values -->
![value](../78/signal-109-value.svg)

```text
          Channel value: OpenRCA metric_container value, 36600-54960.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: cmdb_id, 54960-73260.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 54960-73260.000001 s.
```

<!-- signal: kpi_name, 54960-73260.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 54960-73260.000001 s.
```

<!-- signal: value, 54960-73260.000001 s, 262144 values -->
![value](../78/signal-112-value.svg)

```text
          Channel value: OpenRCA metric_container value, 54960-73260.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: cmdb_id, 73260-86400.000001 s, 187838 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 73260-86400.000001 s.
```

<!-- signal: kpi_name, 73260-86400.000001 s, 187838 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 73260-86400.000001 s.
```

<!-- signal: value, 73260-86400.000001 s, 187838 values -->
![value](../78/signal-115-value.svg)

```text
          Channel value: OpenRCA metric_container value, 73260-86400.000001 s.
```

```text
  Source: traces
    Source: trace_span.csv
      Source: all rows
        Source: part 00000
```

<!-- signal: cmdb_id, 59.605-2010.732001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 59.605-2010.732001 s.
```

<!-- signal: duration, 59.605-2010.732001 s, 262144 values -->
![duration](../78/signal-117-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 59.605-2010.732001 s.
```

<!-- signal: parent_id, 59.605-2010.732001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 59.605-2010.732001 s.
```

<!-- signal: span_id, 59.605-2010.732001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 59.605-2010.732001 s.
```

<!-- signal: trace_id, 59.605-2010.732001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 59.605-2010.732001 s.
```

```text
        Source: part 00001
```

<!-- signal: cmdb_id, 2010.778-9811.125001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 2010.778-9811.125001 s.
```

<!-- signal: duration, 2010.778-9811.125001 s, 262144 values -->
![duration](../78/signal-122-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 2010.778-9811.125001 s.
```

<!-- signal: parent_id, 2010.778-9811.125001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 2010.778-9811.125001 s.
```

<!-- signal: span_id, 2010.778-9811.125001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 2010.778-9811.125001 s.
```

<!-- signal: trace_id, 2010.778-9811.125001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 2010.778-9811.125001 s.
```

```text
        Source: part 00002
```

<!-- signal: cmdb_id, 9811.127-26271.315001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 9811.127-26271.315001 s.
```

<!-- signal: duration, 9811.127-26271.315001 s, 262144 values -->
![duration](../78/signal-127-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 9811.127-26271.315001 s.
```

<!-- signal: parent_id, 9811.127-26271.315001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 9811.127-26271.315001 s.
```

<!-- signal: span_id, 9811.127-26271.315001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 9811.127-26271.315001 s.
```

<!-- signal: trace_id, 9811.127-26271.315001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 9811.127-26271.315001 s.
```

```text
        Source: part 00003
```

<!-- signal: cmdb_id, 26271.316-29124.238001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 26271.316-29124.238001 s.
```

<!-- signal: duration, 26271.316-29124.238001 s, 262144 values -->
![duration](../78/signal-132-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 26271.316-29124.238001 s.
```

<!-- signal: parent_id, 26271.316-29124.238001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 26271.316-29124.238001 s.
```

<!-- signal: span_id, 26271.316-29124.238001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 26271.316-29124.238001 s.
```

<!-- signal: trace_id, 26271.316-29124.238001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 26271.316-29124.238001 s.
```

```text
        Source: part 00004
```

<!-- signal: cmdb_id, 29124.239-30498.881001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 29124.239-30498.881001 s.
```

<!-- signal: duration, 29124.239-30498.881001 s, 262144 values -->
![duration](../78/signal-137-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 29124.239-30498.881001 s.
```

<!-- signal: parent_id, 29124.239-30498.881001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 29124.239-30498.881001 s.
```

<!-- signal: span_id, 29124.239-30498.881001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 29124.239-30498.881001 s.
```

<!-- signal: trace_id, 29124.239-30498.881001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 29124.239-30498.881001 s.
```

```text
        Source: part 00005
```

<!-- signal: cmdb_id, 30498.881-31530.868001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 30498.881-31530.868001 s.
```

<!-- signal: duration, 30498.881-31530.868001 s, 262144 values -->
![duration](../78/signal-142-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 30498.881-31530.868001 s.
```

<!-- signal: parent_id, 30498.881-31530.868001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 30498.881-31530.868001 s.
```

<!-- signal: span_id, 30498.881-31530.868001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 30498.881-31530.868001 s.
```

<!-- signal: trace_id, 30498.881-31530.868001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 30498.881-31530.868001 s.
```

```text
        Source: part 00006
```

<!-- signal: cmdb_id, 31530.868-32348.683001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 31530.868-32348.683001 s.
```

<!-- signal: duration, 31530.868-32348.683001 s, 262144 values -->
![duration](../78/signal-147-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 31530.868-32348.683001 s.
```

<!-- signal: parent_id, 31530.868-32348.683001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 31530.868-32348.683001 s.
```

<!-- signal: span_id, 31530.868-32348.683001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 31530.868-32348.683001 s.
```

<!-- signal: trace_id, 31530.868-32348.683001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 31530.868-32348.683001 s.
```

```text
        Source: part 00007
```

<!-- signal: cmdb_id, 32348.684-32861.550001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 32348.684-32861.550001 s.
```

<!-- signal: duration, 32348.684-32861.550001 s, 262144 values -->
![duration](../78/signal-152-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 32348.684-32861.550001 s.
```

<!-- signal: parent_id, 32348.684-32861.550001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 32348.684-32861.550001 s.
```

<!-- signal: span_id, 32348.684-32861.550001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 32348.684-32861.550001 s.
```

<!-- signal: trace_id, 32348.684-32861.550001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 32348.684-32861.550001 s.
```

```text
        Source: part 00008
```

<!-- signal: cmdb_id, 32861.55-33312.419001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 32861.55-33312.419001 s.
```

<!-- signal: duration, 32861.55-33312.419001 s, 262144 values -->
![duration](../78/signal-157-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 32861.55-33312.419001 s.
```

<!-- signal: parent_id, 32861.55-33312.419001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 32861.55-33312.419001 s.
```

<!-- signal: span_id, 32861.55-33312.419001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 32861.55-33312.419001 s.
```

<!-- signal: trace_id, 32861.55-33312.419001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 32861.55-33312.419001 s.
```

```text
        Source: part 00009
```

<!-- signal: cmdb_id, 33312.419-33793.762001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 33312.419-33793.762001 s.
```

<!-- signal: duration, 33312.419-33793.762001 s, 262144 values -->
![duration](../78/signal-162-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 33312.419-33793.762001 s.
```

<!-- signal: parent_id, 33312.419-33793.762001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 33312.419-33793.762001 s.
```

<!-- signal: span_id, 33312.419-33793.762001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 33312.419-33793.762001 s.
```

<!-- signal: trace_id, 33312.419-33793.762001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 33312.419-33793.762001 s.
```

```text
        Source: part 00010
```

<!-- signal: cmdb_id, 33793.762-34199.690001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 33793.762-34199.690001 s.
```

<!-- signal: duration, 33793.762-34199.690001 s, 262144 values -->
![duration](../78/signal-167-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 33793.762-34199.690001 s.
```

<!-- signal: parent_id, 33793.762-34199.690001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 33793.762-34199.690001 s.
```

<!-- signal: span_id, 33793.762-34199.690001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 33793.762-34199.690001 s.
```

<!-- signal: trace_id, 33793.762-34199.690001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 33793.762-34199.690001 s.
```

```text
        Source: part 00011
```

<!-- signal: cmdb_id, 34199.691-34617.247001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 34199.691-34617.247001 s.
```

<!-- signal: duration, 34199.691-34617.247001 s, 262144 values -->
![duration](../78/signal-172-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 34199.691-34617.247001 s.
```

<!-- signal: parent_id, 34199.691-34617.247001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 34199.691-34617.247001 s.
```

<!-- signal: span_id, 34199.691-34617.247001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 34199.691-34617.247001 s.
```

<!-- signal: trace_id, 34199.691-34617.247001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 34199.691-34617.247001 s.
```

```text
        Source: part 00012
```

<!-- signal: cmdb_id, 34617.248-34990.805001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 34617.248-34990.805001 s.
```

<!-- signal: duration, 34617.248-34990.805001 s, 262144 values -->
![duration](../78/signal-177-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 34617.248-34990.805001 s.
```

<!-- signal: parent_id, 34617.248-34990.805001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 34617.248-34990.805001 s.
```

<!-- signal: span_id, 34617.248-34990.805001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 34617.248-34990.805001 s.
```

<!-- signal: trace_id, 34617.248-34990.805001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 34617.248-34990.805001 s.
```

```text
        Source: part 00013
```

<!-- signal: cmdb_id, 34990.805-35327.285001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 34990.805-35327.285001 s.
```

<!-- signal: duration, 34990.805-35327.285001 s, 262144 values -->
![duration](../78/signal-182-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 34990.805-35327.285001 s.
```

<!-- signal: parent_id, 34990.805-35327.285001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 34990.805-35327.285001 s.
```

<!-- signal: span_id, 34990.805-35327.285001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 34990.805-35327.285001 s.
```

<!-- signal: trace_id, 34990.805-35327.285001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 34990.805-35327.285001 s.
```

```text
        Source: part 00014
```

<!-- signal: cmdb_id, 35327.286-35667.395001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 35327.286-35667.395001 s.
```

<!-- signal: duration, 35327.286-35667.395001 s, 262144 values -->
![duration](../78/signal-187-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 35327.286-35667.395001 s.
```

<!-- signal: parent_id, 35327.286-35667.395001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 35327.286-35667.395001 s.
```

<!-- signal: span_id, 35327.286-35667.395001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 35327.286-35667.395001 s.
```

<!-- signal: trace_id, 35327.286-35667.395001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 35327.286-35667.395001 s.
```

```text
        Source: part 00015
```

<!-- signal: cmdb_id, 35667.395-35981.254001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 35667.395-35981.254001 s.
```

<!-- signal: duration, 35667.395-35981.254001 s, 262144 values -->
![duration](../78/signal-192-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 35667.395-35981.254001 s.
```

<!-- signal: parent_id, 35667.395-35981.254001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 35667.395-35981.254001 s.
```

<!-- signal: span_id, 35667.395-35981.254001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 35667.395-35981.254001 s.
```

<!-- signal: trace_id, 35667.395-35981.254001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 35667.395-35981.254001 s.
```

```text
        Source: part 00016
```

<!-- signal: cmdb_id, 35981.255-36349.987001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 35981.255-36349.987001 s.
```

<!-- signal: duration, 35981.255-36349.987001 s, 262144 values -->
![duration](../78/signal-197-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 35981.255-36349.987001 s.
```

<!-- signal: parent_id, 35981.255-36349.987001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 35981.255-36349.987001 s.
```

<!-- signal: span_id, 35981.255-36349.987001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 35981.255-36349.987001 s.
```

<!-- signal: trace_id, 35981.255-36349.987001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 35981.255-36349.987001 s.
```

```text
        Source: part 00017
```

<!-- signal: cmdb_id, 36349.988-36679.007001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 36349.988-36679.007001 s.
```

<!-- signal: duration, 36349.988-36679.007001 s, 262144 values -->
![duration](../78/signal-202-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 36349.988-36679.007001 s.
```

<!-- signal: parent_id, 36349.988-36679.007001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 36349.988-36679.007001 s.
```

<!-- signal: span_id, 36349.988-36679.007001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 36349.988-36679.007001 s.
```

<!-- signal: trace_id, 36349.988-36679.007001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 36349.988-36679.007001 s.
```

```text
        Source: part 00018
```

<!-- signal: cmdb_id, 36679.007-37020.921001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 36679.007-37020.921001 s.
```

<!-- signal: duration, 36679.007-37020.921001 s, 262144 values -->
![duration](../78/signal-207-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 36679.007-37020.921001 s.
```

<!-- signal: parent_id, 36679.007-37020.921001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 36679.007-37020.921001 s.
```

<!-- signal: span_id, 36679.007-37020.921001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 36679.007-37020.921001 s.
```

<!-- signal: trace_id, 36679.007-37020.921001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 36679.007-37020.921001 s.
```

```text
        Source: part 00019
```

<!-- signal: cmdb_id, 37020.921-37393.932001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 37020.921-37393.932001 s.
```

<!-- signal: duration, 37020.921-37393.932001 s, 262144 values -->
![duration](../78/signal-212-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 37020.921-37393.932001 s.
```

<!-- signal: parent_id, 37020.921-37393.932001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 37020.921-37393.932001 s.
```

<!-- signal: span_id, 37020.921-37393.932001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 37020.921-37393.932001 s.
```

<!-- signal: trace_id, 37020.921-37393.932001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 37020.921-37393.932001 s.
```

```text
        Source: part 00020
```

<!-- signal: cmdb_id, 37393.933-37744.062001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 37393.933-37744.062001 s.
```

<!-- signal: duration, 37393.933-37744.062001 s, 262144 values -->
![duration](../78/signal-217-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 37393.933-37744.062001 s.
```

<!-- signal: parent_id, 37393.933-37744.062001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 37393.933-37744.062001 s.
```

<!-- signal: span_id, 37393.933-37744.062001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 37393.933-37744.062001 s.
```

<!-- signal: trace_id, 37393.933-37744.062001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 37393.933-37744.062001 s.
```

```text
        Source: part 00021
```

<!-- signal: cmdb_id, 37744.064-38111.047001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 37744.064-38111.047001 s.
```

<!-- signal: duration, 37744.064-38111.047001 s, 262144 values -->
![duration](../78/signal-222-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 37744.064-38111.047001 s.
```

<!-- signal: parent_id, 37744.064-38111.047001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 37744.064-38111.047001 s.
```

<!-- signal: span_id, 37744.064-38111.047001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 37744.064-38111.047001 s.
```

<!-- signal: trace_id, 37744.064-38111.047001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 37744.064-38111.047001 s.
```

```text
        Source: part 00022
```

<!-- signal: cmdb_id, 38111.048-38494.062001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 38111.048-38494.062001 s.
```

<!-- signal: duration, 38111.048-38494.062001 s, 262144 values -->
![duration](../78/signal-227-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 38111.048-38494.062001 s.
```

<!-- signal: parent_id, 38111.048-38494.062001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 38111.048-38494.062001 s.
```

<!-- signal: span_id, 38111.048-38494.062001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 38111.048-38494.062001 s.
```

<!-- signal: trace_id, 38111.048-38494.062001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 38111.048-38494.062001 s.
```

```text
        Source: part 00023
```

<!-- signal: cmdb_id, 38494.079-38972.857001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 38494.079-38972.857001 s.
```

<!-- signal: duration, 38494.079-38972.857001 s, 262144 values -->
![duration](../78/signal-232-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 38494.079-38972.857001 s.
```

<!-- signal: parent_id, 38494.079-38972.857001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 38494.079-38972.857001 s.
```

<!-- signal: span_id, 38494.079-38972.857001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 38494.079-38972.857001 s.
```

<!-- signal: trace_id, 38494.079-38972.857001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 38494.079-38972.857001 s.
```

```text
        Source: part 00024
```

<!-- signal: cmdb_id, 38972.858-39357.061001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 38972.858-39357.061001 s.
```

<!-- signal: duration, 38972.858-39357.061001 s, 262144 values -->
![duration](../78/signal-237-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 38972.858-39357.061001 s.
```

<!-- signal: parent_id, 38972.858-39357.061001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 38972.858-39357.061001 s.
```

<!-- signal: span_id, 38972.858-39357.061001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 38972.858-39357.061001 s.
```

<!-- signal: trace_id, 38972.858-39357.061001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 38972.858-39357.061001 s.
```

```text
        Source: part 00025
```

<!-- signal: cmdb_id, 39357.062-39773.685001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 39357.062-39773.685001 s.
```

<!-- signal: duration, 39357.062-39773.685001 s, 262144 values -->
![duration](../78/signal-242-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 39357.062-39773.685001 s.
```

<!-- signal: parent_id, 39357.062-39773.685001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 39357.062-39773.685001 s.
```

<!-- signal: span_id, 39357.062-39773.685001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 39357.062-39773.685001 s.
```

<!-- signal: trace_id, 39357.062-39773.685001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 39357.062-39773.685001 s.
```

```text
        Source: part 00026
```

<!-- signal: cmdb_id, 39773.685-40148.528001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 39773.685-40148.528001 s.
```

<!-- signal: duration, 39773.685-40148.528001 s, 262144 values -->
![duration](../78/signal-247-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 39773.685-40148.528001 s.
```

<!-- signal: parent_id, 39773.685-40148.528001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 39773.685-40148.528001 s.
```

<!-- signal: span_id, 39773.685-40148.528001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 39773.685-40148.528001 s.
```

<!-- signal: trace_id, 39773.685-40148.528001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 39773.685-40148.528001 s.
```

```text
        Source: part 00027
```

<!-- signal: cmdb_id, 40148.528-40520.378001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 40148.528-40520.378001 s.
```

<!-- signal: duration, 40148.528-40520.378001 s, 262144 values -->
![duration](../78/signal-252-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 40148.528-40520.378001 s.
```

<!-- signal: parent_id, 40148.528-40520.378001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 40148.528-40520.378001 s.
```

<!-- signal: span_id, 40148.528-40520.378001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 40148.528-40520.378001 s.
```

<!-- signal: trace_id, 40148.528-40520.378001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 40148.528-40520.378001 s.
```

```text
        Source: part 00028
```

<!-- signal: cmdb_id, 40520.378-40931.493001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 40520.378-40931.493001 s.
```

<!-- signal: duration, 40520.378-40931.493001 s, 262144 values -->
![duration](../78/signal-257-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 40520.378-40931.493001 s.
```

<!-- signal: parent_id, 40520.378-40931.493001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 40520.378-40931.493001 s.
```

<!-- signal: span_id, 40520.378-40931.493001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 40520.378-40931.493001 s.
```

<!-- signal: trace_id, 40520.378-40931.493001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 40520.378-40931.493001 s.
```

```text
        Source: part 00029
```

<!-- signal: cmdb_id, 40931.493-41339.397001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 40931.493-41339.397001 s.
```

<!-- signal: duration, 40931.493-41339.397001 s, 262144 values -->
![duration](../78/signal-262-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 40931.493-41339.397001 s.
```

<!-- signal: parent_id, 40931.493-41339.397001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 40931.493-41339.397001 s.
```

<!-- signal: span_id, 40931.493-41339.397001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 40931.493-41339.397001 s.
```

<!-- signal: trace_id, 40931.493-41339.397001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 40931.493-41339.397001 s.
```

```text
        Source: part 00030
```

<!-- signal: cmdb_id, 41339.399-41775.494001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 41339.399-41775.494001 s.
```

<!-- signal: duration, 41339.399-41775.494001 s, 262144 values -->
![duration](../78/signal-267-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 41339.399-41775.494001 s.
```

<!-- signal: parent_id, 41339.399-41775.494001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 41339.399-41775.494001 s.
```

<!-- signal: span_id, 41339.399-41775.494001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 41339.399-41775.494001 s.
```

<!-- signal: trace_id, 41339.399-41775.494001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 41339.399-41775.494001 s.
```

```text
        Source: part 00031
```

<!-- signal: cmdb_id, 41775.495-42197.098001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 41775.495-42197.098001 s.
```

<!-- signal: duration, 41775.495-42197.098001 s, 262144 values -->
![duration](../78/signal-272-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 41775.495-42197.098001 s.
```

<!-- signal: parent_id, 41775.495-42197.098001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 41775.495-42197.098001 s.
```

<!-- signal: span_id, 41775.495-42197.098001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 41775.495-42197.098001 s.
```

<!-- signal: trace_id, 41775.495-42197.098001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 41775.495-42197.098001 s.
```

```text
        Source: part 00032
```

<!-- signal: cmdb_id, 42197.098-42667.719001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 42197.098-42667.719001 s.
```

<!-- signal: duration, 42197.098-42667.719001 s, 262144 values -->
![duration](../78/signal-277-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 42197.098-42667.719001 s.
```

<!-- signal: parent_id, 42197.098-42667.719001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 42197.098-42667.719001 s.
```

<!-- signal: span_id, 42197.098-42667.719001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 42197.098-42667.719001 s.
```

<!-- signal: trace_id, 42197.098-42667.719001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 42197.098-42667.719001 s.
```

```text
        Source: part 00033
```

<!-- signal: cmdb_id, 42667.719-43173.646001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 42667.719-43173.646001 s.
```

<!-- signal: duration, 42667.719-43173.646001 s, 262144 values -->
![duration](../78/signal-282-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 42667.719-43173.646001 s.
```

<!-- signal: parent_id, 42667.719-43173.646001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 42667.719-43173.646001 s.
```

<!-- signal: span_id, 42667.719-43173.646001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 42667.719-43173.646001 s.
```

<!-- signal: trace_id, 42667.719-43173.646001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 42667.719-43173.646001 s.
```

```text
        Source: part 00034
```

<!-- signal: cmdb_id, 43173.646-43694.305001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 43173.646-43694.305001 s.
```

<!-- signal: duration, 43173.646-43694.305001 s, 262144 values -->
![duration](../78/signal-287-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 43173.646-43694.305001 s.
```

<!-- signal: parent_id, 43173.646-43694.305001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 43173.646-43694.305001 s.
```

<!-- signal: span_id, 43173.646-43694.305001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 43173.646-43694.305001 s.
```

<!-- signal: trace_id, 43173.646-43694.305001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 43173.646-43694.305001 s.
```

```text
        Source: part 00035
```

<!-- signal: cmdb_id, 43694.305-44212.660001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 43694.305-44212.660001 s.
```

<!-- signal: duration, 43694.305-44212.660001 s, 262144 values -->
![duration](../78/signal-292-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 43694.305-44212.660001 s.
```

<!-- signal: parent_id, 43694.305-44212.660001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 43694.305-44212.660001 s.
```

<!-- signal: span_id, 43694.305-44212.660001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 43694.305-44212.660001 s.
```

<!-- signal: trace_id, 43694.305-44212.660001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 43694.305-44212.660001 s.
```

```text
        Source: part 00036
```

<!-- signal: cmdb_id, 44212.672-44784.089001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 44212.672-44784.089001 s.
```

<!-- signal: duration, 44212.672-44784.089001 s, 262144 values -->
![duration](../78/signal-297-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 44212.672-44784.089001 s.
```

<!-- signal: parent_id, 44212.672-44784.089001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 44212.672-44784.089001 s.
```

<!-- signal: span_id, 44212.672-44784.089001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 44212.672-44784.089001 s.
```

<!-- signal: trace_id, 44212.672-44784.089001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 44212.672-44784.089001 s.
```

```text
        Source: part 00037
```

<!-- signal: cmdb_id, 44784.089-45367.771001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 44784.089-45367.771001 s.
```

<!-- signal: duration, 44784.089-45367.771001 s, 262144 values -->
![duration](../78/signal-302-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 44784.089-45367.771001 s.
```

<!-- signal: parent_id, 44784.089-45367.771001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 44784.089-45367.771001 s.
```

<!-- signal: span_id, 44784.089-45367.771001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 44784.089-45367.771001 s.
```

<!-- signal: trace_id, 44784.089-45367.771001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 44784.089-45367.771001 s.
```

```text
        Source: part 00038
```

<!-- signal: cmdb_id, 45367.771-45956.758001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 45367.771-45956.758001 s.
```

<!-- signal: duration, 45367.771-45956.758001 s, 262144 values -->
![duration](../78/signal-307-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 45367.771-45956.758001 s.
```

<!-- signal: parent_id, 45367.771-45956.758001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 45367.771-45956.758001 s.
```

<!-- signal: span_id, 45367.771-45956.758001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 45367.771-45956.758001 s.
```

<!-- signal: trace_id, 45367.771-45956.758001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 45367.771-45956.758001 s.
```

```text
        Source: part 00039
```

<!-- signal: cmdb_id, 45956.758-46565.905001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 45956.758-46565.905001 s.
```

<!-- signal: duration, 45956.758-46565.905001 s, 262144 values -->
![duration](../78/signal-312-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 45956.758-46565.905001 s.
```

<!-- signal: parent_id, 45956.758-46565.905001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 45956.758-46565.905001 s.
```

<!-- signal: span_id, 45956.758-46565.905001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 45956.758-46565.905001 s.
```

<!-- signal: trace_id, 45956.758-46565.905001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 45956.758-46565.905001 s.
```

```text
        Source: part 00040
```

<!-- signal: cmdb_id, 46565.905-47120.166001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 46565.905-47120.166001 s.
```

<!-- signal: duration, 46565.905-47120.166001 s, 262144 values -->
![duration](../78/signal-317-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 46565.905-47120.166001 s.
```

<!-- signal: parent_id, 46565.905-47120.166001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 46565.905-47120.166001 s.
```

<!-- signal: span_id, 46565.905-47120.166001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 46565.905-47120.166001 s.
```

<!-- signal: trace_id, 46565.905-47120.166001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 46565.905-47120.166001 s.
```

```text
        Source: part 00041
```

<!-- signal: cmdb_id, 47120.168-47733.538001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 47120.168-47733.538001 s.
```

<!-- signal: duration, 47120.168-47733.538001 s, 262144 values -->
![duration](../78/signal-322-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 47120.168-47733.538001 s.
```

<!-- signal: parent_id, 47120.168-47733.538001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 47120.168-47733.538001 s.
```

<!-- signal: span_id, 47120.168-47733.538001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 47120.168-47733.538001 s.
```

<!-- signal: trace_id, 47120.168-47733.538001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 47120.168-47733.538001 s.
```

```text
        Source: part 00042
```

<!-- signal: cmdb_id, 47733.538-48290.402001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 47733.538-48290.402001 s.
```

<!-- signal: duration, 47733.538-48290.402001 s, 262144 values -->
![duration](../78/signal-327-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 47733.538-48290.402001 s.
```

<!-- signal: parent_id, 47733.538-48290.402001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 47733.538-48290.402001 s.
```

<!-- signal: span_id, 47733.538-48290.402001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 47733.538-48290.402001 s.
```

<!-- signal: trace_id, 47733.538-48290.402001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 47733.538-48290.402001 s.
```

```text
        Source: part 00043
```

<!-- signal: cmdb_id, 48290.403-48882.601001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 48290.403-48882.601001 s.
```

<!-- signal: duration, 48290.403-48882.601001 s, 262144 values -->
![duration](../78/signal-332-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 48290.403-48882.601001 s.
```

<!-- signal: parent_id, 48290.403-48882.601001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 48290.403-48882.601001 s.
```

<!-- signal: span_id, 48290.403-48882.601001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 48290.403-48882.601001 s.
```

<!-- signal: trace_id, 48290.403-48882.601001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 48290.403-48882.601001 s.
```

```text
        Source: part 00044
```

<!-- signal: cmdb_id, 48882.602-49465.604001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 48882.602-49465.604001 s.
```

<!-- signal: duration, 48882.602-49465.604001 s, 262144 values -->
![duration](../78/signal-337-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 48882.602-49465.604001 s.
```

<!-- signal: parent_id, 48882.602-49465.604001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 48882.602-49465.604001 s.
```

<!-- signal: span_id, 48882.602-49465.604001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 48882.602-49465.604001 s.
```

<!-- signal: trace_id, 48882.602-49465.604001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 48882.602-49465.604001 s.
```

```text
        Source: part 00045
```

<!-- signal: cmdb_id, 49465.611-49999.169001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 49465.611-49999.169001 s.
```

<!-- signal: duration, 49465.611-49999.169001 s, 262144 values -->
![duration](../78/signal-342-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 49465.611-49999.169001 s.
```

<!-- signal: parent_id, 49465.611-49999.169001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 49465.611-49999.169001 s.
```

<!-- signal: span_id, 49465.611-49999.169001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 49465.611-49999.169001 s.
```

<!-- signal: trace_id, 49465.611-49999.169001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 49465.611-49999.169001 s.
```

```text
        Source: part 00046
```

<!-- signal: cmdb_id, 49999.169-50478.268001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 49999.169-50478.268001 s.
```

<!-- signal: duration, 49999.169-50478.268001 s, 262144 values -->
![duration](../78/signal-347-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 49999.169-50478.268001 s.
```

<!-- signal: parent_id, 49999.169-50478.268001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 49999.169-50478.268001 s.
```

<!-- signal: span_id, 49999.169-50478.268001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 49999.169-50478.268001 s.
```

<!-- signal: trace_id, 49999.169-50478.268001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 49999.169-50478.268001 s.
```

```text
        Source: part 00047
```

<!-- signal: cmdb_id, 50478.269-51004.426001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 50478.269-51004.426001 s.
```

<!-- signal: duration, 50478.269-51004.426001 s, 262144 values -->
![duration](../78/signal-352-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 50478.269-51004.426001 s.
```

<!-- signal: parent_id, 50478.269-51004.426001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 50478.269-51004.426001 s.
```

<!-- signal: span_id, 50478.269-51004.426001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 50478.269-51004.426001 s.
```

<!-- signal: trace_id, 50478.269-51004.426001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 50478.269-51004.426001 s.
```

```text
        Source: part 00048
```

<!-- signal: cmdb_id, 51004.426-51518.324001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 51004.426-51518.324001 s.
```

<!-- signal: duration, 51004.426-51518.324001 s, 262144 values -->
![duration](../78/signal-357-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 51004.426-51518.324001 s.
```

<!-- signal: parent_id, 51004.426-51518.324001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 51004.426-51518.324001 s.
```

<!-- signal: span_id, 51004.426-51518.324001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 51004.426-51518.324001 s.
```

<!-- signal: trace_id, 51004.426-51518.324001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 51004.426-51518.324001 s.
```

```text
        Source: part 00049
```

<!-- signal: cmdb_id, 51518.325-51975.697001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 51518.325-51975.697001 s.
```

<!-- signal: duration, 51518.325-51975.697001 s, 262144 values -->
![duration](../78/signal-362-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 51518.325-51975.697001 s.
```

<!-- signal: parent_id, 51518.325-51975.697001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 51518.325-51975.697001 s.
```

<!-- signal: span_id, 51518.325-51975.697001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 51518.325-51975.697001 s.
```

<!-- signal: trace_id, 51518.325-51975.697001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 51518.325-51975.697001 s.
```

```text
        Source: part 00050
```

<!-- signal: cmdb_id, 51975.698-52480.750001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 51975.698-52480.750001 s.
```

<!-- signal: duration, 51975.698-52480.750001 s, 262144 values -->
![duration](../78/signal-367-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 51975.698-52480.750001 s.
```

<!-- signal: parent_id, 51975.698-52480.750001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 51975.698-52480.750001 s.
```

<!-- signal: span_id, 51975.698-52480.750001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 51975.698-52480.750001 s.
```

<!-- signal: trace_id, 51975.698-52480.750001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 51975.698-52480.750001 s.
```

```text
        Source: part 00051
```

<!-- signal: cmdb_id, 52480.752-52926.616001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 52480.752-52926.616001 s.
```

<!-- signal: duration, 52480.752-52926.616001 s, 262144 values -->
![duration](../78/signal-372-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 52480.752-52926.616001 s.
```

<!-- signal: parent_id, 52480.752-52926.616001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 52480.752-52926.616001 s.
```

<!-- signal: span_id, 52480.752-52926.616001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 52480.752-52926.616001 s.
```

<!-- signal: trace_id, 52480.752-52926.616001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 52480.752-52926.616001 s.
```

```text
        Source: part 00052
```

<!-- signal: cmdb_id, 52926.616-53330.751001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 52926.616-53330.751001 s.
```

<!-- signal: duration, 52926.616-53330.751001 s, 262144 values -->
![duration](../78/signal-377-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 52926.616-53330.751001 s.
```

<!-- signal: parent_id, 52926.616-53330.751001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 52926.616-53330.751001 s.
```

<!-- signal: span_id, 52926.616-53330.751001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 52926.616-53330.751001 s.
```

<!-- signal: trace_id, 52926.616-53330.751001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 52926.616-53330.751001 s.
```

```text
        Source: part 00053
```

<!-- signal: cmdb_id, 53330.788-53770.225001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 53330.788-53770.225001 s.
```

<!-- signal: duration, 53330.788-53770.225001 s, 262144 values -->
![duration](../78/signal-382-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 53330.788-53770.225001 s.
```

<!-- signal: parent_id, 53330.788-53770.225001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 53330.788-53770.225001 s.
```

<!-- signal: span_id, 53330.788-53770.225001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 53330.788-53770.225001 s.
```

<!-- signal: trace_id, 53330.788-53770.225001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 53330.788-53770.225001 s.
```

```text
        Source: part 00054
```

<!-- signal: cmdb_id, 53770.228-54163.244001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 53770.228-54163.244001 s.
```

<!-- signal: duration, 53770.228-54163.244001 s, 262144 values -->
![duration](../78/signal-387-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 53770.228-54163.244001 s.
```

<!-- signal: parent_id, 53770.228-54163.244001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 53770.228-54163.244001 s.
```

<!-- signal: span_id, 53770.228-54163.244001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 53770.228-54163.244001 s.
```

<!-- signal: trace_id, 53770.228-54163.244001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 53770.228-54163.244001 s.
```

```text
        Source: part 00055
```

<!-- signal: cmdb_id, 54163.252-54621.346001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 54163.252-54621.346001 s.
```

<!-- signal: duration, 54163.252-54621.346001 s, 262144 values -->
![duration](../78/signal-392-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 54163.252-54621.346001 s.
```

<!-- signal: parent_id, 54163.252-54621.346001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 54163.252-54621.346001 s.
```

<!-- signal: span_id, 54163.252-54621.346001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 54163.252-54621.346001 s.
```

<!-- signal: trace_id, 54163.252-54621.346001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 54163.252-54621.346001 s.
```

```text
        Source: part 00056
```

<!-- signal: cmdb_id, 54621.347-55073.186001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 54621.347-55073.186001 s.
```

<!-- signal: duration, 54621.347-55073.186001 s, 262144 values -->
![duration](../78/signal-397-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 54621.347-55073.186001 s.
```

<!-- signal: parent_id, 54621.347-55073.186001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 54621.347-55073.186001 s.
```

<!-- signal: span_id, 54621.347-55073.186001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 54621.347-55073.186001 s.
```

<!-- signal: trace_id, 54621.347-55073.186001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 54621.347-55073.186001 s.
```

```text
        Source: part 00057
```

<!-- signal: cmdb_id, 55073.186-55470.610001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 55073.186-55470.610001 s.
```

<!-- signal: duration, 55073.186-55470.610001 s, 262144 values -->
![duration](../78/signal-402-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 55073.186-55470.610001 s.
```

<!-- signal: parent_id, 55073.186-55470.610001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 55073.186-55470.610001 s.
```

<!-- signal: span_id, 55073.186-55470.610001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 55073.186-55470.610001 s.
```

<!-- signal: trace_id, 55073.186-55470.610001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 55073.186-55470.610001 s.
```

```text
        Source: part 00058
```

<!-- signal: cmdb_id, 55470.61-55863.555001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 55470.61-55863.555001 s.
```

<!-- signal: duration, 55470.61-55863.555001 s, 262144 values -->
![duration](../78/signal-407-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 55470.61-55863.555001 s.
```

<!-- signal: parent_id, 55470.61-55863.555001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 55470.61-55863.555001 s.
```

<!-- signal: span_id, 55470.61-55863.555001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 55470.61-55863.555001 s.
```

<!-- signal: trace_id, 55470.61-55863.555001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 55470.61-55863.555001 s.
```

```text
        Source: part 00059
```

<!-- signal: cmdb_id, 55863.556-56285.806001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 55863.556-56285.806001 s.
```

<!-- signal: duration, 55863.556-56285.806001 s, 262144 values -->
![duration](../78/signal-412-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 55863.556-56285.806001 s.
```

<!-- signal: parent_id, 55863.556-56285.806001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 55863.556-56285.806001 s.
```

<!-- signal: span_id, 55863.556-56285.806001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 55863.556-56285.806001 s.
```

<!-- signal: trace_id, 55863.556-56285.806001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 55863.556-56285.806001 s.
```

```text
        Source: part 00060
```

<!-- signal: cmdb_id, 56285.807-56779.839001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 56285.807-56779.839001 s.
```

<!-- signal: duration, 56285.807-56779.839001 s, 262144 values -->
![duration](../78/signal-417-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 56285.807-56779.839001 s.
```

<!-- signal: parent_id, 56285.807-56779.839001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 56285.807-56779.839001 s.
```

<!-- signal: span_id, 56285.807-56779.839001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 56285.807-56779.839001 s.
```

<!-- signal: trace_id, 56285.807-56779.839001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 56285.807-56779.839001 s.
```

```text
        Source: part 00061
```

<!-- signal: cmdb_id, 56779.84-57303.690001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 56779.84-57303.690001 s.
```

<!-- signal: duration, 56779.84-57303.690001 s, 262144 values -->
![duration](../78/signal-422-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 56779.84-57303.690001 s.
```

<!-- signal: parent_id, 56779.84-57303.690001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 56779.84-57303.690001 s.
```

<!-- signal: span_id, 56779.84-57303.690001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 56779.84-57303.690001 s.
```

<!-- signal: trace_id, 56779.84-57303.690001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 56779.84-57303.690001 s.
```

```text
        Source: part 00062
```

<!-- signal: cmdb_id, 57303.694-57822.856001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 57303.694-57822.856001 s.
```

<!-- signal: duration, 57303.694-57822.856001 s, 262144 values -->
![duration](../78/signal-427-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 57303.694-57822.856001 s.
```

<!-- signal: parent_id, 57303.694-57822.856001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 57303.694-57822.856001 s.
```

<!-- signal: span_id, 57303.694-57822.856001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 57303.694-57822.856001 s.
```

<!-- signal: trace_id, 57303.694-57822.856001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 57303.694-57822.856001 s.
```

```text
        Source: part 00063
```

<!-- signal: cmdb_id, 57822.856-58284.269001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 57822.856-58284.269001 s.
```

<!-- signal: duration, 57822.856-58284.269001 s, 262144 values -->
![duration](../78/signal-432-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 57822.856-58284.269001 s.
```

<!-- signal: parent_id, 57822.856-58284.269001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 57822.856-58284.269001 s.
```

<!-- signal: span_id, 57822.856-58284.269001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 57822.856-58284.269001 s.
```

<!-- signal: trace_id, 57822.856-58284.269001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 57822.856-58284.269001 s.
```

```text
        Source: part 00064
```

<!-- signal: cmdb_id, 58284.269-58754.039001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 58284.269-58754.039001 s.
```

<!-- signal: duration, 58284.269-58754.039001 s, 262144 values -->
![duration](../78/signal-437-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 58284.269-58754.039001 s.
```

<!-- signal: parent_id, 58284.269-58754.039001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 58284.269-58754.039001 s.
```

<!-- signal: span_id, 58284.269-58754.039001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 58284.269-58754.039001 s.
```

<!-- signal: trace_id, 58284.269-58754.039001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 58284.269-58754.039001 s.
```

```text
        Source: part 00065
```

<!-- signal: cmdb_id, 58754.04-59230.054001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 58754.04-59230.054001 s.
```

<!-- signal: duration, 58754.04-59230.054001 s, 262144 values -->
![duration](../78/signal-442-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 58754.04-59230.054001 s.
```

<!-- signal: parent_id, 58754.04-59230.054001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 58754.04-59230.054001 s.
```

<!-- signal: span_id, 58754.04-59230.054001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 58754.04-59230.054001 s.
```

<!-- signal: trace_id, 58754.04-59230.054001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 58754.04-59230.054001 s.
```

```text
        Source: part 00066
```

<!-- signal: cmdb_id, 59230.054-59740.431001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 59230.054-59740.431001 s.
```

<!-- signal: duration, 59230.054-59740.431001 s, 262144 values -->
![duration](../78/signal-447-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 59230.054-59740.431001 s.
```

<!-- signal: parent_id, 59230.054-59740.431001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 59230.054-59740.431001 s.
```

<!-- signal: span_id, 59230.054-59740.431001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 59230.054-59740.431001 s.
```

<!-- signal: trace_id, 59230.054-59740.431001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 59230.054-59740.431001 s.
```

```text
        Source: part 00067
```

<!-- signal: cmdb_id, 59740.431-60237.137001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 59740.431-60237.137001 s.
```

<!-- signal: duration, 59740.431-60237.137001 s, 262144 values -->
![duration](../78/signal-452-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 59740.431-60237.137001 s.
```

<!-- signal: parent_id, 59740.431-60237.137001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 59740.431-60237.137001 s.
```

<!-- signal: span_id, 59740.431-60237.137001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 59740.431-60237.137001 s.
```

<!-- signal: trace_id, 59740.431-60237.137001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 59740.431-60237.137001 s.
```

```text
        Source: part 00068
```

<!-- signal: cmdb_id, 60237.138-60794.445001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 60237.138-60794.445001 s.
```

<!-- signal: duration, 60237.138-60794.445001 s, 262144 values -->
![duration](../78/signal-457-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 60237.138-60794.445001 s.
```

<!-- signal: parent_id, 60237.138-60794.445001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 60237.138-60794.445001 s.
```

<!-- signal: span_id, 60237.138-60794.445001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 60237.138-60794.445001 s.
```

<!-- signal: trace_id, 60237.138-60794.445001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 60237.138-60794.445001 s.
```

```text
        Source: part 00069
```

<!-- signal: cmdb_id, 60794.445-61259.783001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 60794.445-61259.783001 s.
```

<!-- signal: duration, 60794.445-61259.783001 s, 262144 values -->
![duration](../78/signal-462-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 60794.445-61259.783001 s.
```

<!-- signal: parent_id, 60794.445-61259.783001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 60794.445-61259.783001 s.
```

<!-- signal: span_id, 60794.445-61259.783001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 60794.445-61259.783001 s.
```

<!-- signal: trace_id, 60794.445-61259.783001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 60794.445-61259.783001 s.
```

```text
        Source: part 00070
```

<!-- signal: cmdb_id, 61259.783-61692.284001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 61259.783-61692.284001 s.
```

<!-- signal: duration, 61259.783-61692.284001 s, 262144 values -->
![duration](../78/signal-467-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 61259.783-61692.284001 s.
```

<!-- signal: parent_id, 61259.783-61692.284001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 61259.783-61692.284001 s.
```

<!-- signal: span_id, 61259.783-61692.284001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 61259.783-61692.284001 s.
```

<!-- signal: trace_id, 61259.783-61692.284001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 61259.783-61692.284001 s.
```

```text
        Source: part 00071
```

<!-- signal: cmdb_id, 61692.287-62213.497001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 61692.287-62213.497001 s.
```

<!-- signal: duration, 61692.287-62213.497001 s, 262144 values -->
![duration](../78/signal-472-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 61692.287-62213.497001 s.
```

<!-- signal: parent_id, 61692.287-62213.497001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 61692.287-62213.497001 s.
```

<!-- signal: span_id, 61692.287-62213.497001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 61692.287-62213.497001 s.
```

<!-- signal: trace_id, 61692.287-62213.497001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 61692.287-62213.497001 s.
```

```text
        Source: part 00072
```

<!-- signal: cmdb_id, 62213.498-62754.137001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 62213.498-62754.137001 s.
```

<!-- signal: duration, 62213.498-62754.137001 s, 262144 values -->
![duration](../78/signal-477-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 62213.498-62754.137001 s.
```

<!-- signal: parent_id, 62213.498-62754.137001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 62213.498-62754.137001 s.
```

<!-- signal: span_id, 62213.498-62754.137001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 62213.498-62754.137001 s.
```

<!-- signal: trace_id, 62213.498-62754.137001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 62213.498-62754.137001 s.
```

```text
        Source: part 00073
```

<!-- signal: cmdb_id, 62754.137-63259.818001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 62754.137-63259.818001 s.
```

<!-- signal: duration, 62754.137-63259.818001 s, 262144 values -->
![duration](../78/signal-482-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 62754.137-63259.818001 s.
```

<!-- signal: parent_id, 62754.137-63259.818001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 62754.137-63259.818001 s.
```

<!-- signal: span_id, 62754.137-63259.818001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 62754.137-63259.818001 s.
```

<!-- signal: trace_id, 62754.137-63259.818001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 62754.137-63259.818001 s.
```

```text
        Source: part 00074
```

<!-- signal: cmdb_id, 63259.819-64610.307001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 63259.819-64610.307001 s.
```

<!-- signal: duration, 63259.819-64610.307001 s, 262144 values -->
![duration](../78/signal-487-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 63259.819-64610.307001 s.
```

<!-- signal: parent_id, 63259.819-64610.307001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 63259.819-64610.307001 s.
```

<!-- signal: span_id, 63259.819-64610.307001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 63259.819-64610.307001 s.
```

<!-- signal: trace_id, 63259.819-64610.307001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 63259.819-64610.307001 s.
```

```text
        Source: part 00075
```

<!-- signal: cmdb_id, 64610.308-65433.597001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 64610.308-65433.597001 s.
```

<!-- signal: duration, 64610.308-65433.597001 s, 262144 values -->
![duration](../78/signal-492-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 64610.308-65433.597001 s.
```

<!-- signal: parent_id, 64610.308-65433.597001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 64610.308-65433.597001 s.
```

<!-- signal: span_id, 64610.308-65433.597001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 64610.308-65433.597001 s.
```

<!-- signal: trace_id, 64610.308-65433.597001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 64610.308-65433.597001 s.
```

```text
        Source: part 00076
```

<!-- signal: cmdb_id, 65433.598-66186.991001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 65433.598-66186.991001 s.
```

<!-- signal: duration, 65433.598-66186.991001 s, 262144 values -->
![duration](../78/signal-497-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 65433.598-66186.991001 s.
```

<!-- signal: parent_id, 65433.598-66186.991001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 65433.598-66186.991001 s.
```

<!-- signal: span_id, 65433.598-66186.991001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 65433.598-66186.991001 s.
```

<!-- signal: trace_id, 65433.598-66186.991001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 65433.598-66186.991001 s.
```

```text
        Source: part 00077
```

<!-- signal: cmdb_id, 66186.992-67053.127001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 66186.992-67053.127001 s.
```

<!-- signal: duration, 66186.992-67053.127001 s, 262144 values -->
![duration](../78/signal-502-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 66186.992-67053.127001 s.
```

<!-- signal: parent_id, 66186.992-67053.127001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 66186.992-67053.127001 s.
```

<!-- signal: span_id, 66186.992-67053.127001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 66186.992-67053.127001 s.
```

<!-- signal: trace_id, 66186.992-67053.127001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 66186.992-67053.127001 s.
```

```text
        Source: part 00078
```

<!-- signal: cmdb_id, 67053.128-67907.885001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 67053.128-67907.885001 s.
```

<!-- signal: duration, 67053.128-67907.885001 s, 262144 values -->
![duration](../78/signal-507-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 67053.128-67907.885001 s.
```

<!-- signal: parent_id, 67053.128-67907.885001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 67053.128-67907.885001 s.
```

<!-- signal: span_id, 67053.128-67907.885001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 67053.128-67907.885001 s.
```

<!-- signal: trace_id, 67053.128-67907.885001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 67053.128-67907.885001 s.
```

```text
        Source: part 00079
```

<!-- signal: cmdb_id, 67907.885-68785.687001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 67907.885-68785.687001 s.
```

<!-- signal: duration, 67907.885-68785.687001 s, 262144 values -->
![duration](../78/signal-512-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 67907.885-68785.687001 s.
```

<!-- signal: parent_id, 67907.885-68785.687001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 67907.885-68785.687001 s.
```

<!-- signal: span_id, 67907.885-68785.687001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 67907.885-68785.687001 s.
```

<!-- signal: trace_id, 67907.885-68785.687001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 67907.885-68785.687001 s.
```

```text
        Source: part 00080
```

<!-- signal: cmdb_id, 68785.688-69719.478001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 68785.688-69719.478001 s.
```

<!-- signal: duration, 68785.688-69719.478001 s, 262144 values -->
![duration](../78/signal-517-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 68785.688-69719.478001 s.
```

<!-- signal: parent_id, 68785.688-69719.478001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 68785.688-69719.478001 s.
```

<!-- signal: span_id, 68785.688-69719.478001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 68785.688-69719.478001 s.
```

<!-- signal: trace_id, 68785.688-69719.478001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 68785.688-69719.478001 s.
```

```text
        Source: part 00081
```

<!-- signal: cmdb_id, 69719.479-70583.306001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 69719.479-70583.306001 s.
```

<!-- signal: duration, 69719.479-70583.306001 s, 262144 values -->
![duration](../78/signal-522-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 69719.479-70583.306001 s.
```

<!-- signal: parent_id, 69719.479-70583.306001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 69719.479-70583.306001 s.
```

<!-- signal: span_id, 69719.479-70583.306001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 69719.479-70583.306001 s.
```

<!-- signal: trace_id, 69719.479-70583.306001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 69719.479-70583.306001 s.
```

```text
        Source: part 00082
```

<!-- signal: cmdb_id, 70583.307-71602.205001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 70583.307-71602.205001 s.
```

<!-- signal: duration, 70583.307-71602.205001 s, 262144 values -->
![duration](../78/signal-527-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 70583.307-71602.205001 s.
```

<!-- signal: parent_id, 70583.307-71602.205001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 70583.307-71602.205001 s.
```

<!-- signal: span_id, 70583.307-71602.205001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 70583.307-71602.205001 s.
```

<!-- signal: trace_id, 70583.307-71602.205001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 70583.307-71602.205001 s.
```

```text
        Source: part 00083
```

<!-- signal: cmdb_id, 71602.206-72540.948001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 71602.206-72540.948001 s.
```

<!-- signal: duration, 71602.206-72540.948001 s, 262144 values -->
![duration](../78/signal-532-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 71602.206-72540.948001 s.
```

<!-- signal: parent_id, 71602.206-72540.948001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 71602.206-72540.948001 s.
```

<!-- signal: span_id, 71602.206-72540.948001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 71602.206-72540.948001 s.
```

<!-- signal: trace_id, 71602.206-72540.948001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 71602.206-72540.948001 s.
```

```text
        Source: part 00084
```

<!-- signal: cmdb_id, 72540.956-73446.658001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 72540.956-73446.658001 s.
```

<!-- signal: duration, 72540.956-73446.658001 s, 262144 values -->
![duration](../78/signal-537-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 72540.956-73446.658001 s.
```

<!-- signal: parent_id, 72540.956-73446.658001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 72540.956-73446.658001 s.
```

<!-- signal: span_id, 72540.956-73446.658001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 72540.956-73446.658001 s.
```

<!-- signal: trace_id, 72540.956-73446.658001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 72540.956-73446.658001 s.
```

```text
        Source: part 00085
```

<!-- signal: cmdb_id, 73446.658-74333.453001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 73446.658-74333.453001 s.
```

<!-- signal: duration, 73446.658-74333.453001 s, 262144 values -->
![duration](../78/signal-542-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 73446.658-74333.453001 s.
```

<!-- signal: parent_id, 73446.658-74333.453001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 73446.658-74333.453001 s.
```

<!-- signal: span_id, 73446.658-74333.453001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 73446.658-74333.453001 s.
```

<!-- signal: trace_id, 73446.658-74333.453001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 73446.658-74333.453001 s.
```

```text
        Source: part 00086
```

<!-- signal: cmdb_id, 74333.454-75334.555001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 74333.454-75334.555001 s.
```

<!-- signal: duration, 74333.454-75334.555001 s, 262144 values -->
![duration](../78/signal-547-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 74333.454-75334.555001 s.
```

<!-- signal: parent_id, 74333.454-75334.555001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 74333.454-75334.555001 s.
```

<!-- signal: span_id, 74333.454-75334.555001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 74333.454-75334.555001 s.
```

<!-- signal: trace_id, 74333.454-75334.555001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 74333.454-75334.555001 s.
```

```text
        Source: part 00087
```

<!-- signal: cmdb_id, 75334.556-76304.298001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 75334.556-76304.298001 s.
```

<!-- signal: duration, 75334.556-76304.298001 s, 262144 values -->
![duration](../78/signal-552-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 75334.556-76304.298001 s.
```

<!-- signal: parent_id, 75334.556-76304.298001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 75334.556-76304.298001 s.
```

<!-- signal: span_id, 75334.556-76304.298001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 75334.556-76304.298001 s.
```

<!-- signal: trace_id, 75334.556-76304.298001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 75334.556-76304.298001 s.
```

```text
        Source: part 00088
```

<!-- signal: cmdb_id, 76304.302-77370.944001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 76304.302-77370.944001 s.
```

<!-- signal: duration, 76304.302-77370.944001 s, 262144 values -->
![duration](../78/signal-557-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 76304.302-77370.944001 s.
```

<!-- signal: parent_id, 76304.302-77370.944001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 76304.302-77370.944001 s.
```

<!-- signal: span_id, 76304.302-77370.944001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 76304.302-77370.944001 s.
```

<!-- signal: trace_id, 76304.302-77370.944001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 76304.302-77370.944001 s.
```

```text
        Source: part 00089
```

<!-- signal: cmdb_id, 77370.945-78376.627001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 77370.945-78376.627001 s.
```

<!-- signal: duration, 77370.945-78376.627001 s, 262144 values -->
![duration](../78/signal-562-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 77370.945-78376.627001 s.
```

<!-- signal: parent_id, 77370.945-78376.627001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 77370.945-78376.627001 s.
```

<!-- signal: span_id, 77370.945-78376.627001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 77370.945-78376.627001 s.
```

<!-- signal: trace_id, 77370.945-78376.627001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 77370.945-78376.627001 s.
```

```text
        Source: part 00090
```

<!-- signal: cmdb_id, 78376.627-79713.740001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 78376.627-79713.740001 s.
```

<!-- signal: duration, 78376.627-79713.740001 s, 262144 values -->
![duration](../78/signal-567-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 78376.627-79713.740001 s.
```

<!-- signal: parent_id, 78376.627-79713.740001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 78376.627-79713.740001 s.
```

<!-- signal: span_id, 78376.627-79713.740001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 78376.627-79713.740001 s.
```

<!-- signal: trace_id, 78376.627-79713.740001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 78376.627-79713.740001 s.
```

```text
        Source: part 00091
```

<!-- signal: cmdb_id, 79713.74-81372.943001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 79713.74-81372.943001 s.
```

<!-- signal: duration, 79713.74-81372.943001 s, 262144 values -->
![duration](../78/signal-572-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 79713.74-81372.943001 s.
```

<!-- signal: parent_id, 79713.74-81372.943001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 79713.74-81372.943001 s.
```

<!-- signal: span_id, 79713.74-81372.943001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 79713.74-81372.943001 s.
```

<!-- signal: trace_id, 79713.74-81372.943001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 79713.74-81372.943001 s.
```

```text
        Source: part 00092
```

<!-- signal: cmdb_id, 81372.952-83420.736001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 81372.952-83420.736001 s.
```

<!-- signal: duration, 81372.952-83420.736001 s, 262144 values -->
![duration](../78/signal-577-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 81372.952-83420.736001 s.
```

<!-- signal: parent_id, 81372.952-83420.736001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 81372.952-83420.736001 s.
```

<!-- signal: span_id, 81372.952-83420.736001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 81372.952-83420.736001 s.
```

<!-- signal: trace_id, 81372.952-83420.736001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 81372.952-83420.736001 s.
```

```text
        Source: part 00093
```

<!-- signal: cmdb_id, 83420.739-86383.410001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 83420.739-86383.410001 s.
```

<!-- signal: duration, 83420.739-86383.410001 s, 262144 values -->
![duration](../78/signal-582-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 83420.739-86383.410001 s.
```

<!-- signal: parent_id, 83420.739-86383.410001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 83420.739-86383.410001 s.
```

<!-- signal: span_id, 83420.739-86383.410001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 83420.739-86383.410001 s.
```

<!-- signal: trace_id, 83420.739-86383.410001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 83420.739-86383.410001 s.
```

```text
        Source: part 00094
```

<!-- signal: cmdb_id, 86383.41-86459.871001 s, 12412 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 86383.41-86459.871001 s.
```

<!-- signal: duration, 86383.41-86459.871001 s, 12412 values -->
![duration](../78/signal-587-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 86383.41-86459.871001 s.
```

<!-- signal: parent_id, 86383.41-86459.871001 s, 12412 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 86383.41-86459.871001 s.
```

<!-- signal: span_id, 86383.41-86459.871001 s, 12412 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 86383.41-86459.871001 s.
```

<!-- signal: trace_id, 86383.41-86459.871001 s, 12412 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 86383.41-86459.871001 s.
```

```text
During the specified time range of March 10, 2021, from 22:00 to 22:30, the system experienced two failures. However, the root cause component, the exact time of occurrence, and the underlying reasons for these failures are currently unknown. You are tasked with identifying the root cause occurrence datetime, the root cause component, and the root cause reason.
```

## Target

```text
{"1":{"root cause component":"IG02","root cause occurrence datetime":"2021-03-10 22:03:00","root cause reason":"high disk I/O read usage"},"2":{"root cause component":"MG02","root cause occurrence datetime":"2021-03-10 22:19:00","root cause reason":"high disk I/O read usage"}}
```
