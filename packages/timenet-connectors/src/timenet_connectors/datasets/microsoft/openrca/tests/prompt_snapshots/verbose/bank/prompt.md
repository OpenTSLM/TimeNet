# Bank incident with two root causes

Check the incident window and shared telemetry. Scoring points must stay out of the input.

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
  incident_window (Thirty-minute incident interval stated in the source question.) (32772-34572 s)
  Source: logs
    Source: log_service.csv
      Source: cmdb_id=Tomcat01, log_name=application
        Source: part 00000
```

<!-- signal: log_id, 33072-33072.000001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 33072-33072.000001 s.
```

<!-- signal: value, 33072-33072.000001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 33072-33072.000001 s.
```

```text
  Source: metrics
    Source: metric_app.csv
      Source: tc=ServiceA
        Source: part 00000
```

<!-- signal: cnt, 372-33072.000001 s, 2 values -->
![cnt](signal-3-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 372-33072.000001 s.
```

<!-- signal: mrt, 372-33072.000001 s, 2 values -->
![mrt](signal-4-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 372-33072.000001 s.
```

<!-- signal: rr, 372-33072.000001 s, 2 values -->
![rr](signal-5-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 372-33072.000001 s.
```

<!-- signal: sr, 372-33072.000001 s, 2 values -->
![sr](signal-6-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 372-33072.000001 s.
```

```text
    Source: metric_container.csv
      Source: all rows
        Source: part 00000
```

<!-- signal: cmdb_id, 372-33072.000001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 372-33072.000001 s.
```

<!-- signal: kpi_name, 372-33072.000001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 372-33072.000001 s.
```

<!-- signal: value, 372-33072.000001 s, 2 values -->
![value](signal-9-value.svg)

```text
          Channel value: OpenRCA metric_container value, 372-33072.000001 s.
```

```text
  Source: traces
    Source: trace_span.csv
      Source: all rows
        Source: part 00000
```

<!-- signal: cmdb_id, 0-33072.000001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 0-33072.000001 s.
```

<!-- signal: duration, 0-33072.000001 s, 2 values -->
![duration](signal-11-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 0-33072.000001 s.
```

<!-- signal: parent_id, 0-33072.000001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 0-33072.000001 s.
```

<!-- signal: span_id, 0-33072.000001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 0-33072.000001 s.
```

<!-- signal: trace_id, 0-33072.000001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 0-33072.000001 s.
```

```text
Find the failure between 2021-03-04 09:00:00 and 2021-03-04 09:30:00.
```

## Target

```text
{"1":{"root cause component":"Tomcat01","root cause occurrence datetime":"2021-03-04 09:05:00","root cause reason":"high CPU usage"},"2":{"root cause component":"Mysql01","root cause occurrence datetime":"2021-03-04 09:06:00","root cause reason":"high memory usage"}}
```
