# microsoft/openrca@1.0.0 · Task 90 · AnswerTask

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
  incident_window (Thirty-minute incident interval stated in the source question.) (54060-55860 s)
  Source: logs
    Source: log_service.csv
      Source: cmdb_id=Mysql01, log_name=error
        Source: part 00000
```

<!-- signal: log_id, 42970-64568.000001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 42970-64568.000001 s.
```

<!-- signal: value, 42970-64568.000001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 42970-64568.000001 s.
```

```text
      Source: cmdb_id=Mysql01, log_name=slow
        Source: part 00000
```

<!-- signal: log_id, 43263-68474.000001 s, 3105 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 43263-68474.000001 s.
```

<!-- signal: value, 43263-68474.000001 s, 3105 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 43263-68474.000001 s.
```

```text
      Source: cmdb_id=Mysql02, log_name=error
        Source: part 00000
```

<!-- signal: log_id, 74-64572.000001 s, 16 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 74-64572.000001 s.
```

<!-- signal: value, 74-64572.000001 s, 16 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 74-64572.000001 s.
```

```text
      Source: cmdb_id=Mysql02, log_name=slow
        Source: part 00000
```

<!-- signal: log_id, 81795-86181.000001 s, 1946 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 81795-86181.000001 s.
```

<!-- signal: value, 81795-86181.000001 s, 1946 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 81795-86181.000001 s.
```

```text
      Source: cmdb_id=Tomcat01, log_name=gc
        Source: part 00000
```

<!-- signal: log_id, 91-85992.000001 s, 595 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 91-85992.000001 s.
```

<!-- signal: value, 91-85992.000001 s, 595 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 91-85992.000001 s.
```

```text
      Source: cmdb_id=Tomcat01, log_name=localhost_access_log
        Source: part 00000
```

<!-- signal: log_id, 60-62623.000001 s, 248215 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 60-62623.000001 s.
```

<!-- signal: value, 60-62623.000001 s, 248215 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 60-62623.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 62623-62624.000001 s, 8 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 62623-62624.000001 s.
```

<!-- signal: value, 62623-62624.000001 s, 8 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 62623-62624.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 62624-64046.000001 s, 8255 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 62624-64046.000001 s.
```

<!-- signal: value, 62624-64046.000001 s, 8255 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 62624-64046.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 64046-86170.000001 s, 66734 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 64046-86170.000001 s.
```

<!-- signal: value, 64046-86170.000001 s, 66734 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 64046-86170.000001 s.
```

```text
      Source: cmdb_id=Tomcat02, log_name=gc
        Source: part 00000
```

<!-- signal: log_id, 126-86080.000001 s, 1277 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 126-86080.000001 s.
```

<!-- signal: value, 126-86080.000001 s, 1277 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 126-86080.000001 s.
```

```text
      Source: cmdb_id=Tomcat02, log_name=localhost_access_log
        Source: part 00000
```

<!-- signal: log_id, 60-55318.000001 s, 194133 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 60-55318.000001 s.
```

<!-- signal: value, 60-55318.000001 s, 194133 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 60-55318.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 55318-86169.000001 s, 129292 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 55318-86169.000001 s.
```

<!-- signal: value, 55318-86169.000001 s, 129292 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 55318-86169.000001 s.
```

```text
      Source: cmdb_id=Tomcat03, log_name=gc
        Source: part 00000
```

<!-- signal: log_id, 128-86008.000001 s, 591 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 128-86008.000001 s.
```

<!-- signal: value, 128-86008.000001 s, 591 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 128-86008.000001 s.
```

```text
      Source: cmdb_id=Tomcat03, log_name=localhost_access_log
        Source: part 00000
```

<!-- signal: log_id, 60-46571.000001 s, 132261 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 60-46571.000001 s.
```

<!-- signal: value, 60-46571.000001 s, 132261 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 60-46571.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 46572-86170.000001 s, 192403 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 46572-86170.000001 s.
```

<!-- signal: value, 46572-86170.000001 s, 192403 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 46572-86170.000001 s.
```

```text
      Source: cmdb_id=Tomcat04, log_name=gc
        Source: part 00000
```

<!-- signal: log_id, 217-86006.000001 s, 585 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 217-86006.000001 s.
```

<!-- signal: value, 217-86006.000001 s, 585 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 217-86006.000001 s.
```

```text
      Source: cmdb_id=Tomcat04, log_name=localhost_access_log
        Source: part 00000
```

<!-- signal: log_id, 60-37458.000001 s, 69156 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 60-37458.000001 s.
```

<!-- signal: value, 60-37458.000001 s, 69156 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 60-37458.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 37458-81122.000001 s, 248293 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 37458-81122.000001 s.
```

<!-- signal: value, 37458-81122.000001 s, 248293 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 37458-81122.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 81123-81123.000001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 81123-81123.000001 s.
```

<!-- signal: value, 81123-81123.000001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 81123-81123.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 81123-81137.000001 s, 25 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 81123-81137.000001 s.
```

<!-- signal: value, 81123-81137.000001 s, 25 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 81123-81137.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: log_id, 81137-86171.000001 s, 7108 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 81137-86171.000001 s.
```

<!-- signal: value, 81137-86171.000001 s, 7108 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 81137-86171.000001 s.
```

```text
      Source: cmdb_id=apache01, log_name=apache_access_log
        Source: part 00000
```

<!-- signal: log_id, 60-1969.000001 s, 6717 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 60-1969.000001 s.
```

<!-- signal: value, 60-1969.000001 s, 6717 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 60-1969.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 1969-44429.000001 s, 232634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 1969-44429.000001 s.
```

<!-- signal: value, 1969-44429.000001 s, 232634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 1969-44429.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 44429-44434.000001 s, 40 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 44429-44434.000001 s.
```

<!-- signal: value, 44429-44434.000001 s, 40 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 44429-44434.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 44434-46911.000001 s, 29470 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 44434-46911.000001 s.
```

<!-- signal: value, 44434-46911.000001 s, 29470 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 44434-46911.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: log_id, 46911-62609.000001 s, 232771 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 46911-62609.000001 s.
```

<!-- signal: value, 46911-62609.000001 s, 232771 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 46911-62609.000001 s.
```

```text
        Source: part 00005
```

<!-- signal: log_id, 62609-62610.000001 s, 23 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 62609-62610.000001 s.
```

<!-- signal: value, 62609-62610.000001 s, 23 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 62609-62610.000001 s.
```

```text
        Source: part 00006
```

<!-- signal: log_id, 62610-65324.000001 s, 29350 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 62610-65324.000001 s.
```

<!-- signal: value, 62610-65324.000001 s, 29350 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 62610-65324.000001 s.
```

```text
        Source: part 00007
```

<!-- signal: log_id, 65324-86166.000001 s, 121453 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 65324-86166.000001 s.
```

<!-- signal: value, 65324-86166.000001 s, 121453 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 65324-86166.000001 s.
```

```text
      Source: cmdb_id=apache02, log_name=apache_access_log
        Source: part 00000
```

<!-- signal: log_id, 60-37646.000001 s, 140691 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 60-37646.000001 s.
```

<!-- signal: value, 60-37646.000001 s, 140691 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 60-37646.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 37646-54375.000001 s, 232557 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 37646-54375.000001 s.
```

<!-- signal: value, 37646-54375.000001 s, 232557 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 37646-54375.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 54375-56118.000001 s, 29587 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 54375-56118.000001 s.
```

<!-- signal: value, 54375-56118.000001 s, 29587 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 54375-56118.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 56118-83134.000001 s, 233008 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 56118-83134.000001 s.
```

<!-- signal: value, 56118-83134.000001 s, 233008 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 56118-83134.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: log_id, 83134-83139.000001 s, 18 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 83134-83139.000001 s.
```

<!-- signal: value, 83134-83139.000001 s, 18 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 83134-83139.000001 s.
```

```text
        Source: part 00005
```

<!-- signal: log_id, 83139-86168.000001 s, 7741 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 83139-86168.000001 s.
```

<!-- signal: value, 83139-86168.000001 s, 7741 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 83139-86168.000001 s.
```

```text
  Source: metrics
    Source: metric_app.csv
      Source: tc=ServiceTest1
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1308 values -->
![cnt](signal-71-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1308 values -->
![mrt](signal-72-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1308 values -->
![rr](signal-73-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1308 values -->
![sr](signal-74-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
      Source: tc=ServiceTest10
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1257 values -->
![cnt](signal-75-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1257 values -->
![mrt](signal-76-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1257 values -->
![rr](signal-77-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1257 values -->
![sr](signal-78-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
      Source: tc=ServiceTest11
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1250 values -->
![cnt](signal-79-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1250 values -->
![mrt](signal-80-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1250 values -->
![rr](signal-81-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1250 values -->
![sr](signal-82-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
      Source: tc=ServiceTest2
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1256 values -->
![cnt](signal-83-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1256 values -->
![mrt](signal-84-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1256 values -->
![rr](signal-85-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1256 values -->
![sr](signal-86-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
      Source: tc=ServiceTest3
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1263 values -->
![cnt](signal-87-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1263 values -->
![mrt](signal-88-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1263 values -->
![rr](signal-89-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1263 values -->
![sr](signal-90-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
      Source: tc=ServiceTest4
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1264 values -->
![cnt](signal-91-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1264 values -->
![mrt](signal-92-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1264 values -->
![rr](signal-93-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1264 values -->
![sr](signal-94-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
      Source: tc=ServiceTest5
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1279 values -->
![cnt](signal-95-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1279 values -->
![mrt](signal-96-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1279 values -->
![rr](signal-97-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1279 values -->
![sr](signal-98-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
      Source: tc=ServiceTest6
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1266 values -->
![cnt](signal-99-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1266 values -->
![mrt](signal-100-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1266 values -->
![rr](signal-101-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1266 values -->
![sr](signal-102-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
      Source: tc=ServiceTest7
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1259 values -->
![cnt](signal-103-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1259 values -->
![mrt](signal-104-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1259 values -->
![rr](signal-105-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1259 values -->
![sr](signal-106-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
      Source: tc=ServiceTest8
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1270 values -->
![cnt](signal-107-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1270 values -->
![mrt](signal-108-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1270 values -->
![rr](signal-109-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1270 values -->
![sr](signal-110-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
      Source: tc=ServiceTest9
        Source: part 00000
```

<!-- signal: cnt, 0-86340.000001 s, 1244 values -->
![cnt](signal-111-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1244 values -->
![mrt](signal-112-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1244 values -->
![rr](signal-113-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1244 values -->
![sr](signal-114-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 0-86340.000001 s.
```

```text
    Source: metric_container.csv
      Source: all rows
        Source: part 00000
```

<!-- signal: cmdb_id, 60-18600.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 60-18600.000001 s.
```

<!-- signal: kpi_name, 60-18600.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 60-18600.000001 s.
```

<!-- signal: value, 60-18600.000001 s, 262144 values -->
![value](signal-117-value.svg)

```text
          Channel value: OpenRCA metric_container value, 60-18600.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: cmdb_id, 18600-37140.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 18600-37140.000001 s.
```

<!-- signal: kpi_name, 18600-37140.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 18600-37140.000001 s.
```

<!-- signal: value, 18600-37140.000001 s, 262144 values -->
![value](signal-120-value.svg)

```text
          Channel value: OpenRCA metric_container value, 18600-37140.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: cmdb_id, 37140-55800.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 37140-55800.000001 s.
```

<!-- signal: kpi_name, 37140-55800.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 37140-55800.000001 s.
```

<!-- signal: value, 37140-55800.000001 s, 262144 values -->
![value](signal-123-value.svg)

```text
          Channel value: OpenRCA metric_container value, 37140-55800.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: cmdb_id, 55800-74400.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 55800-74400.000001 s.
```

<!-- signal: kpi_name, 55800-74400.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 55800-74400.000001 s.
```

<!-- signal: value, 55800-74400.000001 s, 262144 values -->
![value](signal-126-value.svg)

```text
          Channel value: OpenRCA metric_container value, 55800-74400.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: cmdb_id, 74400-86400.000001 s, 168426 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 74400-86400.000001 s.
```

<!-- signal: kpi_name, 74400-86400.000001 s, 168426 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 74400-86400.000001 s.
```

<!-- signal: value, 74400-86400.000001 s, 168426 values -->
![value](signal-129-value.svg)

```text
          Channel value: OpenRCA metric_container value, 74400-86400.000001 s.
```

```text
  Source: traces
    Source: trace_span.csv
      Source: all rows
        Source: part 00000
```

<!-- signal: cmdb_id, 59.283-1995.660001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 59.283-1995.660001 s.
```

<!-- signal: duration, 59.283-1995.660001 s, 262144 values -->
![duration](signal-131-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 59.283-1995.660001 s.
```

<!-- signal: parent_id, 59.283-1995.660001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 59.283-1995.660001 s.
```

<!-- signal: span_id, 59.283-1995.660001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 59.283-1995.660001 s.
```

<!-- signal: trace_id, 59.283-1995.660001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 59.283-1995.660001 s.
```

```text
        Source: part 00001
```

<!-- signal: cmdb_id, 1995.663-9619.942001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 1995.663-9619.942001 s.
```

<!-- signal: duration, 1995.663-9619.942001 s, 262144 values -->
![duration](signal-136-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 1995.663-9619.942001 s.
```

<!-- signal: parent_id, 1995.663-9619.942001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 1995.663-9619.942001 s.
```

<!-- signal: span_id, 1995.663-9619.942001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 1995.663-9619.942001 s.
```

<!-- signal: trace_id, 1995.663-9619.942001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 1995.663-9619.942001 s.
```

```text
        Source: part 00002
```

<!-- signal: cmdb_id, 9619.943-26237.455001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 9619.943-26237.455001 s.
```

<!-- signal: duration, 9619.943-26237.455001 s, 262144 values -->
![duration](signal-141-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 9619.943-26237.455001 s.
```

<!-- signal: parent_id, 9619.943-26237.455001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 9619.943-26237.455001 s.
```

<!-- signal: span_id, 9619.943-26237.455001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 9619.943-26237.455001 s.
```

<!-- signal: trace_id, 9619.943-26237.455001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 9619.943-26237.455001 s.
```

```text
        Source: part 00003
```

<!-- signal: cmdb_id, 26237.456-29107.655001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 26237.456-29107.655001 s.
```

<!-- signal: duration, 26237.456-29107.655001 s, 262144 values -->
![duration](signal-146-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 26237.456-29107.655001 s.
```

<!-- signal: parent_id, 26237.456-29107.655001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 26237.456-29107.655001 s.
```

<!-- signal: span_id, 26237.456-29107.655001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 26237.456-29107.655001 s.
```

<!-- signal: trace_id, 26237.456-29107.655001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 26237.456-29107.655001 s.
```

```text
        Source: part 00004
```

<!-- signal: cmdb_id, 29107.656-30484.570001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 29107.656-30484.570001 s.
```

<!-- signal: duration, 29107.656-30484.570001 s, 262144 values -->
![duration](signal-151-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 29107.656-30484.570001 s.
```

<!-- signal: parent_id, 29107.656-30484.570001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 29107.656-30484.570001 s.
```

<!-- signal: span_id, 29107.656-30484.570001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 29107.656-30484.570001 s.
```

<!-- signal: trace_id, 29107.656-30484.570001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 29107.656-30484.570001 s.
```

```text
        Source: part 00005
```

<!-- signal: cmdb_id, 30484.572-31518.073001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 30484.572-31518.073001 s.
```

<!-- signal: duration, 30484.572-31518.073001 s, 262144 values -->
![duration](signal-156-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 30484.572-31518.073001 s.
```

<!-- signal: parent_id, 30484.572-31518.073001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 30484.572-31518.073001 s.
```

<!-- signal: span_id, 30484.572-31518.073001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 30484.572-31518.073001 s.
```

<!-- signal: trace_id, 30484.572-31518.073001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 30484.572-31518.073001 s.
```

```text
        Source: part 00006
```

<!-- signal: cmdb_id, 31518.075-32341.189001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 31518.075-32341.189001 s.
```

<!-- signal: duration, 31518.075-32341.189001 s, 262144 values -->
![duration](signal-161-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 31518.075-32341.189001 s.
```

<!-- signal: parent_id, 31518.075-32341.189001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 31518.075-32341.189001 s.
```

<!-- signal: span_id, 31518.075-32341.189001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 31518.075-32341.189001 s.
```

<!-- signal: trace_id, 31518.075-32341.189001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 31518.075-32341.189001 s.
```

```text
        Source: part 00007
```

<!-- signal: cmdb_id, 32341.189-32855.268001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 32341.189-32855.268001 s.
```

<!-- signal: duration, 32341.189-32855.268001 s, 262144 values -->
![duration](signal-166-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 32341.189-32855.268001 s.
```

<!-- signal: parent_id, 32341.189-32855.268001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 32341.189-32855.268001 s.
```

<!-- signal: span_id, 32341.189-32855.268001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 32341.189-32855.268001 s.
```

<!-- signal: trace_id, 32341.189-32855.268001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 32341.189-32855.268001 s.
```

```text
        Source: part 00008
```

<!-- signal: cmdb_id, 32855.269-33305.592001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 32855.269-33305.592001 s.
```

<!-- signal: duration, 32855.269-33305.592001 s, 262144 values -->
![duration](signal-171-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 32855.269-33305.592001 s.
```

<!-- signal: parent_id, 32855.269-33305.592001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 32855.269-33305.592001 s.
```

<!-- signal: span_id, 32855.269-33305.592001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 32855.269-33305.592001 s.
```

<!-- signal: trace_id, 32855.269-33305.592001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 32855.269-33305.592001 s.
```

```text
        Source: part 00009
```

<!-- signal: cmdb_id, 33305.594-33771.475001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 33305.594-33771.475001 s.
```

<!-- signal: duration, 33305.594-33771.475001 s, 262144 values -->
![duration](signal-176-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 33305.594-33771.475001 s.
```

<!-- signal: parent_id, 33305.594-33771.475001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 33305.594-33771.475001 s.
```

<!-- signal: span_id, 33305.594-33771.475001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 33305.594-33771.475001 s.
```

<!-- signal: trace_id, 33305.594-33771.475001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 33305.594-33771.475001 s.
```

```text
        Source: part 00010
```

<!-- signal: cmdb_id, 33771.476-34162.736001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 33771.476-34162.736001 s.
```

<!-- signal: duration, 33771.476-34162.736001 s, 262144 values -->
![duration](signal-181-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 33771.476-34162.736001 s.
```

<!-- signal: parent_id, 33771.476-34162.736001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 33771.476-34162.736001 s.
```

<!-- signal: span_id, 33771.476-34162.736001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 33771.476-34162.736001 s.
```

<!-- signal: trace_id, 33771.476-34162.736001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 33771.476-34162.736001 s.
```

```text
        Source: part 00011
```

<!-- signal: cmdb_id, 34162.742-34578.991001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 34162.742-34578.991001 s.
```

<!-- signal: duration, 34162.742-34578.991001 s, 262144 values -->
![duration](signal-186-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 34162.742-34578.991001 s.
```

<!-- signal: parent_id, 34162.742-34578.991001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 34162.742-34578.991001 s.
```

<!-- signal: span_id, 34162.742-34578.991001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 34162.742-34578.991001 s.
```

<!-- signal: trace_id, 34162.742-34578.991001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 34162.742-34578.991001 s.
```

```text
        Source: part 00012
```

<!-- signal: cmdb_id, 34578.991-34941.820001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 34578.991-34941.820001 s.
```

<!-- signal: duration, 34578.991-34941.820001 s, 262144 values -->
![duration](signal-191-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 34578.991-34941.820001 s.
```

<!-- signal: parent_id, 34578.991-34941.820001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 34578.991-34941.820001 s.
```

<!-- signal: span_id, 34578.991-34941.820001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 34578.991-34941.820001 s.
```

<!-- signal: trace_id, 34578.991-34941.820001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 34578.991-34941.820001 s.
```

```text
        Source: part 00013
```

<!-- signal: cmdb_id, 34941.821-35274.128001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 34941.821-35274.128001 s.
```

<!-- signal: duration, 34941.821-35274.128001 s, 262144 values -->
![duration](signal-196-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 34941.821-35274.128001 s.
```

<!-- signal: parent_id, 34941.821-35274.128001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 34941.821-35274.128001 s.
```

<!-- signal: span_id, 34941.821-35274.128001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 34941.821-35274.128001 s.
```

<!-- signal: trace_id, 34941.821-35274.128001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 34941.821-35274.128001 s.
```

```text
        Source: part 00014
```

<!-- signal: cmdb_id, 35274.132-35615.976001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 35274.132-35615.976001 s.
```

<!-- signal: duration, 35274.132-35615.976001 s, 262144 values -->
![duration](signal-201-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 35274.132-35615.976001 s.
```

<!-- signal: parent_id, 35274.132-35615.976001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 35274.132-35615.976001 s.
```

<!-- signal: span_id, 35274.132-35615.976001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 35274.132-35615.976001 s.
```

<!-- signal: trace_id, 35274.132-35615.976001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 35274.132-35615.976001 s.
```

```text
        Source: part 00015
```

<!-- signal: cmdb_id, 35615.977-35940.911001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 35615.977-35940.911001 s.
```

<!-- signal: duration, 35615.977-35940.911001 s, 262144 values -->
![duration](signal-206-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 35615.977-35940.911001 s.
```

<!-- signal: parent_id, 35615.977-35940.911001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 35615.977-35940.911001 s.
```

<!-- signal: span_id, 35615.977-35940.911001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 35615.977-35940.911001 s.
```

<!-- signal: trace_id, 35615.977-35940.911001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 35615.977-35940.911001 s.
```

```text
        Source: part 00016
```

<!-- signal: cmdb_id, 35940.912-36305.478001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 35940.912-36305.478001 s.
```

<!-- signal: duration, 35940.912-36305.478001 s, 262144 values -->
![duration](signal-211-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 35940.912-36305.478001 s.
```

<!-- signal: parent_id, 35940.912-36305.478001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 35940.912-36305.478001 s.
```

<!-- signal: span_id, 35940.912-36305.478001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 35940.912-36305.478001 s.
```

<!-- signal: trace_id, 35940.912-36305.478001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 35940.912-36305.478001 s.
```

```text
        Source: part 00017
```

<!-- signal: cmdb_id, 36305.479-36639.697001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 36305.479-36639.697001 s.
```

<!-- signal: duration, 36305.479-36639.697001 s, 262144 values -->
![duration](signal-216-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 36305.479-36639.697001 s.
```

<!-- signal: parent_id, 36305.479-36639.697001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 36305.479-36639.697001 s.
```

<!-- signal: span_id, 36305.479-36639.697001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 36305.479-36639.697001 s.
```

<!-- signal: trace_id, 36305.479-36639.697001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 36305.479-36639.697001 s.
```

```text
        Source: part 00018
```

<!-- signal: cmdb_id, 36639.699-36976.730001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 36639.699-36976.730001 s.
```

<!-- signal: duration, 36639.699-36976.730001 s, 262144 values -->
![duration](signal-221-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 36639.699-36976.730001 s.
```

<!-- signal: parent_id, 36639.699-36976.730001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 36639.699-36976.730001 s.
```

<!-- signal: span_id, 36639.699-36976.730001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 36639.699-36976.730001 s.
```

<!-- signal: trace_id, 36639.699-36976.730001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 36639.699-36976.730001 s.
```

```text
        Source: part 00019
```

<!-- signal: cmdb_id, 36976.73-37349.750001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 36976.73-37349.750001 s.
```

<!-- signal: duration, 36976.73-37349.750001 s, 262144 values -->
![duration](signal-226-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 36976.73-37349.750001 s.
```

<!-- signal: parent_id, 36976.73-37349.750001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 36976.73-37349.750001 s.
```

<!-- signal: span_id, 36976.73-37349.750001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 36976.73-37349.750001 s.
```

<!-- signal: trace_id, 36976.73-37349.750001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 36976.73-37349.750001 s.
```

```text
        Source: part 00020
```

<!-- signal: cmdb_id, 37349.751-37759.331001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 37349.751-37759.331001 s.
```

<!-- signal: duration, 37349.751-37759.331001 s, 262144 values -->
![duration](signal-231-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 37349.751-37759.331001 s.
```

<!-- signal: parent_id, 37349.751-37759.331001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 37349.751-37759.331001 s.
```

<!-- signal: span_id, 37349.751-37759.331001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 37349.751-37759.331001 s.
```

<!-- signal: trace_id, 37349.751-37759.331001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 37349.751-37759.331001 s.
```

```text
        Source: part 00021
```

<!-- signal: cmdb_id, 37759.331-38231.714001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 37759.331-38231.714001 s.
```

<!-- signal: duration, 37759.331-38231.714001 s, 262144 values -->
![duration](signal-236-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 37759.331-38231.714001 s.
```

<!-- signal: parent_id, 37759.331-38231.714001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 37759.331-38231.714001 s.
```

<!-- signal: span_id, 37759.331-38231.714001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 37759.331-38231.714001 s.
```

<!-- signal: trace_id, 37759.331-38231.714001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 37759.331-38231.714001 s.
```

```text
        Source: part 00022
```

<!-- signal: cmdb_id, 38231.714-38630.418001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 38231.714-38630.418001 s.
```

<!-- signal: duration, 38231.714-38630.418001 s, 262144 values -->
![duration](signal-241-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 38231.714-38630.418001 s.
```

<!-- signal: parent_id, 38231.714-38630.418001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 38231.714-38630.418001 s.
```

<!-- signal: span_id, 38231.714-38630.418001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 38231.714-38630.418001 s.
```

<!-- signal: trace_id, 38231.714-38630.418001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 38231.714-38630.418001 s.
```

```text
        Source: part 00023
```

<!-- signal: cmdb_id, 38630.418-39012.123001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 38630.418-39012.123001 s.
```

<!-- signal: duration, 38630.418-39012.123001 s, 262144 values -->
![duration](signal-246-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 38630.418-39012.123001 s.
```

<!-- signal: parent_id, 38630.418-39012.123001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 38630.418-39012.123001 s.
```

<!-- signal: span_id, 38630.418-39012.123001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 38630.418-39012.123001 s.
```

<!-- signal: trace_id, 38630.418-39012.123001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 38630.418-39012.123001 s.
```

```text
        Source: part 00024
```

<!-- signal: cmdb_id, 39012.124-39405.838001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 39012.124-39405.838001 s.
```

<!-- signal: duration, 39012.124-39405.838001 s, 262144 values -->
![duration](signal-251-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 39012.124-39405.838001 s.
```

<!-- signal: parent_id, 39012.124-39405.838001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 39012.124-39405.838001 s.
```

<!-- signal: span_id, 39012.124-39405.838001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 39012.124-39405.838001 s.
```

<!-- signal: trace_id, 39012.124-39405.838001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 39012.124-39405.838001 s.
```

```text
        Source: part 00025
```

<!-- signal: cmdb_id, 39405.839-39828.286001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 39405.839-39828.286001 s.
```

<!-- signal: duration, 39405.839-39828.286001 s, 262144 values -->
![duration](signal-256-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 39405.839-39828.286001 s.
```

<!-- signal: parent_id, 39405.839-39828.286001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 39405.839-39828.286001 s.
```

<!-- signal: span_id, 39405.839-39828.286001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 39405.839-39828.286001 s.
```

<!-- signal: trace_id, 39405.839-39828.286001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 39405.839-39828.286001 s.
```

```text
        Source: part 00026
```

<!-- signal: cmdb_id, 39828.289-40235.690001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 39828.289-40235.690001 s.
```

<!-- signal: duration, 39828.289-40235.690001 s, 262144 values -->
![duration](signal-261-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 39828.289-40235.690001 s.
```

<!-- signal: parent_id, 39828.289-40235.690001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 39828.289-40235.690001 s.
```

<!-- signal: span_id, 39828.289-40235.690001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 39828.289-40235.690001 s.
```

<!-- signal: trace_id, 39828.289-40235.690001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 39828.289-40235.690001 s.
```

```text
        Source: part 00027
```

<!-- signal: cmdb_id, 40235.691-40677.835001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 40235.691-40677.835001 s.
```

<!-- signal: duration, 40235.691-40677.835001 s, 262144 values -->
![duration](signal-266-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 40235.691-40677.835001 s.
```

<!-- signal: parent_id, 40235.691-40677.835001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 40235.691-40677.835001 s.
```

<!-- signal: span_id, 40235.691-40677.835001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 40235.691-40677.835001 s.
```

<!-- signal: trace_id, 40235.691-40677.835001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 40235.691-40677.835001 s.
```

```text
        Source: part 00028
```

<!-- signal: cmdb_id, 40677.835-41109.047001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 40677.835-41109.047001 s.
```

<!-- signal: duration, 40677.835-41109.047001 s, 262144 values -->
![duration](signal-271-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 40677.835-41109.047001 s.
```

<!-- signal: parent_id, 40677.835-41109.047001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 40677.835-41109.047001 s.
```

<!-- signal: span_id, 40677.835-41109.047001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 40677.835-41109.047001 s.
```

<!-- signal: trace_id, 40677.835-41109.047001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 40677.835-41109.047001 s.
```

```text
        Source: part 00029
```

<!-- signal: cmdb_id, 41109.047-41584.685001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 41109.047-41584.685001 s.
```

<!-- signal: duration, 41109.047-41584.685001 s, 262144 values -->
![duration](signal-276-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 41109.047-41584.685001 s.
```

<!-- signal: parent_id, 41109.047-41584.685001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 41109.047-41584.685001 s.
```

<!-- signal: span_id, 41109.047-41584.685001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 41109.047-41584.685001 s.
```

<!-- signal: trace_id, 41109.047-41584.685001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 41109.047-41584.685001 s.
```

```text
        Source: part 00030
```

<!-- signal: cmdb_id, 41584.686-42276.776001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 41584.686-42276.776001 s.
```

<!-- signal: duration, 41584.686-42276.776001 s, 262144 values -->
![duration](signal-281-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 41584.686-42276.776001 s.
```

<!-- signal: parent_id, 41584.686-42276.776001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 41584.686-42276.776001 s.
```

<!-- signal: span_id, 41584.686-42276.776001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 41584.686-42276.776001 s.
```

<!-- signal: trace_id, 41584.686-42276.776001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 41584.686-42276.776001 s.
```

```text
        Source: part 00031
```

<!-- signal: cmdb_id, 42276.777-42789.339001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 42276.777-42789.339001 s.
```

<!-- signal: duration, 42276.777-42789.339001 s, 262144 values -->
![duration](signal-286-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 42276.777-42789.339001 s.
```

<!-- signal: parent_id, 42276.777-42789.339001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 42276.777-42789.339001 s.
```

<!-- signal: span_id, 42276.777-42789.339001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 42276.777-42789.339001 s.
```

<!-- signal: trace_id, 42276.777-42789.339001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 42276.777-42789.339001 s.
```

```text
        Source: part 00032
```

<!-- signal: cmdb_id, 42789.34-43399.268001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 42789.34-43399.268001 s.
```

<!-- signal: duration, 42789.34-43399.268001 s, 262144 values -->
![duration](signal-291-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 42789.34-43399.268001 s.
```

<!-- signal: parent_id, 42789.34-43399.268001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 42789.34-43399.268001 s.
```

<!-- signal: span_id, 42789.34-43399.268001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 42789.34-43399.268001 s.
```

<!-- signal: trace_id, 42789.34-43399.268001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 42789.34-43399.268001 s.
```

```text
        Source: part 00033
```

<!-- signal: cmdb_id, 43399.268-44035.718001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 43399.268-44035.718001 s.
```

<!-- signal: duration, 43399.268-44035.718001 s, 262144 values -->
![duration](signal-296-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 43399.268-44035.718001 s.
```

<!-- signal: parent_id, 43399.268-44035.718001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 43399.268-44035.718001 s.
```

<!-- signal: span_id, 43399.268-44035.718001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 43399.268-44035.718001 s.
```

<!-- signal: trace_id, 43399.268-44035.718001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 43399.268-44035.718001 s.
```

```text
        Source: part 00034
```

<!-- signal: cmdb_id, 44035.719-44625.731001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 44035.719-44625.731001 s.
```

<!-- signal: duration, 44035.719-44625.731001 s, 262144 values -->
![duration](signal-301-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 44035.719-44625.731001 s.
```

<!-- signal: parent_id, 44035.719-44625.731001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 44035.719-44625.731001 s.
```

<!-- signal: span_id, 44035.719-44625.731001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 44035.719-44625.731001 s.
```

<!-- signal: trace_id, 44035.719-44625.731001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 44035.719-44625.731001 s.
```

```text
        Source: part 00035
```

<!-- signal: cmdb_id, 44625.731-45212.778001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 44625.731-45212.778001 s.
```

<!-- signal: duration, 44625.731-45212.778001 s, 262144 values -->
![duration](signal-306-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 44625.731-45212.778001 s.
```

<!-- signal: parent_id, 44625.731-45212.778001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 44625.731-45212.778001 s.
```

<!-- signal: span_id, 44625.731-45212.778001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 44625.731-45212.778001 s.
```

<!-- signal: trace_id, 44625.731-45212.778001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 44625.731-45212.778001 s.
```

```text
        Source: part 00036
```

<!-- signal: cmdb_id, 45212.778-45792.428001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 45212.778-45792.428001 s.
```

<!-- signal: duration, 45212.778-45792.428001 s, 262144 values -->
![duration](signal-311-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 45212.778-45792.428001 s.
```

<!-- signal: parent_id, 45212.778-45792.428001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 45212.778-45792.428001 s.
```

<!-- signal: span_id, 45212.778-45792.428001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 45212.778-45792.428001 s.
```

<!-- signal: trace_id, 45212.778-45792.428001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 45212.778-45792.428001 s.
```

```text
        Source: part 00037
```

<!-- signal: cmdb_id, 45792.429-46415.626001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 45792.429-46415.626001 s.
```

<!-- signal: duration, 45792.429-46415.626001 s, 262144 values -->
![duration](signal-316-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 45792.429-46415.626001 s.
```

<!-- signal: parent_id, 45792.429-46415.626001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 45792.429-46415.626001 s.
```

<!-- signal: span_id, 45792.429-46415.626001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 45792.429-46415.626001 s.
```

<!-- signal: trace_id, 45792.429-46415.626001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 45792.429-46415.626001 s.
```

```text
        Source: part 00038
```

<!-- signal: cmdb_id, 46415.626-46950.679001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 46415.626-46950.679001 s.
```

<!-- signal: duration, 46415.626-46950.679001 s, 262144 values -->
![duration](signal-321-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 46415.626-46950.679001 s.
```

<!-- signal: parent_id, 46415.626-46950.679001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 46415.626-46950.679001 s.
```

<!-- signal: span_id, 46415.626-46950.679001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 46415.626-46950.679001 s.
```

<!-- signal: trace_id, 46415.626-46950.679001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 46415.626-46950.679001 s.
```

```text
        Source: part 00039
```

<!-- signal: cmdb_id, 46950.681-47572.158001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 46950.681-47572.158001 s.
```

<!-- signal: duration, 46950.681-47572.158001 s, 262144 values -->
![duration](signal-326-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 46950.681-47572.158001 s.
```

<!-- signal: parent_id, 46950.681-47572.158001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 46950.681-47572.158001 s.
```

<!-- signal: span_id, 46950.681-47572.158001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 46950.681-47572.158001 s.
```

<!-- signal: trace_id, 46950.681-47572.158001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 46950.681-47572.158001 s.
```

```text
        Source: part 00040
```

<!-- signal: cmdb_id, 47572.158-48463.347001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 47572.158-48463.347001 s.
```

<!-- signal: duration, 47572.158-48463.347001 s, 262144 values -->
![duration](signal-331-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 47572.158-48463.347001 s.
```

<!-- signal: parent_id, 47572.158-48463.347001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 47572.158-48463.347001 s.
```

<!-- signal: span_id, 47572.158-48463.347001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 47572.158-48463.347001 s.
```

<!-- signal: trace_id, 47572.158-48463.347001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 47572.158-48463.347001 s.
```

```text
        Source: part 00041
```

<!-- signal: cmdb_id, 48463.36-49062.932001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 48463.36-49062.932001 s.
```

<!-- signal: duration, 48463.36-49062.932001 s, 262144 values -->
![duration](signal-336-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 48463.36-49062.932001 s.
```

<!-- signal: parent_id, 48463.36-49062.932001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 48463.36-49062.932001 s.
```

<!-- signal: span_id, 48463.36-49062.932001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 48463.36-49062.932001 s.
```

<!-- signal: trace_id, 48463.36-49062.932001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 48463.36-49062.932001 s.
```

```text
        Source: part 00042
```

<!-- signal: cmdb_id, 49062.933-49663.832001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 49062.933-49663.832001 s.
```

<!-- signal: duration, 49062.933-49663.832001 s, 262144 values -->
![duration](signal-341-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 49062.933-49663.832001 s.
```

<!-- signal: parent_id, 49062.933-49663.832001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 49062.933-49663.832001 s.
```

<!-- signal: span_id, 49062.933-49663.832001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 49062.933-49663.832001 s.
```

<!-- signal: trace_id, 49062.933-49663.832001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 49062.933-49663.832001 s.
```

```text
        Source: part 00043
```

<!-- signal: cmdb_id, 49663.833-50227.158001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 49663.833-50227.158001 s.
```

<!-- signal: duration, 49663.833-50227.158001 s, 262144 values -->
![duration](signal-346-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 49663.833-50227.158001 s.
```

<!-- signal: parent_id, 49663.833-50227.158001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 49663.833-50227.158001 s.
```

<!-- signal: span_id, 49663.833-50227.158001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 49663.833-50227.158001 s.
```

<!-- signal: trace_id, 49663.833-50227.158001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 49663.833-50227.158001 s.
```

```text
        Source: part 00044
```

<!-- signal: cmdb_id, 50227.158-50731.582001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 50227.158-50731.582001 s.
```

<!-- signal: duration, 50227.158-50731.582001 s, 262144 values -->
![duration](signal-351-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 50227.158-50731.582001 s.
```

<!-- signal: parent_id, 50227.158-50731.582001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 50227.158-50731.582001 s.
```

<!-- signal: span_id, 50227.158-50731.582001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 50227.158-50731.582001 s.
```

<!-- signal: trace_id, 50227.158-50731.582001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 50227.158-50731.582001 s.
```

```text
        Source: part 00045
```

<!-- signal: cmdb_id, 50731.582-51206.702001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 50731.582-51206.702001 s.
```

<!-- signal: duration, 50731.582-51206.702001 s, 262144 values -->
![duration](signal-356-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 50731.582-51206.702001 s.
```

<!-- signal: parent_id, 50731.582-51206.702001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 50731.582-51206.702001 s.
```

<!-- signal: span_id, 50731.582-51206.702001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 50731.582-51206.702001 s.
```

<!-- signal: trace_id, 50731.582-51206.702001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 50731.582-51206.702001 s.
```

```text
        Source: part 00046
```

<!-- signal: cmdb_id, 51206.702-51641.536001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 51206.702-51641.536001 s.
```

<!-- signal: duration, 51206.702-51641.536001 s, 262144 values -->
![duration](signal-361-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 51206.702-51641.536001 s.
```

<!-- signal: parent_id, 51206.702-51641.536001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 51206.702-51641.536001 s.
```

<!-- signal: span_id, 51206.702-51641.536001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 51206.702-51641.536001 s.
```

<!-- signal: trace_id, 51206.702-51641.536001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 51206.702-51641.536001 s.
```

```text
        Source: part 00047
```

<!-- signal: cmdb_id, 51641.537-52051.258001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 51641.537-52051.258001 s.
```

<!-- signal: duration, 51641.537-52051.258001 s, 262144 values -->
![duration](signal-366-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 51641.537-52051.258001 s.
```

<!-- signal: parent_id, 51641.537-52051.258001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 51641.537-52051.258001 s.
```

<!-- signal: span_id, 51641.537-52051.258001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 51641.537-52051.258001 s.
```

<!-- signal: trace_id, 51641.537-52051.258001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 51641.537-52051.258001 s.
```

```text
        Source: part 00048
```

<!-- signal: cmdb_id, 52051.26-52474.946001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 52051.26-52474.946001 s.
```

<!-- signal: duration, 52051.26-52474.946001 s, 262144 values -->
![duration](signal-371-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 52051.26-52474.946001 s.
```

<!-- signal: parent_id, 52051.26-52474.946001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 52051.26-52474.946001 s.
```

<!-- signal: span_id, 52051.26-52474.946001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 52051.26-52474.946001 s.
```

<!-- signal: trace_id, 52051.26-52474.946001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 52051.26-52474.946001 s.
```

```text
        Source: part 00049
```

<!-- signal: cmdb_id, 52474.946-52920.576001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 52474.946-52920.576001 s.
```

<!-- signal: duration, 52474.946-52920.576001 s, 262144 values -->
![duration](signal-376-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 52474.946-52920.576001 s.
```

<!-- signal: parent_id, 52474.946-52920.576001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 52474.946-52920.576001 s.
```

<!-- signal: span_id, 52474.946-52920.576001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 52474.946-52920.576001 s.
```

<!-- signal: trace_id, 52474.946-52920.576001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 52474.946-52920.576001 s.
```

```text
        Source: part 00050
```

<!-- signal: cmdb_id, 52920.577-53327.247001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 52920.577-53327.247001 s.
```

<!-- signal: duration, 52920.577-53327.247001 s, 262144 values -->
![duration](signal-381-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 52920.577-53327.247001 s.
```

<!-- signal: parent_id, 52920.577-53327.247001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 52920.577-53327.247001 s.
```

<!-- signal: span_id, 52920.577-53327.247001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 52920.577-53327.247001 s.
```

<!-- signal: trace_id, 52920.577-53327.247001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 52920.577-53327.247001 s.
```

```text
        Source: part 00051
```

<!-- signal: cmdb_id, 53327.248-53765.228001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 53327.248-53765.228001 s.
```

<!-- signal: duration, 53327.248-53765.228001 s, 262144 values -->
![duration](signal-386-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 53327.248-53765.228001 s.
```

<!-- signal: parent_id, 53327.248-53765.228001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 53327.248-53765.228001 s.
```

<!-- signal: span_id, 53327.248-53765.228001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 53327.248-53765.228001 s.
```

<!-- signal: trace_id, 53327.248-53765.228001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 53327.248-53765.228001 s.
```

```text
        Source: part 00052
```

<!-- signal: cmdb_id, 53765.228-54158.479001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 53765.228-54158.479001 s.
```

<!-- signal: duration, 53765.228-54158.479001 s, 262144 values -->
![duration](signal-391-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 53765.228-54158.479001 s.
```

<!-- signal: parent_id, 53765.228-54158.479001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 53765.228-54158.479001 s.
```

<!-- signal: span_id, 53765.228-54158.479001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 53765.228-54158.479001 s.
```

<!-- signal: trace_id, 53765.228-54158.479001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 53765.228-54158.479001 s.
```

```text
        Source: part 00053
```

<!-- signal: cmdb_id, 54158.48-54548.868001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 54158.48-54548.868001 s.
```

<!-- signal: duration, 54158.48-54548.868001 s, 262144 values -->
![duration](signal-396-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 54158.48-54548.868001 s.
```

<!-- signal: parent_id, 54158.48-54548.868001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 54158.48-54548.868001 s.
```

<!-- signal: span_id, 54158.48-54548.868001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 54158.48-54548.868001 s.
```

<!-- signal: trace_id, 54158.48-54548.868001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 54158.48-54548.868001 s.
```

```text
        Source: part 00054
```

<!-- signal: cmdb_id, 54548.868-55009.467001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 54548.868-55009.467001 s.
```

<!-- signal: duration, 54548.868-55009.467001 s, 262144 values -->
![duration](signal-401-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 54548.868-55009.467001 s.
```

<!-- signal: parent_id, 54548.868-55009.467001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 54548.868-55009.467001 s.
```

<!-- signal: span_id, 54548.868-55009.467001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 54548.868-55009.467001 s.
```

<!-- signal: trace_id, 54548.868-55009.467001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 54548.868-55009.467001 s.
```

```text
        Source: part 00055
```

<!-- signal: cmdb_id, 55009.467-55396.851001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 55009.467-55396.851001 s.
```

<!-- signal: duration, 55009.467-55396.851001 s, 262144 values -->
![duration](signal-406-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 55009.467-55396.851001 s.
```

<!-- signal: parent_id, 55009.467-55396.851001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 55009.467-55396.851001 s.
```

<!-- signal: span_id, 55009.467-55396.851001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 55009.467-55396.851001 s.
```

<!-- signal: trace_id, 55009.467-55396.851001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 55009.467-55396.851001 s.
```

```text
        Source: part 00056
```

<!-- signal: cmdb_id, 55396.852-55809.492001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 55396.852-55809.492001 s.
```

<!-- signal: duration, 55396.852-55809.492001 s, 262144 values -->
![duration](signal-411-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 55396.852-55809.492001 s.
```

<!-- signal: parent_id, 55396.852-55809.492001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 55396.852-55809.492001 s.
```

<!-- signal: span_id, 55396.852-55809.492001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 55396.852-55809.492001 s.
```

<!-- signal: trace_id, 55396.852-55809.492001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 55396.852-55809.492001 s.
```

```text
        Source: part 00057
```

<!-- signal: cmdb_id, 55809.492-56170.700001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 55809.492-56170.700001 s.
```

<!-- signal: duration, 55809.492-56170.700001 s, 262144 values -->
![duration](signal-416-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 55809.492-56170.700001 s.
```

<!-- signal: parent_id, 55809.492-56170.700001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 55809.492-56170.700001 s.
```

<!-- signal: span_id, 55809.492-56170.700001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 55809.492-56170.700001 s.
```

<!-- signal: trace_id, 55809.492-56170.700001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 55809.492-56170.700001 s.
```

```text
        Source: part 00058
```

<!-- signal: cmdb_id, 56170.701-56579.400001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 56170.701-56579.400001 s.
```

<!-- signal: duration, 56170.701-56579.400001 s, 262144 values -->
![duration](signal-421-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 56170.701-56579.400001 s.
```

<!-- signal: parent_id, 56170.701-56579.400001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 56170.701-56579.400001 s.
```

<!-- signal: span_id, 56170.701-56579.400001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 56170.701-56579.400001 s.
```

<!-- signal: trace_id, 56170.701-56579.400001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 56170.701-56579.400001 s.
```

```text
        Source: part 00059
```

<!-- signal: cmdb_id, 56579.4-57034.093001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 56579.4-57034.093001 s.
```

<!-- signal: duration, 56579.4-57034.093001 s, 262144 values -->
![duration](signal-426-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 56579.4-57034.093001 s.
```

<!-- signal: parent_id, 56579.4-57034.093001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 56579.4-57034.093001 s.
```

<!-- signal: span_id, 56579.4-57034.093001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 56579.4-57034.093001 s.
```

<!-- signal: trace_id, 56579.4-57034.093001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 56579.4-57034.093001 s.
```

```text
        Source: part 00060
```

<!-- signal: cmdb_id, 57034.094-57493.764001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 57034.094-57493.764001 s.
```

<!-- signal: duration, 57034.094-57493.764001 s, 262144 values -->
![duration](signal-431-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 57034.094-57493.764001 s.
```

<!-- signal: parent_id, 57034.094-57493.764001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 57034.094-57493.764001 s.
```

<!-- signal: span_id, 57034.094-57493.764001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 57034.094-57493.764001 s.
```

<!-- signal: trace_id, 57034.094-57493.764001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 57034.094-57493.764001 s.
```

```text
        Source: part 00061
```

<!-- signal: cmdb_id, 57493.765-57951.458001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 57493.765-57951.458001 s.
```

<!-- signal: duration, 57493.765-57951.458001 s, 262144 values -->
![duration](signal-436-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 57493.765-57951.458001 s.
```

<!-- signal: parent_id, 57493.765-57951.458001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 57493.765-57951.458001 s.
```

<!-- signal: span_id, 57493.765-57951.458001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 57493.765-57951.458001 s.
```

<!-- signal: trace_id, 57493.765-57951.458001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 57493.765-57951.458001 s.
```

```text
        Source: part 00062
```

<!-- signal: cmdb_id, 57951.459-58427.055001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 57951.459-58427.055001 s.
```

<!-- signal: duration, 57951.459-58427.055001 s, 262144 values -->
![duration](signal-441-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 57951.459-58427.055001 s.
```

<!-- signal: parent_id, 57951.459-58427.055001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 57951.459-58427.055001 s.
```

<!-- signal: span_id, 57951.459-58427.055001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 57951.459-58427.055001 s.
```

<!-- signal: trace_id, 57951.459-58427.055001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 57951.459-58427.055001 s.
```

```text
        Source: part 00063
```

<!-- signal: cmdb_id, 58427.055-58895.216001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 58427.055-58895.216001 s.
```

<!-- signal: duration, 58427.055-58895.216001 s, 262144 values -->
![duration](signal-446-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 58427.055-58895.216001 s.
```

<!-- signal: parent_id, 58427.055-58895.216001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 58427.055-58895.216001 s.
```

<!-- signal: span_id, 58427.055-58895.216001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 58427.055-58895.216001 s.
```

<!-- signal: trace_id, 58427.055-58895.216001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 58427.055-58895.216001 s.
```

```text
        Source: part 00064
```

<!-- signal: cmdb_id, 58895.243-59427.080001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 58895.243-59427.080001 s.
```

<!-- signal: duration, 58895.243-59427.080001 s, 262144 values -->
![duration](signal-451-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 58895.243-59427.080001 s.
```

<!-- signal: parent_id, 58895.243-59427.080001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 58895.243-59427.080001 s.
```

<!-- signal: span_id, 58895.243-59427.080001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 58895.243-59427.080001 s.
```

<!-- signal: trace_id, 58895.243-59427.080001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 58895.243-59427.080001 s.
```

```text
        Source: part 00065
```

<!-- signal: cmdb_id, 59427.08-59906.061001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 59427.08-59906.061001 s.
```

<!-- signal: duration, 59427.08-59906.061001 s, 262144 values -->
![duration](signal-456-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 59427.08-59906.061001 s.
```

<!-- signal: parent_id, 59427.08-59906.061001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 59427.08-59906.061001 s.
```

<!-- signal: span_id, 59427.08-59906.061001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 59427.08-59906.061001 s.
```

<!-- signal: trace_id, 59427.08-59906.061001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 59427.08-59906.061001 s.
```

```text
        Source: part 00066
```

<!-- signal: cmdb_id, 59906.062-60390.996001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 59906.062-60390.996001 s.
```

<!-- signal: duration, 59906.062-60390.996001 s, 262144 values -->
![duration](signal-461-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 59906.062-60390.996001 s.
```

<!-- signal: parent_id, 59906.062-60390.996001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 59906.062-60390.996001 s.
```

<!-- signal: span_id, 59906.062-60390.996001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 59906.062-60390.996001 s.
```

<!-- signal: trace_id, 59906.062-60390.996001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 59906.062-60390.996001 s.
```

```text
        Source: part 00067
```

<!-- signal: cmdb_id, 60390.996-60846.106001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 60390.996-60846.106001 s.
```

<!-- signal: duration, 60390.996-60846.106001 s, 262144 values -->
![duration](signal-466-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 60390.996-60846.106001 s.
```

<!-- signal: parent_id, 60390.996-60846.106001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 60390.996-60846.106001 s.
```

<!-- signal: span_id, 60390.996-60846.106001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 60390.996-60846.106001 s.
```

<!-- signal: trace_id, 60390.996-60846.106001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 60390.996-60846.106001 s.
```

```text
        Source: part 00068
```

<!-- signal: cmdb_id, 60846.107-61307.994001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 60846.107-61307.994001 s.
```

<!-- signal: duration, 60846.107-61307.994001 s, 262144 values -->
![duration](signal-471-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 60846.107-61307.994001 s.
```

<!-- signal: parent_id, 60846.107-61307.994001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 60846.107-61307.994001 s.
```

<!-- signal: span_id, 60846.107-61307.994001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 60846.107-61307.994001 s.
```

<!-- signal: trace_id, 60846.107-61307.994001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 60846.107-61307.994001 s.
```

```text
        Source: part 00069
```

<!-- signal: cmdb_id, 61307.995-61731.736001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 61307.995-61731.736001 s.
```

<!-- signal: duration, 61307.995-61731.736001 s, 262144 values -->
![duration](signal-476-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 61307.995-61731.736001 s.
```

<!-- signal: parent_id, 61307.995-61731.736001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 61307.995-61731.736001 s.
```

<!-- signal: span_id, 61307.995-61731.736001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 61307.995-61731.736001 s.
```

<!-- signal: trace_id, 61307.995-61731.736001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 61307.995-61731.736001 s.
```

```text
        Source: part 00070
```

<!-- signal: cmdb_id, 61731.737-62260.802001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 61731.737-62260.802001 s.
```

<!-- signal: duration, 61731.737-62260.802001 s, 262144 values -->
![duration](signal-481-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 61731.737-62260.802001 s.
```

<!-- signal: parent_id, 61731.737-62260.802001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 61731.737-62260.802001 s.
```

<!-- signal: span_id, 61731.737-62260.802001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 61731.737-62260.802001 s.
```

<!-- signal: trace_id, 61731.737-62260.802001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 61731.737-62260.802001 s.
```

```text
        Source: part 00071
```

<!-- signal: cmdb_id, 62260.803-62790.186001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 62260.803-62790.186001 s.
```

<!-- signal: duration, 62260.803-62790.186001 s, 262144 values -->
![duration](signal-486-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 62260.803-62790.186001 s.
```

<!-- signal: parent_id, 62260.803-62790.186001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 62260.803-62790.186001 s.
```

<!-- signal: span_id, 62260.803-62790.186001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 62260.803-62790.186001 s.
```

<!-- signal: trace_id, 62260.803-62790.186001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 62260.803-62790.186001 s.
```

```text
        Source: part 00072
```

<!-- signal: cmdb_id, 62790.186-63283.846001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 62790.186-63283.846001 s.
```

<!-- signal: duration, 62790.186-63283.846001 s, 262144 values -->
![duration](signal-491-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 62790.186-63283.846001 s.
```

<!-- signal: parent_id, 62790.186-63283.846001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 62790.186-63283.846001 s.
```

<!-- signal: span_id, 62790.186-63283.846001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 62790.186-63283.846001 s.
```

<!-- signal: trace_id, 62790.186-63283.846001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 62790.186-63283.846001 s.
```

```text
        Source: part 00073
```

<!-- signal: cmdb_id, 63283.847-63987.900001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 63283.847-63987.900001 s.
```

<!-- signal: duration, 63283.847-63987.900001 s, 262144 values -->
![duration](signal-496-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 63283.847-63987.900001 s.
```

<!-- signal: parent_id, 63283.847-63987.900001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 63283.847-63987.900001 s.
```

<!-- signal: span_id, 63283.847-63987.900001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 63283.847-63987.900001 s.
```

<!-- signal: trace_id, 63283.847-63987.900001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 63283.847-63987.900001 s.
```

```text
        Source: part 00074
```

<!-- signal: cmdb_id, 63987.9-64669.134001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 63987.9-64669.134001 s.
```

<!-- signal: duration, 63987.9-64669.134001 s, 262144 values -->
![duration](signal-501-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 63987.9-64669.134001 s.
```

<!-- signal: parent_id, 63987.9-64669.134001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 63987.9-64669.134001 s.
```

<!-- signal: span_id, 63987.9-64669.134001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 63987.9-64669.134001 s.
```

<!-- signal: trace_id, 63987.9-64669.134001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 63987.9-64669.134001 s.
```

```text
        Source: part 00075
```

<!-- signal: cmdb_id, 64669.135-65359.048001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 64669.135-65359.048001 s.
```

<!-- signal: duration, 64669.135-65359.048001 s, 262144 values -->
![duration](signal-506-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 64669.135-65359.048001 s.
```

<!-- signal: parent_id, 64669.135-65359.048001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 64669.135-65359.048001 s.
```

<!-- signal: span_id, 64669.135-65359.048001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 64669.135-65359.048001 s.
```

<!-- signal: trace_id, 64669.135-65359.048001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 64669.135-65359.048001 s.
```

```text
        Source: part 00076
```

<!-- signal: cmdb_id, 65359.049-66085.037001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 65359.049-66085.037001 s.
```

<!-- signal: duration, 65359.049-66085.037001 s, 262144 values -->
![duration](signal-511-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 65359.049-66085.037001 s.
```

<!-- signal: parent_id, 65359.049-66085.037001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 65359.049-66085.037001 s.
```

<!-- signal: span_id, 65359.049-66085.037001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 65359.049-66085.037001 s.
```

<!-- signal: trace_id, 65359.049-66085.037001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 65359.049-66085.037001 s.
```

```text
        Source: part 00077
```

<!-- signal: cmdb_id, 66085.037-66976.922001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 66085.037-66976.922001 s.
```

<!-- signal: duration, 66085.037-66976.922001 s, 262144 values -->
![duration](signal-516-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 66085.037-66976.922001 s.
```

<!-- signal: parent_id, 66085.037-66976.922001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 66085.037-66976.922001 s.
```

<!-- signal: span_id, 66085.037-66976.922001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 66085.037-66976.922001 s.
```

<!-- signal: trace_id, 66085.037-66976.922001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 66085.037-66976.922001 s.
```

```text
        Source: part 00078
```

<!-- signal: cmdb_id, 66976.922-67834.804001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 66976.922-67834.804001 s.
```

<!-- signal: duration, 66976.922-67834.804001 s, 262144 values -->
![duration](signal-521-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 66976.922-67834.804001 s.
```

<!-- signal: parent_id, 66976.922-67834.804001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 66976.922-67834.804001 s.
```

<!-- signal: span_id, 66976.922-67834.804001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 66976.922-67834.804001 s.
```

<!-- signal: trace_id, 66976.922-67834.804001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 66976.922-67834.804001 s.
```

```text
        Source: part 00079
```

<!-- signal: cmdb_id, 67834.804-68671.918001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 67834.804-68671.918001 s.
```

<!-- signal: duration, 67834.804-68671.918001 s, 262144 values -->
![duration](signal-526-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 67834.804-68671.918001 s.
```

<!-- signal: parent_id, 67834.804-68671.918001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 67834.804-68671.918001 s.
```

<!-- signal: span_id, 67834.804-68671.918001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 67834.804-68671.918001 s.
```

<!-- signal: trace_id, 67834.804-68671.918001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 67834.804-68671.918001 s.
```

```text
        Source: part 00080
```

<!-- signal: cmdb_id, 68671.918-69635.869001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 68671.918-69635.869001 s.
```

<!-- signal: duration, 68671.918-69635.869001 s, 262144 values -->
![duration](signal-531-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 68671.918-69635.869001 s.
```

<!-- signal: parent_id, 68671.918-69635.869001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 68671.918-69635.869001 s.
```

<!-- signal: span_id, 68671.918-69635.869001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 68671.918-69635.869001 s.
```

<!-- signal: trace_id, 68671.918-69635.869001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 68671.918-69635.869001 s.
```

```text
        Source: part 00081
```

<!-- signal: cmdb_id, 69635.87-70475.745001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 69635.87-70475.745001 s.
```

<!-- signal: duration, 69635.87-70475.745001 s, 262144 values -->
![duration](signal-536-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 69635.87-70475.745001 s.
```

<!-- signal: parent_id, 69635.87-70475.745001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 69635.87-70475.745001 s.
```

<!-- signal: span_id, 69635.87-70475.745001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 69635.87-70475.745001 s.
```

<!-- signal: trace_id, 69635.87-70475.745001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 69635.87-70475.745001 s.
```

```text
        Source: part 00082
```

<!-- signal: cmdb_id, 70475.75-71497.788001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 70475.75-71497.788001 s.
```

<!-- signal: duration, 70475.75-71497.788001 s, 262144 values -->
![duration](signal-541-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 70475.75-71497.788001 s.
```

<!-- signal: parent_id, 70475.75-71497.788001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 70475.75-71497.788001 s.
```

<!-- signal: span_id, 70475.75-71497.788001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 70475.75-71497.788001 s.
```

<!-- signal: trace_id, 70475.75-71497.788001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 70475.75-71497.788001 s.
```

```text
        Source: part 00083
```

<!-- signal: cmdb_id, 71497.788-72448.202001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 71497.788-72448.202001 s.
```

<!-- signal: duration, 71497.788-72448.202001 s, 262144 values -->
![duration](signal-546-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 71497.788-72448.202001 s.
```

<!-- signal: parent_id, 71497.788-72448.202001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 71497.788-72448.202001 s.
```

<!-- signal: span_id, 71497.788-72448.202001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 71497.788-72448.202001 s.
```

<!-- signal: trace_id, 71497.788-72448.202001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 71497.788-72448.202001 s.
```

```text
        Source: part 00084
```

<!-- signal: cmdb_id, 72448.203-73338.467001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 72448.203-73338.467001 s.
```

<!-- signal: duration, 72448.203-73338.467001 s, 262144 values -->
![duration](signal-551-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 72448.203-73338.467001 s.
```

<!-- signal: parent_id, 72448.203-73338.467001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 72448.203-73338.467001 s.
```

<!-- signal: span_id, 72448.203-73338.467001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 72448.203-73338.467001 s.
```

<!-- signal: trace_id, 72448.203-73338.467001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 72448.203-73338.467001 s.
```

```text
        Source: part 00085
```

<!-- signal: cmdb_id, 73338.468-74248.158001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 73338.468-74248.158001 s.
```

<!-- signal: duration, 73338.468-74248.158001 s, 262144 values -->
![duration](signal-556-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 73338.468-74248.158001 s.
```

<!-- signal: parent_id, 73338.468-74248.158001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 73338.468-74248.158001 s.
```

<!-- signal: span_id, 73338.468-74248.158001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 73338.468-74248.158001 s.
```

<!-- signal: trace_id, 73338.468-74248.158001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 73338.468-74248.158001 s.
```

```text
        Source: part 00086
```

<!-- signal: cmdb_id, 74248.159-75237.043001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 74248.159-75237.043001 s.
```

<!-- signal: duration, 74248.159-75237.043001 s, 262144 values -->
![duration](signal-561-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 74248.159-75237.043001 s.
```

<!-- signal: parent_id, 74248.159-75237.043001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 74248.159-75237.043001 s.
```

<!-- signal: span_id, 74248.159-75237.043001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 74248.159-75237.043001 s.
```

<!-- signal: trace_id, 74248.159-75237.043001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 74248.159-75237.043001 s.
```

```text
        Source: part 00087
```

<!-- signal: cmdb_id, 75237.045-76201.447001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 75237.045-76201.447001 s.
```

<!-- signal: duration, 75237.045-76201.447001 s, 262144 values -->
![duration](signal-566-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 75237.045-76201.447001 s.
```

<!-- signal: parent_id, 75237.045-76201.447001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 75237.045-76201.447001 s.
```

<!-- signal: span_id, 75237.045-76201.447001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 75237.045-76201.447001 s.
```

<!-- signal: trace_id, 75237.045-76201.447001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 75237.045-76201.447001 s.
```

```text
        Source: part 00088
```

<!-- signal: cmdb_id, 76201.448-77273.276001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 76201.448-77273.276001 s.
```

<!-- signal: duration, 76201.448-77273.276001 s, 262144 values -->
![duration](signal-571-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 76201.448-77273.276001 s.
```

<!-- signal: parent_id, 76201.448-77273.276001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 76201.448-77273.276001 s.
```

<!-- signal: span_id, 76201.448-77273.276001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 76201.448-77273.276001 s.
```

<!-- signal: trace_id, 76201.448-77273.276001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 76201.448-77273.276001 s.
```

```text
        Source: part 00089
```

<!-- signal: cmdb_id, 77273.277-78277.351001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 77273.277-78277.351001 s.
```

<!-- signal: duration, 77273.277-78277.351001 s, 262144 values -->
![duration](signal-576-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 77273.277-78277.351001 s.
```

<!-- signal: parent_id, 77273.277-78277.351001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 77273.277-78277.351001 s.
```

<!-- signal: span_id, 77273.277-78277.351001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 77273.277-78277.351001 s.
```

<!-- signal: trace_id, 77273.277-78277.351001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 77273.277-78277.351001 s.
```

```text
        Source: part 00090
```

<!-- signal: cmdb_id, 78277.351-79590.058001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 78277.351-79590.058001 s.
```

<!-- signal: duration, 78277.351-79590.058001 s, 262144 values -->
![duration](signal-581-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 78277.351-79590.058001 s.
```

<!-- signal: parent_id, 78277.351-79590.058001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 78277.351-79590.058001 s.
```

<!-- signal: span_id, 78277.351-79590.058001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 78277.351-79590.058001 s.
```

<!-- signal: trace_id, 78277.351-79590.058001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 78277.351-79590.058001 s.
```

```text
        Source: part 00091
```

<!-- signal: cmdb_id, 79590.059-81254.876001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 79590.059-81254.876001 s.
```

<!-- signal: duration, 79590.059-81254.876001 s, 262144 values -->
![duration](signal-586-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 79590.059-81254.876001 s.
```

<!-- signal: parent_id, 79590.059-81254.876001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 79590.059-81254.876001 s.
```

<!-- signal: span_id, 79590.059-81254.876001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 79590.059-81254.876001 s.
```

<!-- signal: trace_id, 79590.059-81254.876001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 79590.059-81254.876001 s.
```

```text
        Source: part 00092
```

<!-- signal: cmdb_id, 81254.876-83418.130001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 81254.876-83418.130001 s.
```

<!-- signal: duration, 81254.876-83418.130001 s, 262144 values -->
![duration](signal-591-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 81254.876-83418.130001 s.
```

<!-- signal: parent_id, 81254.876-83418.130001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 81254.876-83418.130001 s.
```

<!-- signal: span_id, 81254.876-83418.130001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 81254.876-83418.130001 s.
```

<!-- signal: trace_id, 81254.876-83418.130001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 81254.876-83418.130001 s.
```

```text
        Source: part 00093
```

<!-- signal: cmdb_id, 83418.131-85979.937001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 83418.131-85979.937001 s.
```

<!-- signal: duration, 83418.131-85979.937001 s, 262144 values -->
![duration](signal-596-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 83418.131-85979.937001 s.
```

<!-- signal: parent_id, 83418.131-85979.937001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 83418.131-85979.937001 s.
```

<!-- signal: span_id, 83418.131-85979.937001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 83418.131-85979.937001 s.
```

<!-- signal: trace_id, 83418.131-85979.937001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 83418.131-85979.937001 s.
```

```text
        Source: part 00094
```

<!-- signal: cmdb_id, 85979.937-86459.810001 s, 56409 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 85979.937-86459.810001 s.
```

<!-- signal: duration, 85979.937-86459.810001 s, 56409 values -->
![duration](signal-601-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 85979.937-86459.810001 s.
```

<!-- signal: parent_id, 85979.937-86459.810001 s, 56409 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 85979.937-86459.810001 s.
```

<!-- signal: span_id, 85979.937-86459.810001 s, 56409 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 85979.937-86459.810001 s.
```

<!-- signal: trace_id, 85979.937-86459.810001 s, 56409 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 85979.937-86459.810001 s.
```

```text
During the specified time range of March 12, 2021, from 15:00 to 15:30, the system encountered a failure. The exact time of the root cause occurrence and the component responsible for the failure are currently unknown. Please identify the root cause occurrence datetime and the root cause component.
```

## Target

```text
{"1":{"root cause component":"MG01","root cause occurrence datetime":"2021-03-12 15:10:00"}}
```
