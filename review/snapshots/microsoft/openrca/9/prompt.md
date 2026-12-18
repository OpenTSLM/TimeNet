# microsoft/openrca@1.0.0 · Task 9 · AnswerTask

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
  incident_window (Thirty-minute incident interval stated in the source question.) (79200.372-81000.372 s)
  Source: logs
    Source: log_service.csv
      Source: cmdb_id=Tomcat01, log_name=catalina
        Source: part 00000
```

<!-- signal: log_id, 37286.372-37362.372001 s, 198 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 37286.372-37362.372001 s.
```

<!-- signal: value, 37286.372-37362.372001 s, 198 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 37286.372-37362.372001 s.
```

```text
      Source: cmdb_id=Tomcat01, log_name=gc
        Source: part 00000
```

<!-- signal: log_id, 1.372-68717.372001 s, 44960 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 1.372-68717.372001 s.
```

<!-- signal: value, 1.372-68717.372001 s, 44960 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 1.372-68717.372001 s.
```

```text
      Source: cmdb_id=Tomcat01, log_name=localhost
        Source: part 00000
```

<!-- signal: log_id, 37289.372-37362.372001 s, 19 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 37289.372-37362.372001 s.
```

<!-- signal: value, 37289.372-37362.372001 s, 19 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 37289.372-37362.372001 s.
```

```text
      Source: cmdb_id=Tomcat01, log_name=localhost_access_log
        Source: part 00000
```

<!-- signal: log_id, 0.372-68754.372001 s, 135181 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 0.372-68754.372001 s.
```

<!-- signal: value, 0.372-68754.372001 s, 135181 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 0.372-68754.372001 s.
```

```text
      Source: cmdb_id=Tomcat02, log_name=catalina
        Source: part 00000
```

<!-- signal: log_id, 37440.372-37519.372001 s, 220 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 37440.372-37519.372001 s.
```

<!-- signal: value, 37440.372-37519.372001 s, 220 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 37440.372-37519.372001 s.
```

```text
      Source: cmdb_id=Tomcat02, log_name=gc
        Source: part 00000
```

<!-- signal: log_id, 1.372-68707.372001 s, 43210 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 1.372-68707.372001 s.
```

<!-- signal: value, 1.372-68707.372001 s, 43210 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 1.372-68707.372001 s.
```

```text
      Source: cmdb_id=Tomcat02, log_name=localhost
        Source: part 00000
```

<!-- signal: log_id, 37442.372-37519.372001 s, 19 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 37442.372-37519.372001 s.
```

<!-- signal: value, 37442.372-37519.372001 s, 19 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 37442.372-37519.372001 s.
```

```text
      Source: cmdb_id=Tomcat02, log_name=localhost_access_log
        Source: part 00000
```

<!-- signal: log_id, 0.372-39792.372001 s, 38337 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 0.372-39792.372001 s.
```

<!-- signal: value, 0.372-39792.372001 s, 38337 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 0.372-39792.372001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 39792.372-68722.372001 s, 97186 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 39792.372-68722.372001 s.
```

<!-- signal: value, 39792.372-68722.372001 s, 97186 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 39792.372-68722.372001 s.
```

```text
      Source: cmdb_id=Tomcat03, log_name=catalina
        Source: part 00000
```

<!-- signal: log_id, 37519.372-37594.372001 s, 9618 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 37519.372-37594.372001 s.
```

<!-- signal: value, 37519.372-37594.372001 s, 9618 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 37519.372-37594.372001 s.
```

```text
      Source: cmdb_id=Tomcat03, log_name=gc
        Source: part 00000
```

<!-- signal: log_id, 38.372-68689.372001 s, 305 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 38.372-68689.372001 s.
```

<!-- signal: value, 38.372-68689.372001 s, 305 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 38.372-68689.372001 s.
```

```text
      Source: cmdb_id=Tomcat03, log_name=localhost
        Source: part 00000
```

<!-- signal: log_id, 37522.372-37594.372001 s, 517 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 37522.372-37594.372001 s.
```

<!-- signal: value, 37522.372-37594.372001 s, 517 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 37522.372-37594.372001 s.
```

```text
      Source: cmdb_id=Tomcat03, log_name=localhost_access_log
        Source: part 00000
```

<!-- signal: log_id, 0.372-68727.372001 s, 134503 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 0.372-68727.372001 s.
```

<!-- signal: value, 0.372-68727.372001 s, 134503 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 0.372-68727.372001 s.
```

```text
      Source: cmdb_id=Tomcat04, log_name=catalina
        Source: part 00000
```

<!-- signal: log_id, 37602.372-37670.372001 s, 226 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 37602.372-37670.372001 s.
```

<!-- signal: value, 37602.372-37670.372001 s, 226 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 37602.372-37670.372001 s.
```

```text
      Source: cmdb_id=Tomcat04, log_name=gc
        Source: part 00000
```

<!-- signal: log_id, 196.372-68629.372001 s, 304 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 196.372-68629.372001 s.
```

<!-- signal: value, 196.372-68629.372001 s, 304 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 196.372-68629.372001 s.
```

```text
      Source: cmdb_id=Tomcat04, log_name=localhost
        Source: part 00000
```

<!-- signal: log_id, 37605.372-37670.372001 s, 19 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 37605.372-37670.372001 s.
```

<!-- signal: value, 37605.372-37670.372001 s, 19 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 37605.372-37670.372001 s.
```

```text
      Source: cmdb_id=Tomcat04, log_name=localhost_access_log
        Source: part 00000
```

<!-- signal: log_id, 0.372-34752.372001 s, 19466 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 0.372-34752.372001 s.
```

<!-- signal: value, 0.372-34752.372001 s, 19466 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 0.372-34752.372001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 34753.372-68729.372001 s, 115193 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 34753.372-68729.372001 s.
```

<!-- signal: value, 34753.372-68729.372001 s, 115193 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 34753.372-68729.372001 s.
```

```text
      Source: cmdb_id=apache01, log_name=apache_access_log
        Source: part 00000
```

<!-- signal: log_id, 1.372-50618.372001 s, 146951 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 1.372-50618.372001 s.
```

<!-- signal: value, 1.372-50618.372001 s, 146951 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 1.372-50618.372001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 50618.372-68791.372001 s, 125103 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 50618.372-68791.372001 s.
```

<!-- signal: value, 50618.372-68791.372001 s, 125103 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 50618.372-68791.372001 s.
```

```text
      Source: cmdb_id=apache02, log_name=apache_access_log
        Source: part 00000
```

<!-- signal: log_id, 1.372-49144.372001 s, 137041 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 1.372-49144.372001 s.
```

<!-- signal: value, 1.372-49144.372001 s, 137041 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 1.372-49144.372001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 49144.372-68774.372001 s, 134408 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 49144.372-68774.372001 s.
```

<!-- signal: value, 49144.372-68774.372001 s, 134408 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 49144.372-68774.372001 s.
```

```text
  Source: metrics
    Source: metric_app.csv
      Source: tc=ServiceTest1
        Source: part 00000
```

<!-- signal: cnt, 240.372-86580.372001 s, 1265 values -->
![cnt](../8/signal-45-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 240.372-86580.372001 s.
```

<!-- signal: mrt, 240.372-86580.372001 s, 1265 values -->
![mrt](../8/signal-46-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 240.372-86580.372001 s.
```

<!-- signal: rr, 240.372-86580.372001 s, 1265 values -->
![rr](../8/signal-47-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 240.372-86580.372001 s.
```

<!-- signal: sr, 240.372-86580.372001 s, 1265 values -->
![sr](../8/signal-48-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 240.372-86580.372001 s.
```

```text
      Source: tc=ServiceTest10
        Source: part 00000
```

<!-- signal: cnt, 240.372-86580.372001 s, 1226 values -->
![cnt](../8/signal-49-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 240.372-86580.372001 s.
```

<!-- signal: mrt, 240.372-86580.372001 s, 1226 values -->
![mrt](../8/signal-50-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 240.372-86580.372001 s.
```

<!-- signal: rr, 240.372-86580.372001 s, 1226 values -->
![rr](../8/signal-51-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 240.372-86580.372001 s.
```

<!-- signal: sr, 240.372-86580.372001 s, 1226 values -->
![sr](../8/signal-52-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 240.372-86580.372001 s.
```

```text
      Source: tc=ServiceTest11
        Source: part 00000
```

<!-- signal: cnt, 240.372-86580.372001 s, 1227 values -->
![cnt](../8/signal-53-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 240.372-86580.372001 s.
```

<!-- signal: mrt, 240.372-86580.372001 s, 1227 values -->
![mrt](../8/signal-54-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 240.372-86580.372001 s.
```

<!-- signal: rr, 240.372-86580.372001 s, 1227 values -->
![rr](../8/signal-55-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 240.372-86580.372001 s.
```

<!-- signal: sr, 240.372-86580.372001 s, 1227 values -->
![sr](../8/signal-56-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 240.372-86580.372001 s.
```

```text
      Source: tc=ServiceTest2
        Source: part 00000
```

<!-- signal: cnt, 240.372-86580.372001 s, 1228 values -->
![cnt](../8/signal-57-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 240.372-86580.372001 s.
```

<!-- signal: mrt, 240.372-86580.372001 s, 1228 values -->
![mrt](../8/signal-58-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 240.372-86580.372001 s.
```

<!-- signal: rr, 240.372-86580.372001 s, 1228 values -->
![rr](../8/signal-59-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 240.372-86580.372001 s.
```

<!-- signal: sr, 240.372-86580.372001 s, 1228 values -->
![sr](../8/signal-60-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 240.372-86580.372001 s.
```

```text
      Source: tc=ServiceTest3
        Source: part 00000
```

<!-- signal: cnt, 240.372-86580.372001 s, 1230 values -->
![cnt](../8/signal-61-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 240.372-86580.372001 s.
```

<!-- signal: mrt, 240.372-86580.372001 s, 1230 values -->
![mrt](../8/signal-62-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 240.372-86580.372001 s.
```

<!-- signal: rr, 240.372-86580.372001 s, 1230 values -->
![rr](../8/signal-63-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 240.372-86580.372001 s.
```

<!-- signal: sr, 240.372-86580.372001 s, 1230 values -->
![sr](../8/signal-64-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 240.372-86580.372001 s.
```

```text
      Source: tc=ServiceTest4
        Source: part 00000
```

<!-- signal: cnt, 240.372-86580.372001 s, 1236 values -->
![cnt](../8/signal-65-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 240.372-86580.372001 s.
```

<!-- signal: mrt, 240.372-86580.372001 s, 1236 values -->
![mrt](../8/signal-66-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 240.372-86580.372001 s.
```

<!-- signal: rr, 240.372-86580.372001 s, 1236 values -->
![rr](../8/signal-67-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 240.372-86580.372001 s.
```

<!-- signal: sr, 240.372-86580.372001 s, 1236 values -->
![sr](../8/signal-68-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 240.372-86580.372001 s.
```

```text
      Source: tc=ServiceTest5
        Source: part 00000
```

<!-- signal: cnt, 240.372-86580.372001 s, 1244 values -->
![cnt](../8/signal-69-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 240.372-86580.372001 s.
```

<!-- signal: mrt, 240.372-86580.372001 s, 1244 values -->
![mrt](../8/signal-70-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 240.372-86580.372001 s.
```

<!-- signal: rr, 240.372-86580.372001 s, 1244 values -->
![rr](../8/signal-71-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 240.372-86580.372001 s.
```

<!-- signal: sr, 240.372-86580.372001 s, 1244 values -->
![sr](../8/signal-72-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 240.372-86580.372001 s.
```

```text
      Source: tc=ServiceTest6
        Source: part 00000
```

<!-- signal: cnt, 240.372-86580.372001 s, 1233 values -->
![cnt](../8/signal-73-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 240.372-86580.372001 s.
```

<!-- signal: mrt, 240.372-86580.372001 s, 1233 values -->
![mrt](../8/signal-74-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 240.372-86580.372001 s.
```

<!-- signal: rr, 240.372-86580.372001 s, 1233 values -->
![rr](../8/signal-75-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 240.372-86580.372001 s.
```

<!-- signal: sr, 240.372-86580.372001 s, 1233 values -->
![sr](../8/signal-76-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 240.372-86580.372001 s.
```

```text
      Source: tc=ServiceTest7
        Source: part 00000
```

<!-- signal: cnt, 240.372-86580.372001 s, 1229 values -->
![cnt](../8/signal-77-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 240.372-86580.372001 s.
```

<!-- signal: mrt, 240.372-86580.372001 s, 1229 values -->
![mrt](../8/signal-78-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 240.372-86580.372001 s.
```

<!-- signal: rr, 240.372-86580.372001 s, 1229 values -->
![rr](../8/signal-79-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 240.372-86580.372001 s.
```

<!-- signal: sr, 240.372-86580.372001 s, 1229 values -->
![sr](../8/signal-80-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 240.372-86580.372001 s.
```

```text
      Source: tc=ServiceTest8
        Source: part 00000
```

<!-- signal: cnt, 240.372-86580.372001 s, 1236 values -->
![cnt](../8/signal-81-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 240.372-86580.372001 s.
```

<!-- signal: mrt, 240.372-86580.372001 s, 1236 values -->
![mrt](../8/signal-82-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 240.372-86580.372001 s.
```

<!-- signal: rr, 240.372-86580.372001 s, 1236 values -->
![rr](../8/signal-83-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 240.372-86580.372001 s.
```

<!-- signal: sr, 240.372-86580.372001 s, 1236 values -->
![sr](../8/signal-84-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 240.372-86580.372001 s.
```

```text
      Source: tc=ServiceTest9
        Source: part 00000
```

<!-- signal: cnt, 240.372-86580.372001 s, 1214 values -->
![cnt](../8/signal-85-cnt.svg)

```text
          Channel cnt: OpenRCA metric_app cnt, 240.372-86580.372001 s.
```

<!-- signal: mrt, 240.372-86580.372001 s, 1214 values -->
![mrt](../8/signal-86-mrt.svg)

```text
          Channel mrt: OpenRCA metric_app mrt, 240.372-86580.372001 s.
```

<!-- signal: rr, 240.372-86580.372001 s, 1214 values -->
![rr](../8/signal-87-rr.svg)

```text
          Channel rr: OpenRCA metric_app rr, 240.372-86580.372001 s.
```

<!-- signal: sr, 240.372-86580.372001 s, 1214 values -->
![sr](../8/signal-88-sr.svg)

```text
          Channel sr: OpenRCA metric_app sr, 240.372-86580.372001 s.
```

```text
    Source: metric_container.csv
      Source: all rows
        Source: part 00000
```

<!-- signal: cmdb_id, 0.372-18000.372001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 0.372-18000.372001 s.
```

<!-- signal: kpi_name, 0.372-18000.372001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 0.372-18000.372001 s.
```

<!-- signal: value, 0.372-18000.372001 s, 262144 values -->
![value](../8/signal-91-value.svg)

```text
          Channel value: OpenRCA metric_container value, 0.372-18000.372001 s.
```

```text
        Source: part 00001
```

<!-- signal: cmdb_id, 18000.372-36000.372001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 18000.372-36000.372001 s.
```

<!-- signal: kpi_name, 18000.372-36000.372001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 18000.372-36000.372001 s.
```

<!-- signal: value, 18000.372-36000.372001 s, 262144 values -->
![value](../8/signal-94-value.svg)

```text
          Channel value: OpenRCA metric_container value, 18000.372-36000.372001 s.
```

```text
        Source: part 00002
```

<!-- signal: cmdb_id, 36000.372-54000.372001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 36000.372-54000.372001 s.
```

<!-- signal: kpi_name, 36000.372-54000.372001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 36000.372-54000.372001 s.
```

<!-- signal: value, 36000.372-54000.372001 s, 262144 values -->
![value](../8/signal-97-value.svg)

```text
          Channel value: OpenRCA metric_container value, 36000.372-54000.372001 s.
```

```text
        Source: part 00003
```

<!-- signal: cmdb_id, 54000.372-72000.372001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 54000.372-72000.372001 s.
```

<!-- signal: kpi_name, 54000.372-72000.372001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 54000.372-72000.372001 s.
```

<!-- signal: value, 54000.372-72000.372001 s, 262144 values -->
![value](../8/signal-100-value.svg)

```text
          Channel value: OpenRCA metric_container value, 54000.372-72000.372001 s.
```

```text
        Source: part 00004
```

<!-- signal: cmdb_id, 72000.372-86340.372001 s, 209824 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 72000.372-86340.372001 s.
```

<!-- signal: kpi_name, 72000.372-86340.372001 s, 209824 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 72000.372-86340.372001 s.
```

<!-- signal: value, 72000.372-86340.372001 s, 209824 values -->
![value](../8/signal-103-value.svg)

```text
          Channel value: OpenRCA metric_container value, 72000.372-86340.372001 s.
```

```text
  Source: traces
    Source: trace_span.csv
      Source: all rows
        Source: part 00000
```

<!-- signal: cmdb_id, 0-10350.905001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 0-10350.905001 s.
```

<!-- signal: duration, 0-10350.905001 s, 262144 values -->
![duration](../8/signal-105-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 0-10350.905001 s.
```

<!-- signal: parent_id, 0-10350.905001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 0-10350.905001 s.
```

<!-- signal: span_id, 0-10350.905001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 0-10350.905001 s.
```

<!-- signal: trace_id, 0-10350.905001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 0-10350.905001 s.
```

```text
        Source: part 00001
```

<!-- signal: cmdb_id, 10350.992-29347.385001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 10350.992-29347.385001 s.
```

<!-- signal: duration, 10350.992-29347.385001 s, 262144 values -->
![duration](../8/signal-110-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 10350.992-29347.385001 s.
```

<!-- signal: parent_id, 10350.992-29347.385001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 10350.992-29347.385001 s.
```

<!-- signal: span_id, 10350.992-29347.385001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 10350.992-29347.385001 s.
```

<!-- signal: trace_id, 10350.992-29347.385001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 10350.992-29347.385001 s.
```

```text
        Source: part 00002
```

<!-- signal: cmdb_id, 29347.392-31744.721001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 29347.392-31744.721001 s.
```

<!-- signal: duration, 29347.392-31744.721001 s, 262144 values -->
![duration](../8/signal-115-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 29347.392-31744.721001 s.
```

<!-- signal: parent_id, 29347.392-31744.721001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 29347.392-31744.721001 s.
```

<!-- signal: span_id, 29347.392-31744.721001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 29347.392-31744.721001 s.
```

<!-- signal: trace_id, 29347.392-31744.721001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 29347.392-31744.721001 s.
```

```text
        Source: part 00003
```

<!-- signal: cmdb_id, 31744.733-33060.029001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 31744.733-33060.029001 s.
```

<!-- signal: duration, 31744.733-33060.029001 s, 262144 values -->
![duration](../8/signal-120-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 31744.733-33060.029001 s.
```

<!-- signal: parent_id, 31744.733-33060.029001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 31744.733-33060.029001 s.
```

<!-- signal: span_id, 31744.733-33060.029001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 31744.733-33060.029001 s.
```

<!-- signal: trace_id, 31744.733-33060.029001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 31744.733-33060.029001 s.
```

```text
        Source: part 00004
```

<!-- signal: cmdb_id, 33060.046-34018.093001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 33060.046-34018.093001 s.
```

<!-- signal: duration, 33060.046-34018.093001 s, 262144 values -->
![duration](../8/signal-125-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 33060.046-34018.093001 s.
```

<!-- signal: parent_id, 33060.046-34018.093001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 33060.046-34018.093001 s.
```

<!-- signal: span_id, 33060.046-34018.093001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 33060.046-34018.093001 s.
```

<!-- signal: trace_id, 33060.046-34018.093001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 33060.046-34018.093001 s.
```

```text
        Source: part 00005
```

<!-- signal: cmdb_id, 34018.105-34906.503001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 34018.105-34906.503001 s.
```

<!-- signal: duration, 34018.105-34906.503001 s, 262144 values -->
![duration](../8/signal-130-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 34018.105-34906.503001 s.
```

<!-- signal: parent_id, 34018.105-34906.503001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 34018.105-34906.503001 s.
```

<!-- signal: span_id, 34018.105-34906.503001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 34018.105-34906.503001 s.
```

<!-- signal: trace_id, 34018.105-34906.503001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 34018.105-34906.503001 s.
```

```text
        Source: part 00006
```

<!-- signal: cmdb_id, 34906.504-35660.628001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 34906.504-35660.628001 s.
```

<!-- signal: duration, 34906.504-35660.628001 s, 262144 values -->
![duration](../8/signal-135-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 34906.504-35660.628001 s.
```

<!-- signal: parent_id, 34906.504-35660.628001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 34906.504-35660.628001 s.
```

<!-- signal: span_id, 34906.504-35660.628001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 34906.504-35660.628001 s.
```

<!-- signal: trace_id, 34906.504-35660.628001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 34906.504-35660.628001 s.
```

```text
        Source: part 00007
```

<!-- signal: cmdb_id, 35660.629-37682.561001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 35660.629-37682.561001 s.
```

<!-- signal: duration, 35660.629-37682.561001 s, 262144 values -->
![duration](../8/signal-140-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 35660.629-37682.561001 s.
```

<!-- signal: parent_id, 35660.629-37682.561001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 35660.629-37682.561001 s.
```

<!-- signal: span_id, 35660.629-37682.561001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 35660.629-37682.561001 s.
```

<!-- signal: trace_id, 35660.629-37682.561001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 35660.629-37682.561001 s.
```

```text
        Source: part 00008
```

<!-- signal: cmdb_id, 37682.561-38463.248001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 37682.561-38463.248001 s.
```

<!-- signal: duration, 37682.561-38463.248001 s, 262144 values -->
![duration](../8/signal-145-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 37682.561-38463.248001 s.
```

<!-- signal: parent_id, 37682.561-38463.248001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 37682.561-38463.248001 s.
```

<!-- signal: span_id, 37682.561-38463.248001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 37682.561-38463.248001 s.
```

<!-- signal: trace_id, 37682.561-38463.248001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 37682.561-38463.248001 s.
```

```text
        Source: part 00009
```

<!-- signal: cmdb_id, 38463.249-39329.269001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 38463.249-39329.269001 s.
```

<!-- signal: duration, 38463.249-39329.269001 s, 262144 values -->
![duration](../8/signal-150-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 38463.249-39329.269001 s.
```

<!-- signal: parent_id, 38463.249-39329.269001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 38463.249-39329.269001 s.
```

<!-- signal: span_id, 38463.249-39329.269001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 38463.249-39329.269001 s.
```

<!-- signal: trace_id, 38463.249-39329.269001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 38463.249-39329.269001 s.
```

```text
        Source: part 00010
```

<!-- signal: cmdb_id, 39329.27-40211.312001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 39329.27-40211.312001 s.
```

<!-- signal: duration, 39329.27-40211.312001 s, 262144 values -->
![duration](../8/signal-155-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 39329.27-40211.312001 s.
```

<!-- signal: parent_id, 39329.27-40211.312001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 39329.27-40211.312001 s.
```

<!-- signal: span_id, 39329.27-40211.312001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 39329.27-40211.312001 s.
```

<!-- signal: trace_id, 39329.27-40211.312001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 39329.27-40211.312001 s.
```

```text
        Source: part 00011
```

<!-- signal: cmdb_id, 40211.312-41063.727001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 40211.312-41063.727001 s.
```

<!-- signal: duration, 40211.312-41063.727001 s, 262144 values -->
![duration](../8/signal-160-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 40211.312-41063.727001 s.
```

<!-- signal: parent_id, 40211.312-41063.727001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 40211.312-41063.727001 s.
```

<!-- signal: span_id, 40211.312-41063.727001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 40211.312-41063.727001 s.
```

<!-- signal: trace_id, 40211.312-41063.727001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 40211.312-41063.727001 s.
```

```text
        Source: part 00012
```

<!-- signal: cmdb_id, 41063.729-41997.966001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 41063.729-41997.966001 s.
```

<!-- signal: duration, 41063.729-41997.966001 s, 262144 values -->
![duration](../8/signal-165-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 41063.729-41997.966001 s.
```

<!-- signal: parent_id, 41063.729-41997.966001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 41063.729-41997.966001 s.
```

<!-- signal: span_id, 41063.729-41997.966001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 41063.729-41997.966001 s.
```

<!-- signal: trace_id, 41063.729-41997.966001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 41063.729-41997.966001 s.
```

```text
        Source: part 00013
```

<!-- signal: cmdb_id, 41997.966-43002.347001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 41997.966-43002.347001 s.
```

<!-- signal: duration, 41997.966-43002.347001 s, 262144 values -->
![duration](../8/signal-170-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 41997.966-43002.347001 s.
```

<!-- signal: parent_id, 41997.966-43002.347001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 41997.966-43002.347001 s.
```

<!-- signal: span_id, 41997.966-43002.347001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 41997.966-43002.347001 s.
```

<!-- signal: trace_id, 41997.966-43002.347001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 41997.966-43002.347001 s.
```

```text
        Source: part 00014
```

<!-- signal: cmdb_id, 43002.347-44092.291001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 43002.347-44092.291001 s.
```

<!-- signal: duration, 43002.347-44092.291001 s, 262144 values -->
![duration](../8/signal-175-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 43002.347-44092.291001 s.
```

<!-- signal: parent_id, 43002.347-44092.291001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 43002.347-44092.291001 s.
```

<!-- signal: span_id, 43002.347-44092.291001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 43002.347-44092.291001 s.
```

<!-- signal: trace_id, 43002.347-44092.291001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 43002.347-44092.291001 s.
```

```text
        Source: part 00015
```

<!-- signal: cmdb_id, 44092.293-45306.073001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 44092.293-45306.073001 s.
```

<!-- signal: duration, 44092.293-45306.073001 s, 262144 values -->
![duration](../8/signal-180-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 44092.293-45306.073001 s.
```

<!-- signal: parent_id, 44092.293-45306.073001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 44092.293-45306.073001 s.
```

<!-- signal: span_id, 44092.293-45306.073001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 44092.293-45306.073001 s.
```

<!-- signal: trace_id, 44092.293-45306.073001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 44092.293-45306.073001 s.
```

```text
        Source: part 00016
```

<!-- signal: cmdb_id, 45306.073-46556.834001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 45306.073-46556.834001 s.
```

<!-- signal: duration, 45306.073-46556.834001 s, 262144 values -->
![duration](../8/signal-185-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 45306.073-46556.834001 s.
```

<!-- signal: parent_id, 45306.073-46556.834001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 45306.073-46556.834001 s.
```

<!-- signal: span_id, 45306.073-46556.834001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 45306.073-46556.834001 s.
```

<!-- signal: trace_id, 45306.073-46556.834001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 45306.073-46556.834001 s.
```

```text
        Source: part 00017
```

<!-- signal: cmdb_id, 46556.834-47790.800001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 46556.834-47790.800001 s.
```

<!-- signal: duration, 46556.834-47790.800001 s, 262144 values -->
![duration](../8/signal-190-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 46556.834-47790.800001 s.
```

<!-- signal: parent_id, 46556.834-47790.800001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 46556.834-47790.800001 s.
```

<!-- signal: span_id, 46556.834-47790.800001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 46556.834-47790.800001 s.
```

<!-- signal: trace_id, 46556.834-47790.800001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 46556.834-47790.800001 s.
```

```text
        Source: part 00018
```

<!-- signal: cmdb_id, 47790.8-49012.302001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 47790.8-49012.302001 s.
```

<!-- signal: duration, 47790.8-49012.302001 s, 262144 values -->
![duration](../8/signal-195-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 47790.8-49012.302001 s.
```

<!-- signal: parent_id, 47790.8-49012.302001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 47790.8-49012.302001 s.
```

<!-- signal: span_id, 47790.8-49012.302001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 47790.8-49012.302001 s.
```

<!-- signal: trace_id, 47790.8-49012.302001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 47790.8-49012.302001 s.
```

```text
        Source: part 00019
```

<!-- signal: cmdb_id, 49012.305-50105.111001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 49012.305-50105.111001 s.
```

<!-- signal: duration, 49012.305-50105.111001 s, 262144 values -->
![duration](../8/signal-200-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 49012.305-50105.111001 s.
```

<!-- signal: parent_id, 49012.305-50105.111001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 49012.305-50105.111001 s.
```

<!-- signal: span_id, 49012.305-50105.111001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 49012.305-50105.111001 s.
```

<!-- signal: trace_id, 49012.305-50105.111001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 49012.305-50105.111001 s.
```

```text
        Source: part 00020
```

<!-- signal: cmdb_id, 50105.111-51046.875001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 50105.111-51046.875001 s.
```

<!-- signal: duration, 50105.111-51046.875001 s, 262144 values -->
![duration](../8/signal-205-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 50105.111-51046.875001 s.
```

<!-- signal: parent_id, 50105.111-51046.875001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 50105.111-51046.875001 s.
```

<!-- signal: span_id, 50105.111-51046.875001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 50105.111-51046.875001 s.
```

<!-- signal: trace_id, 50105.111-51046.875001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 50105.111-51046.875001 s.
```

```text
        Source: part 00021
```

<!-- signal: cmdb_id, 51046.875-51901.763001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 51046.875-51901.763001 s.
```

<!-- signal: duration, 51046.875-51901.763001 s, 262144 values -->
![duration](../8/signal-210-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 51046.875-51901.763001 s.
```

<!-- signal: parent_id, 51046.875-51901.763001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 51046.875-51901.763001 s.
```

<!-- signal: span_id, 51046.875-51901.763001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 51046.875-51901.763001 s.
```

<!-- signal: trace_id, 51046.875-51901.763001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 51046.875-51901.763001 s.
```

```text
        Source: part 00022
```

<!-- signal: cmdb_id, 51901.763-52710.404001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 51901.763-52710.404001 s.
```

<!-- signal: duration, 51901.763-52710.404001 s, 262144 values -->
![duration](../8/signal-215-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 51901.763-52710.404001 s.
```

<!-- signal: parent_id, 51901.763-52710.404001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 51901.763-52710.404001 s.
```

<!-- signal: span_id, 51901.763-52710.404001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 51901.763-52710.404001 s.
```

<!-- signal: trace_id, 51901.763-52710.404001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 51901.763-52710.404001 s.
```

```text
        Source: part 00023
```

<!-- signal: cmdb_id, 52710.414-53504.847001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 52710.414-53504.847001 s.
```

<!-- signal: duration, 52710.414-53504.847001 s, 262144 values -->
![duration](../8/signal-220-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 52710.414-53504.847001 s.
```

<!-- signal: parent_id, 52710.414-53504.847001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 52710.414-53504.847001 s.
```

<!-- signal: span_id, 52710.414-53504.847001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 52710.414-53504.847001 s.
```

<!-- signal: trace_id, 52710.414-53504.847001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 52710.414-53504.847001 s.
```

```text
        Source: part 00024
```

<!-- signal: cmdb_id, 53504.851-54299.025001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 53504.851-54299.025001 s.
```

<!-- signal: duration, 53504.851-54299.025001 s, 262144 values -->
![duration](../8/signal-225-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 53504.851-54299.025001 s.
```

<!-- signal: parent_id, 53504.851-54299.025001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 53504.851-54299.025001 s.
```

<!-- signal: span_id, 53504.851-54299.025001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 53504.851-54299.025001 s.
```

<!-- signal: trace_id, 53504.851-54299.025001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 53504.851-54299.025001 s.
```

```text
        Source: part 00025
```

<!-- signal: cmdb_id, 54299.027-55105.212001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 54299.027-55105.212001 s.
```

<!-- signal: duration, 54299.027-55105.212001 s, 262144 values -->
![duration](../8/signal-230-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 54299.027-55105.212001 s.
```

<!-- signal: parent_id, 54299.027-55105.212001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 54299.027-55105.212001 s.
```

<!-- signal: span_id, 54299.027-55105.212001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 54299.027-55105.212001 s.
```

<!-- signal: trace_id, 54299.027-55105.212001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 54299.027-55105.212001 s.
```

```text
        Source: part 00026
```

<!-- signal: cmdb_id, 55105.212-55864.290001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 55105.212-55864.290001 s.
```

<!-- signal: duration, 55105.212-55864.290001 s, 262144 values -->
![duration](../8/signal-235-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 55105.212-55864.290001 s.
```

<!-- signal: parent_id, 55105.212-55864.290001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 55105.212-55864.290001 s.
```

<!-- signal: span_id, 55105.212-55864.290001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 55105.212-55864.290001 s.
```

<!-- signal: trace_id, 55105.212-55864.290001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 55105.212-55864.290001 s.
```

```text
        Source: part 00027
```

<!-- signal: cmdb_id, 55864.291-56589.191001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 55864.291-56589.191001 s.
```

<!-- signal: duration, 55864.291-56589.191001 s, 262144 values -->
![duration](../8/signal-240-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 55864.291-56589.191001 s.
```

<!-- signal: parent_id, 55864.291-56589.191001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 55864.291-56589.191001 s.
```

<!-- signal: span_id, 55864.291-56589.191001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 55864.291-56589.191001 s.
```

<!-- signal: trace_id, 55864.291-56589.191001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 55864.291-56589.191001 s.
```

```text
        Source: part 00028
```

<!-- signal: cmdb_id, 56589.21-57431.180001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 56589.21-57431.180001 s.
```

<!-- signal: duration, 56589.21-57431.180001 s, 262144 values -->
![duration](../8/signal-245-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 56589.21-57431.180001 s.
```

<!-- signal: parent_id, 56589.21-57431.180001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 56589.21-57431.180001 s.
```

<!-- signal: span_id, 56589.21-57431.180001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 56589.21-57431.180001 s.
```

<!-- signal: trace_id, 56589.21-57431.180001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 56589.21-57431.180001 s.
```

```text
        Source: part 00029
```

<!-- signal: cmdb_id, 57431.182-58325.415001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 57431.182-58325.415001 s.
```

<!-- signal: duration, 57431.182-58325.415001 s, 262144 values -->
![duration](../8/signal-250-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 57431.182-58325.415001 s.
```

<!-- signal: parent_id, 57431.182-58325.415001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 57431.182-58325.415001 s.
```

<!-- signal: span_id, 57431.182-58325.415001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 57431.182-58325.415001 s.
```

<!-- signal: trace_id, 57431.182-58325.415001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 57431.182-58325.415001 s.
```

```text
        Source: part 00030
```

<!-- signal: cmdb_id, 58325.422-59247.216001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 58325.422-59247.216001 s.
```

<!-- signal: duration, 58325.422-59247.216001 s, 262144 values -->
![duration](../8/signal-255-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 58325.422-59247.216001 s.
```

<!-- signal: parent_id, 58325.422-59247.216001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 58325.422-59247.216001 s.
```

<!-- signal: span_id, 58325.422-59247.216001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 58325.422-59247.216001 s.
```

<!-- signal: trace_id, 58325.422-59247.216001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 58325.422-59247.216001 s.
```

```text
        Source: part 00031
```

<!-- signal: cmdb_id, 59247.216-60170.953001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 59247.216-60170.953001 s.
```

<!-- signal: duration, 59247.216-60170.953001 s, 262144 values -->
![duration](../8/signal-260-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 59247.216-60170.953001 s.
```

<!-- signal: parent_id, 59247.216-60170.953001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 59247.216-60170.953001 s.
```

<!-- signal: span_id, 59247.216-60170.953001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 59247.216-60170.953001 s.
```

<!-- signal: trace_id, 59247.216-60170.953001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 59247.216-60170.953001 s.
```

```text
        Source: part 00032
```

<!-- signal: cmdb_id, 60170.97-61077.572001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 60170.97-61077.572001 s.
```

<!-- signal: duration, 60170.97-61077.572001 s, 262144 values -->
![duration](../8/signal-265-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 60170.97-61077.572001 s.
```

<!-- signal: parent_id, 60170.97-61077.572001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 60170.97-61077.572001 s.
```

<!-- signal: span_id, 60170.97-61077.572001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 60170.97-61077.572001 s.
```

<!-- signal: trace_id, 60170.97-61077.572001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 60170.97-61077.572001 s.
```

```text
        Source: part 00033
```

<!-- signal: cmdb_id, 61077.572-61939.383001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 61077.572-61939.383001 s.
```

<!-- signal: duration, 61077.572-61939.383001 s, 262144 values -->
![duration](../8/signal-270-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 61077.572-61939.383001 s.
```

<!-- signal: parent_id, 61077.572-61939.383001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 61077.572-61939.383001 s.
```

<!-- signal: span_id, 61077.572-61939.383001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 61077.572-61939.383001 s.
```

<!-- signal: trace_id, 61077.572-61939.383001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 61077.572-61939.383001 s.
```

```text
        Source: part 00034
```

<!-- signal: cmdb_id, 61939.383-62955.796001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 61939.383-62955.796001 s.
```

<!-- signal: duration, 61939.383-62955.796001 s, 262144 values -->
![duration](../8/signal-275-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 61939.383-62955.796001 s.
```

<!-- signal: parent_id, 61939.383-62955.796001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 61939.383-62955.796001 s.
```

<!-- signal: span_id, 61939.383-62955.796001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 61939.383-62955.796001 s.
```

<!-- signal: trace_id, 61939.383-62955.796001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 61939.383-62955.796001 s.
```

```text
        Source: part 00035
```

<!-- signal: cmdb_id, 62955.798-64135.837001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 62955.798-64135.837001 s.
```

<!-- signal: duration, 62955.798-64135.837001 s, 262144 values -->
![duration](../8/signal-280-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 62955.798-64135.837001 s.
```

<!-- signal: parent_id, 62955.798-64135.837001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 62955.798-64135.837001 s.
```

<!-- signal: span_id, 62955.798-64135.837001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 62955.798-64135.837001 s.
```

<!-- signal: trace_id, 62955.798-64135.837001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 62955.798-64135.837001 s.
```

```text
        Source: part 00036
```

<!-- signal: cmdb_id, 64135.838-65487.829001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 64135.838-65487.829001 s.
```

<!-- signal: duration, 64135.838-65487.829001 s, 262144 values -->
![duration](../8/signal-285-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 64135.838-65487.829001 s.
```

<!-- signal: parent_id, 64135.838-65487.829001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 64135.838-65487.829001 s.
```

<!-- signal: span_id, 64135.838-65487.829001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 64135.838-65487.829001 s.
```

<!-- signal: trace_id, 64135.838-65487.829001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 64135.838-65487.829001 s.
```

```text
        Source: part 00037
```

<!-- signal: cmdb_id, 65487.829-67038.940001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 65487.829-67038.940001 s.
```

<!-- signal: duration, 65487.829-67038.940001 s, 262144 values -->
![duration](../8/signal-290-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 65487.829-67038.940001 s.
```

<!-- signal: parent_id, 65487.829-67038.940001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 65487.829-67038.940001 s.
```

<!-- signal: span_id, 65487.829-67038.940001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 65487.829-67038.940001 s.
```

<!-- signal: trace_id, 65487.829-67038.940001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 65487.829-67038.940001 s.
```

```text
        Source: part 00038
```

<!-- signal: cmdb_id, 67038.941-68686.679001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 67038.941-68686.679001 s.
```

<!-- signal: duration, 67038.941-68686.679001 s, 262144 values -->
![duration](../8/signal-295-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 67038.941-68686.679001 s.
```

<!-- signal: parent_id, 67038.941-68686.679001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 67038.941-68686.679001 s.
```

<!-- signal: span_id, 67038.941-68686.679001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 67038.941-68686.679001 s.
```

<!-- signal: trace_id, 67038.941-68686.679001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 67038.941-68686.679001 s.
```

```text
        Source: part 00039
```

<!-- signal: cmdb_id, 68686.68-70433.363001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 68686.68-70433.363001 s.
```

<!-- signal: duration, 68686.68-70433.363001 s, 262144 values -->
![duration](../8/signal-300-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 68686.68-70433.363001 s.
```

<!-- signal: parent_id, 68686.68-70433.363001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 68686.68-70433.363001 s.
```

<!-- signal: span_id, 68686.68-70433.363001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 68686.68-70433.363001 s.
```

<!-- signal: trace_id, 68686.68-70433.363001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 68686.68-70433.363001 s.
```

```text
        Source: part 00040
```

<!-- signal: cmdb_id, 70433.364-72346.860001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 70433.364-72346.860001 s.
```

<!-- signal: duration, 70433.364-72346.860001 s, 262144 values -->
![duration](../8/signal-305-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 70433.364-72346.860001 s.
```

<!-- signal: parent_id, 70433.364-72346.860001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 70433.364-72346.860001 s.
```

<!-- signal: span_id, 70433.364-72346.860001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 70433.364-72346.860001 s.
```

<!-- signal: trace_id, 70433.364-72346.860001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 70433.364-72346.860001 s.
```

```text
        Source: part 00041
```

<!-- signal: cmdb_id, 72346.861-74163.817001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 72346.861-74163.817001 s.
```

<!-- signal: duration, 72346.861-74163.817001 s, 262144 values -->
![duration](../8/signal-310-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 72346.861-74163.817001 s.
```

<!-- signal: parent_id, 72346.861-74163.817001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 72346.861-74163.817001 s.
```

<!-- signal: span_id, 72346.861-74163.817001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 72346.861-74163.817001 s.
```

<!-- signal: trace_id, 72346.861-74163.817001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 72346.861-74163.817001 s.
```

```text
        Source: part 00042
```

<!-- signal: cmdb_id, 74163.818-76024.416001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 74163.818-76024.416001 s.
```

<!-- signal: duration, 74163.818-76024.416001 s, 262144 values -->
![duration](../8/signal-315-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 74163.818-76024.416001 s.
```

<!-- signal: parent_id, 74163.818-76024.416001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 74163.818-76024.416001 s.
```

<!-- signal: span_id, 74163.818-76024.416001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 74163.818-76024.416001 s.
```

<!-- signal: trace_id, 74163.818-76024.416001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 74163.818-76024.416001 s.
```

```text
        Source: part 00043
```

<!-- signal: cmdb_id, 76024.417-78055.189001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 76024.417-78055.189001 s.
```

<!-- signal: duration, 76024.417-78055.189001 s, 262144 values -->
![duration](../8/signal-320-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 76024.417-78055.189001 s.
```

<!-- signal: parent_id, 76024.417-78055.189001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 76024.417-78055.189001 s.
```

<!-- signal: span_id, 76024.417-78055.189001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 76024.417-78055.189001 s.
```

<!-- signal: trace_id, 76024.417-78055.189001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 76024.417-78055.189001 s.
```

```text
        Source: part 00044
```

<!-- signal: cmdb_id, 78055.202-80721.445001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 78055.202-80721.445001 s.
```

<!-- signal: duration, 78055.202-80721.445001 s, 262144 values -->
![duration](../8/signal-325-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 78055.202-80721.445001 s.
```

<!-- signal: parent_id, 78055.202-80721.445001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 78055.202-80721.445001 s.
```

<!-- signal: span_id, 78055.202-80721.445001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 78055.202-80721.445001 s.
```

<!-- signal: trace_id, 78055.202-80721.445001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 78055.202-80721.445001 s.
```

```text
        Source: part 00045
```

<!-- signal: cmdb_id, 80721.446-84822.964001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 80721.446-84822.964001 s.
```

<!-- signal: duration, 80721.446-84822.964001 s, 262144 values -->
![duration](../8/signal-330-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 80721.446-84822.964001 s.
```

<!-- signal: parent_id, 80721.446-84822.964001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 80721.446-84822.964001 s.
```

<!-- signal: span_id, 80721.446-84822.964001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 80721.446-84822.964001 s.
```

<!-- signal: trace_id, 80721.446-84822.964001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 80721.446-84822.964001 s.
```

```text
        Source: part 00046
```

<!-- signal: cmdb_id, 84822.964-86722.684001 s, 93676 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 84822.964-86722.684001 s.
```

<!-- signal: duration, 84822.964-86722.684001 s, 93676 values -->
![duration](../8/signal-335-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 84822.964-86722.684001 s.
```

<!-- signal: parent_id, 84822.964-86722.684001 s, 93676 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_id: OpenRCA trace_span parent_id, 84822.964-86722.684001 s.
```

<!-- signal: span_id, 84822.964-86722.684001 s, 93676 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 84822.964-86722.684001 s.
```

<!-- signal: trace_id, 84822.964-86722.684001 s, 93676 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 84822.964-86722.684001 s.
```

```text
Two failures were reported within the time range of March 4, 2021, from 22:00 to 22:30. The exact time of the root cause occurrence is currently unknown, complicating the diagnosis process. Your task is to identify the root cause occurrence datetime to proceed with the investigation.
```

## Target

```text
{"1":{"root cause occurrence datetime":"2021-03-04 22:00:00"},"2":{"root cause occurrence datetime":"2021-03-04 22:25:00"}}
```
