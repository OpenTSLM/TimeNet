# microsoft/openrca@1.0.0 · Task 274 · AnswerTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  root_cause_component_candidates (Closed component vocabulary supplied to the official OpenRCA agent.):
    1. node-1
    2. node-2
    3. node-3
    4. node-4
    5. node-5
    6. node-6
    7. frontend-0
    8. frontend-1
    9. frontend-2
    10. frontend2-0
    11. shippingservice-0
    12. shippingservice-1
    13. shippingservice-2
    14. shippingservice2-0
    15. checkoutservice-0
    16. checkoutservice-1
    17. checkoutservice-2
    18. checkoutservice2-0
    19. currencyservice-0
    20. currencyservice-1
    21. currencyservice-2
    22. currencyservice2-0
    23. adservice-0
    24. adservice-1
    25. adservice-2
    26. adservice2-0
    27. emailservice-0
    28. emailservice-1
    29. emailservice-2
    30. emailservice2-0
    31. cartservice-0
    32. cartservice-1
    33. cartservice-2
    34. cartservice2-0
    35. productcatalogservice-0
    36. productcatalogservice-1
    37. productcatalogservice-2
    38. productcatalogservice2-0
    39. recommendationservice-0
    40. recommendationservice-1
    41. recommendationservice-2
    42. recommendationservice2-0
    43. paymentservice-0
    44. paymentservice-1
    45. paymentservice-2
    46. paymentservice2-0
    47. frontend
    48. shippingservice
    49. checkoutservice
    50. currencyservice
    51. adservice
    52. emailservice
    53. cartservice
    54. productcatalogservice
    55. recommendationservice
    56. paymentservice
  root_cause_reason_candidates (Closed reason vocabulary supplied to the official OpenRCA agent.):
    1. container CPU load
    2. container memory load
    3. container network packet retransmission
    4. container network packet corruption
    5. container network latency
    6. container packet loss
    7. container process termination
    8. container read I/O load
    9. container write I/O load
    10. node CPU load
    11. node CPU spike
    12. node memory consumption
    13. node disk read I/O consumption
    14. node disk write I/O consumption
    15. node disk space consumption
  system_context (System and telemetry semantics supplied to the official OpenRCA agent.):
    An e-commerce microservice platform with four pods per service and failover. Root causes can occur at node, pod, or service level. Container metric IDs combine node and pod names; traces and logs use pod names. Metrics and logs use Unix seconds; traces use Unix milliseconds.
  telemetry_schema (Machine-readable mapping from raw telemetry files to row-aligned Signals.):
    [{"file":"metric/metric_container.csv","source_timestamp_unit":"seconds","timestamp_factor_to_us":1000000,"group_columns":[],"signal_columns":["cmdb_id","kpi_name","value"]},{"file":"metric/metric_mesh.csv","source_timestamp_unit":"seconds","timestamp_factor_to_us":1000000,"group_columns":[],"signal_columns":["cmdb_id","kpi_name","value"]},{"file":"metric/metric_node.csv","source_timestamp_unit":"seconds","timestamp_factor_to_us":1000000,"group_columns":[],"signal_columns":["cmdb_id","kpi_name","value"]},{"file":"metric/metric_runtime.csv","source_timestamp_unit":"seconds","timestamp_factor_to_us":1000000,"group_columns":[],"signal_columns":["cmdb_id","kpi_name","value"]},{"file":"metric/metric_service.csv","source_timestamp_unit":"seconds","timestamp_factor_to_us":1000000,"group_columns":["service"],"signal_columns":["rr","sr","mrt","count"]},{"file":"trace/trace_span.csv","source_timestamp_unit":"milliseconds","timestamp_factor_to_us":1000,"group_columns":[],"signal_columns":["cmdb_id","span_id","trace_id","duration","type","status_code","operation_name","parent_span"]},{"file":"log/log_proxy.csv","source_timestamp_unit":"seconds","timestamp_factor_to_us":1000000,"group_columns":["cmdb_id","log_name"],"signal_columns":["log_id","value"]},{"file":"log/log_service.csv","source_timestamp_unit":"seconds","timestamp_factor_to_us":1000000,"group_columns":["cmdb_id","log_name"],"signal_columns":["log_id","value"]}]
  timezone (Timezone required by the benchmark for incident timestamps.):
    Asia/Shanghai
  incident_window (Thirty-minute incident interval stated in the source question.) (72000-73800 s)
  Source: logs
    Source: log_proxy.csv
      Source: cmdb_id=adservice-0, log_name=log_adservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 2-79034.000001 s, 103949 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 2-79034.000001 s.
```

<!-- signal: value, 2-79034.000001 s, 103949 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 2-79034.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 79034-86394.000001 s, 4173 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 79034-86394.000001 s.
```

<!-- signal: value, 79034-86394.000001 s, 4173 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 79034-86394.000001 s.
```

```text
      Source: cmdb_id=adservice-1, log_name=log_adservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 6-86399.000001 s, 96513 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 6-86399.000001 s.
```

<!-- signal: value, 6-86399.000001 s, 96513 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 6-86399.000001 s.
```

```text
      Source: cmdb_id=adservice-2, log_name=log_adservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 2-59154.000001 s, 57509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 2-59154.000001 s.
```

<!-- signal: value, 2-59154.000001 s, 57509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 2-59154.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 59154-86394.000001 s, 44563 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 59154-86394.000001 s.
```

<!-- signal: value, 59154-86394.000001 s, 44563 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 59154-86394.000001 s.
```

```text
      Source: cmdb_id=cartservice-0, log_name=log_cartservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 2-86393.000001 s, 77791 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 2-86393.000001 s.
```

<!-- signal: value, 2-86393.000001 s, 77791 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 2-86393.000001 s.
```

```text
      Source: cmdb_id=cartservice-1, log_name=log_cartservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 7-86399.000001 s, 77794 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 7-86399.000001 s.
```

<!-- signal: value, 7-86399.000001 s, 77794 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 7-86399.000001 s.
```

```text
      Source: cmdb_id=cartservice-2, log_name=log_cartservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 2-69314.000001 s, 61996 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 2-69314.000001 s.
```

<!-- signal: value, 2-69314.000001 s, 61996 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 2-69314.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 69324-86395.000001 s, 15804 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 69324-86395.000001 s.
```

<!-- signal: value, 69324-86395.000001 s, 15804 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 69324-86395.000001 s.
```

```text
      Source: cmdb_id=checkoutservice-0, log_name=log_checkoutservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 13-86386.000001 s, 43839 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 13-86386.000001 s.
```

<!-- signal: value, 13-86386.000001 s, 43839 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 13-86386.000001 s.
```

```text
      Source: cmdb_id=checkoutservice-1, log_name=log_checkoutservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 7-86390.000001 s, 43911 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 7-86390.000001 s.
```

<!-- signal: value, 7-86390.000001 s, 43911 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 7-86390.000001 s.
```

```text
      Source: cmdb_id=checkoutservice-2, log_name=log_checkoutservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 122-86383.000001 s, 43811 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 122-86383.000001 s.
```

<!-- signal: value, 122-86383.000001 s, 43811 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 122-86383.000001 s.
```

```text
      Source: cmdb_id=currencyservice-0, log_name=log_currencyservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 2-45143.000001 s, 93457 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 2-45143.000001 s.
```

<!-- signal: value, 2-45143.000001 s, 93457 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 2-45143.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 45143-51993.000001 s, 21322 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 45143-51993.000001 s.
```

<!-- signal: value, 45143-51993.000001 s, 21322 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 45143-51993.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 51993-71304.000001 s, 93478 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 51993-71304.000001 s.
```

<!-- signal: value, 51993-71304.000001 s, 93478 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 51993-71304.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 71304-86394.000001 s, 39309 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 71304-86394.000001 s.
```

<!-- signal: value, 71304-86394.000001 s, 39309 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 71304-86394.000001 s.
```

```text
      Source: cmdb_id=currencyservice-1, log_name=log_currencyservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 6-45247.000001 s, 93980 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 6-45247.000001 s.
```

<!-- signal: value, 6-45247.000001 s, 93980 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 6-45247.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 45247-45247.000001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 45247-45247.000001 s.
```

<!-- signal: value, 45247-45247.000001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 45247-45247.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 45247-55477.000001 s, 35375 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 45247-55477.000001 s.
```

<!-- signal: value, 45247-55477.000001 s, 35375 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 45247-55477.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 55477-74368.000001 s, 93997 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 55477-74368.000001 s.
```

<!-- signal: value, 55477-74368.000001 s, 93997 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 55477-74368.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: log_id, 74368-86398.000001 s, 24216 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 74368-86398.000001 s.
```

<!-- signal: value, 74368-86398.000001 s, 24216 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 74368-86398.000001 s.
```

```text
      Source: cmdb_id=currencyservice-2, log_name=log_currencyservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 3-45254.000001 s, 93987 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 3-45254.000001 s.
```

<!-- signal: value, 3-45254.000001 s, 93987 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 3-45254.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 45254-45254.000001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 45254-45254.000001 s.
```

<!-- signal: value, 45254-45254.000001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 45254-45254.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 45254-58735.000001 s, 49943 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 45254-58735.000001 s.
```

<!-- signal: value, 45254-58735.000001 s, 49943 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 45254-58735.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 58735-79785.000001 s, 93990 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 58735-79785.000001 s.
```

<!-- signal: value, 58735-79785.000001 s, 93990 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 58735-79785.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: log_id, 79785-79785.000001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 79785-79785.000001 s.
```

<!-- signal: value, 79785-79785.000001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 79785-79785.000001 s.
```

```text
        Source: part 00005
```

<!-- signal: log_id, 79785-86395.000001 s, 9655 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 79785-86395.000001 s.
```

<!-- signal: value, 79785-86395.000001 s, 9655 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 79785-86395.000001 s.
```

```text
      Source: cmdb_id=emailservice-0, log_name=log_emailservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 112-86393.000001 s, 6173 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 112-86393.000001 s.
```

<!-- signal: value, 112-86393.000001 s, 6173 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 112-86393.000001 s.
```

```text
      Source: cmdb_id=emailservice-1, log_name=log_emailservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 31-86398.000001 s, 6191 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 31-86398.000001 s.
```

<!-- signal: value, 31-86398.000001 s, 6191 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 31-86398.000001 s.
```

```text
      Source: cmdb_id=emailservice-2, log_name=log_emailservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 2-86384.000001 s, 6185 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 2-86384.000001 s.
```

<!-- signal: value, 2-86384.000001 s, 6185 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 2-86384.000001 s.
```

```text
      Source: cmdb_id=frontend-0, log_name=log_frontend-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 6-13967.000001 s, 97677 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 6-13967.000001 s.
```

<!-- signal: value, 6-13967.000001 s, 97677 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 6-13967.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 13967-13967.000001 s, 11 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 13967-13967.000001 s.
```

<!-- signal: value, 13967-13967.000001 s, 11 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 13967-13967.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 13967-30087.000001 s, 42258 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 13967-30087.000001 s.
```

<!-- signal: value, 13967-30087.000001 s, 42258 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 13967-30087.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 30087-38668.000001 s, 97608 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 30087-38668.000001 s.
```

<!-- signal: value, 30087-38668.000001 s, 97608 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 30087-38668.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: log_id, 38668-43968.000001 s, 97594 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 38668-43968.000001 s.
```

<!-- signal: value, 38668-43968.000001 s, 97594 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 38668-43968.000001 s.
```

```text
        Source: part 00005
```

<!-- signal: log_id, 43968-43968.000001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 43968-43968.000001 s.
```

<!-- signal: value, 43968-43968.000001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 43968-43968.000001 s.
```

```text
        Source: part 00006
```

<!-- signal: log_id, 43968-43968.000001 s, 13 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 43968-43968.000001 s.
```

<!-- signal: value, 43968-43968.000001 s, 13 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 43968-43968.000001 s.
```

```text
        Source: part 00007
```

<!-- signal: log_id, 43968-48028.000001 s, 66928 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 43968-48028.000001 s.
```

<!-- signal: value, 43968-48028.000001 s, 66928 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 43968-48028.000001 s.
```

```text
        Source: part 00008
```

<!-- signal: log_id, 48028-53786.000001 s, 97575 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 48028-53786.000001 s.
```

<!-- signal: value, 48028-53786.000001 s, 97575 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 48028-53786.000001 s.
```

```text
        Source: part 00009
```

<!-- signal: log_id, 53786-57584.000001 s, 97563 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 53786-57584.000001 s.
```

<!-- signal: value, 53786-57584.000001 s, 97563 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 53786-57584.000001 s.
```

```text
        Source: part 00010
```

<!-- signal: log_id, 57584-57584.000001 s, 12 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 57584-57584.000001 s.
```

<!-- signal: value, 57584-57584.000001 s, 12 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 57584-57584.000001 s.
```

```text
        Source: part 00011
```

<!-- signal: log_id, 57584-60147.000001 s, 66994 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 57584-60147.000001 s.
```

<!-- signal: value, 57584-60147.000001 s, 66994 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 57584-60147.000001 s.
```

```text
        Source: part 00012
```

<!-- signal: log_id, 60147-63989.000001 s, 97548 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 60147-63989.000001 s.
```

<!-- signal: value, 60147-63989.000001 s, 97548 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 60147-63989.000001 s.
```

```text
        Source: part 00013
```

<!-- signal: log_id, 63989-63989.000001 s, 16 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 63989-63989.000001 s.
```

<!-- signal: value, 63989-63989.000001 s, 16 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 63989-63989.000001 s.
```

```text
        Source: part 00014
```

<!-- signal: log_id, 63989-67315.000001 s, 97564 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 63989-67315.000001 s.
```

<!-- signal: value, 63989-67315.000001 s, 97564 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 63989-67315.000001 s.
```

```text
        Source: part 00015
```

<!-- signal: log_id, 67315-69479.000001 s, 67016 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 67315-69479.000001 s.
```

<!-- signal: value, 67315-69479.000001 s, 67016 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 67315-69479.000001 s.
```

```text
        Source: part 00016
```

<!-- signal: log_id, 69479-72625.000001 s, 97563 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 69479-72625.000001 s.
```

<!-- signal: value, 69479-72625.000001 s, 97563 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 69479-72625.000001 s.
```

```text
        Source: part 00017
```

<!-- signal: log_id, 72625-72629.000001 s, 34 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 72625-72629.000001 s.
```

<!-- signal: value, 72625-72629.000001 s, 34 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 72625-72629.000001 s.
```

```text
        Source: part 00018
```

<!-- signal: log_id, 72629-81509.000001 s, 97597 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 72629-81509.000001 s.
```

<!-- signal: value, 72629-81509.000001 s, 97597 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 72629-81509.000001 s.
```

```text
        Source: part 00019
```

<!-- signal: log_id, 81509-86390.000001 s, 42924 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 81509-86390.000001 s.
```

<!-- signal: value, 81509-86390.000001 s, 42924 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 81509-86390.000001 s.
```

```text
      Source: cmdb_id=frontend-1, log_name=log_frontend-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 7-4457.000001 s, 24026 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 7-4457.000001 s.
```

<!-- signal: value, 7-4457.000001 s, 24026 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 7-4457.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 4457-20718.000001 s, 97097 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 4457-20718.000001 s.
```

<!-- signal: value, 4457-20718.000001 s, 97097 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 4457-20718.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 20718-36858.000001 s, 97097 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 20718-36858.000001 s.
```

<!-- signal: value, 20718-36858.000001 s, 97097 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 20718-36858.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 36858-40909.000001 s, 67950 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 36858-40909.000001 s.
```

<!-- signal: value, 36858-40909.000001 s, 67950 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 36858-40909.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: log_id, 40909-46279.000001 s, 97026 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 40909-46279.000001 s.
```

<!-- signal: value, 40909-46279.000001 s, 97026 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 40909-46279.000001 s.
```

```text
        Source: part 00005
```

<!-- signal: log_id, 46279-46279.000001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 46279-46279.000001 s.
```

<!-- signal: value, 46279-46279.000001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 46279-46279.000001 s.
```

```text
        Source: part 00006
```

<!-- signal: log_id, 46279-51329.000001 s, 97024 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 46279-51329.000001 s.
```

<!-- signal: value, 46279-51329.000001 s, 97024 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 46279-51329.000001 s.
```

```text
        Source: part 00007
```

<!-- signal: log_id, 51329-51329.000001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 51329-51329.000001 s.
```

<!-- signal: value, 51329-51329.000001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 51329-51329.000001 s.
```

```text
        Source: part 00008
```

<!-- signal: log_id, 51329-56099.000001 s, 68088 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 51329-56099.000001 s.
```

<!-- signal: value, 51329-56099.000001 s, 68088 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 51329-56099.000001 s.
```

```text
        Source: part 00009
```

<!-- signal: log_id, 56099-61779.000001 s, 97030 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 56099-61779.000001 s.
```

<!-- signal: value, 56099-61779.000001 s, 97030 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 56099-61779.000001 s.
```

```text
        Source: part 00010
```

<!-- signal: log_id, 61779-67550.000001 s, 97030 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 61779-67550.000001 s.
```

<!-- signal: value, 61779-67550.000001 s, 97030 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 61779-67550.000001 s.
```

```text
        Source: part 00011
```

<!-- signal: log_id, 67550-71527.000001 s, 68084 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 67550-71527.000001 s.
```

<!-- signal: value, 67550-71527.000001 s, 68084 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 67550-71527.000001 s.
```

```text
        Source: part 00012
```

<!-- signal: log_id, 71527-78970.000001 s, 97056 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 71527-78970.000001 s.
```

<!-- signal: value, 71527-78970.000001 s, 97056 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 71527-78970.000001 s.
```

```text
        Source: part 00013
```

<!-- signal: log_id, 78970-78970.000001 s, 20 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 78970-78970.000001 s.
```

<!-- signal: value, 78970-78970.000001 s, 20 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 78970-78970.000001 s.
```

```text
        Source: part 00014
```

<!-- signal: log_id, 78970-86390.000001 s, 54800 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 78970-86390.000001 s.
```

<!-- signal: value, 78970-86390.000001 s, 54800 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 78970-86390.000001 s.
```

```text
      Source: cmdb_id=frontend-2, log_name=log_frontend-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 3-15243.000001 s, 97118 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 3-15243.000001 s.
```

<!-- signal: value, 3-15243.000001 s, 97118 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 3-15243.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 15243-15243.000001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 15243-15243.000001 s.
```

<!-- signal: value, 15243-15243.000001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 15243-15243.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 15243-17033.000001 s, 13149 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 15243-17033.000001 s.
```

<!-- signal: value, 15243-17033.000001 s, 13149 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 15243-17033.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 17033-33184.000001 s, 97066 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 17033-33184.000001 s.
```

<!-- signal: value, 17033-33184.000001 s, 97066 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 17033-33184.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: log_id, 33184-40163.000001 s, 97057 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 33184-40163.000001 s.
```

<!-- signal: value, 33184-40163.000001 s, 97057 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 33184-40163.000001 s.
```

```text
        Source: part 00005
```

<!-- signal: log_id, 40163-40163.000001 s, 9 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 40163-40163.000001 s.
```

<!-- signal: value, 40163-40163.000001 s, 9 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 40163-40163.000001 s.
```

```text
        Source: part 00006
```

<!-- signal: log_id, 40163-43402.000001 s, 68012 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 40163-43402.000001 s.
```

<!-- signal: value, 40163-43402.000001 s, 68012 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 40163-43402.000001 s.
```

```text
        Source: part 00007
```

<!-- signal: log_id, 43402-54234.000001 s, 97050 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 43402-54234.000001 s.
```

<!-- signal: value, 43402-54234.000001 s, 97050 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 43402-54234.000001 s.
```

```text
        Source: part 00008
```

<!-- signal: log_id, 54234-62105.000001 s, 97050 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 54234-62105.000001 s.
```

<!-- signal: value, 54234-62105.000001 s, 97050 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 54234-62105.000001 s.
```

```text
        Source: part 00009
```

<!-- signal: log_id, 62105-66734.000001 s, 68044 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 62105-66734.000001 s.
```

<!-- signal: value, 62105-66734.000001 s, 68044 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 62105-66734.000001 s.
```

```text
        Source: part 00010
```

<!-- signal: log_id, 66734-72015.000001 s, 97039 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 66734-72015.000001 s.
```

<!-- signal: value, 66734-72015.000001 s, 97039 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 66734-72015.000001 s.
```

```text
        Source: part 00011
```

<!-- signal: log_id, 72015-72025.000001 s, 21 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 72015-72025.000001 s.
```

<!-- signal: value, 72015-72025.000001 s, 21 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 72015-72025.000001 s.
```

```text
        Source: part 00012
```

<!-- signal: log_id, 72025-78785.000001 s, 97047 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 72025-78785.000001 s.
```

<!-- signal: value, 72025-78785.000001 s, 97047 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 72025-78785.000001 s.
```

```text
        Source: part 00013
```

<!-- signal: log_id, 78785-78785.000001 s, 13 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 78785-78785.000001 s.
```

<!-- signal: value, 78785-78785.000001 s, 13 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 78785-78785.000001 s.
```

```text
        Source: part 00014
```

<!-- signal: log_id, 78785-86396.000001 s, 27879 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 78785-86396.000001 s.
```

<!-- signal: value, 78785-86396.000001 s, 27879 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 78785-86396.000001 s.
```

```text
      Source: cmdb_id=paymentservice-0, log_name=log_paymentservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 12-86373.000001 s, 3296 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 12-86373.000001 s.
```

<!-- signal: value, 12-86373.000001 s, 3296 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 12-86373.000001 s.
```

```text
      Source: cmdb_id=paymentservice-1, log_name=log_paymentservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 106-86398.000001 s, 3296 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 106-86398.000001 s.
```

<!-- signal: value, 106-86398.000001 s, 3296 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 106-86398.000001 s.
```

```text
      Source: cmdb_id=paymentservice-2, log_name=log_paymentservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 2-86334.000001 s, 3297 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 2-86334.000001 s.
```

<!-- signal: value, 2-86334.000001 s, 3297 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 2-86334.000001 s.
```

```text
      Source: cmdb_id=productcatalogservice-0, log_name=log_productcatalogservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 2-5342.000001 s, 30256 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 2-5342.000001 s.
```

<!-- signal: value, 2-5342.000001 s, 30256 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 2-5342.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 5342-25252.000001 s, 105960 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 5342-25252.000001 s.
```

<!-- signal: value, 5342-25252.000001 s, 105960 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 5342-25252.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 25252-25322.000001 s, 264 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 25252-25322.000001 s.
```

<!-- signal: value, 25252-25322.000001 s, 264 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 25252-25322.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 25322-39153.000001 s, 106224 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 25322-39153.000001 s.
```

<!-- signal: value, 25322-39153.000001 s, 106224 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 25322-39153.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: log_id, 39153-42153.000001 s, 49696 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 39153-42153.000001 s.
```

<!-- signal: value, 39153-42153.000001 s, 49696 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 39153-42153.000001 s.
```

```text
        Source: part 00005
```

<!-- signal: log_id, 42153-49323.000001 s, 106009 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 42153-49323.000001 s.
```

<!-- signal: value, 42153-49323.000001 s, 106009 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 42153-49323.000001 s.
```

```text
        Source: part 00006
```

<!-- signal: log_id, 49323-49323.000001 s, 14 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 49323-49323.000001 s.
```

<!-- signal: value, 49323-49323.000001 s, 14 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 49323-49323.000001 s.
```

```text
        Source: part 00007
```

<!-- signal: log_id, 49323-57103.000001 s, 105873 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 49323-57103.000001 s.
```

<!-- signal: value, 49323-57103.000001 s, 105873 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 49323-57103.000001 s.
```

```text
        Source: part 00008
```

<!-- signal: log_id, 57103-57103.000001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 57103-57103.000001 s.
```

<!-- signal: value, 57103-57103.000001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 57103-57103.000001 s.
```

```text
        Source: part 00009
```

<!-- signal: log_id, 57103-57113.000001 s, 149 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 57103-57113.000001 s.
```

<!-- signal: value, 57103-57113.000001 s, 149 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 57103-57113.000001 s.
```

```text
        Source: part 00010
```

<!-- signal: log_id, 57113-60083.000001 s, 50098 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 57113-60083.000001 s.
```

<!-- signal: value, 57113-60083.000001 s, 50098 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 57113-60083.000001 s.
```

```text
        Source: part 00011
```

<!-- signal: log_id, 60083-66183.000001 s, 106314 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 60083-66183.000001 s.
```

<!-- signal: value, 60083-66183.000001 s, 106314 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 60083-66183.000001 s.
```

```text
        Source: part 00012
```

<!-- signal: log_id, 66183-66183.000001 s, 19 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 66183-66183.000001 s.
```

<!-- signal: value, 66183-66183.000001 s, 19 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 66183-66183.000001 s.
```

```text
        Source: part 00013
```

<!-- signal: log_id, 66183-71564.000001 s, 106333 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 66183-71564.000001 s.
```

<!-- signal: value, 66183-71564.000001 s, 106333 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 66183-71564.000001 s.
```

```text
        Source: part 00014
```

<!-- signal: log_id, 71564-74374.000001 s, 49478 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 71564-74374.000001 s.
```

<!-- signal: value, 71564-74374.000001 s, 49478 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 71564-74374.000001 s.
```

```text
        Source: part 00015
```

<!-- signal: log_id, 74374-86394.000001 s, 90226 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 74374-86394.000001 s.
```

<!-- signal: value, 74374-86394.000001 s, 90226 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 74374-86394.000001 s.
```

```text
      Source: cmdb_id=productcatalogservice-1, log_name=log_productcatalogservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 9-18940.000001 s, 105907 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 9-18940.000001 s.
```

<!-- signal: value, 9-18940.000001 s, 105907 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 9-18940.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 18940-32990.000001 s, 66011 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 18940-32990.000001 s.
```

<!-- signal: value, 18940-32990.000001 s, 66011 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 18940-32990.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 32990-41341.000001 s, 106176 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 32990-41341.000001 s.
```

<!-- signal: value, 32990-41341.000001 s, 106176 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 32990-41341.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 41341-48131.000001 s, 106176 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 41341-48131.000001 s.
```

<!-- signal: value, 41341-48131.000001 s, 106176 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 41341-48131.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: log_id, 48131-52601.000001 s, 49792 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 48131-52601.000001 s.
```

<!-- signal: value, 48131-52601.000001 s, 49792 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 48131-52601.000001 s.
```

```text
        Source: part 00005
```

<!-- signal: log_id, 52601-59281.000001 s, 106317 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 52601-59281.000001 s.
```

<!-- signal: value, 52601-59281.000001 s, 106317 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 52601-59281.000001 s.
```

```text
        Source: part 00006
```

<!-- signal: log_id, 59281-65411.000001 s, 106292 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 59281-65411.000001 s.
```

<!-- signal: value, 59281-65411.000001 s, 106292 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 59281-65411.000001 s.
```

```text
        Source: part 00007
```

<!-- signal: log_id, 65411-65411.000001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 65411-65411.000001 s.
```

<!-- signal: value, 65411-65411.000001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 65411-65411.000001 s.
```

```text
        Source: part 00008
```

<!-- signal: log_id, 65411-65411.000001 s, 24 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 65411-65411.000001 s.
```

<!-- signal: value, 65411-65411.000001 s, 24 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 65411-65411.000001 s.
```

```text
        Source: part 00009
```

<!-- signal: log_id, 65411-68031.000001 s, 49510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 65411-68031.000001 s.
```

<!-- signal: value, 65411-68031.000001 s, 49510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 65411-68031.000001 s.
```

```text
        Source: part 00010
```

<!-- signal: log_id, 68031-73512.000001 s, 106223 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 68031-73512.000001 s.
```

<!-- signal: value, 68031-73512.000001 s, 106223 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 68031-73512.000001 s.
```

```text
        Source: part 00011
```

<!-- signal: log_id, 73512-86392.000001 s, 104298 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 73512-86392.000001 s.
```

<!-- signal: value, 73512-86392.000001 s, 104298 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 73512-86392.000001 s.
```

```text
      Source: cmdb_id=productcatalogservice-2, log_name=log_productcatalogservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 4-9024.000001 s, 51623 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 4-9024.000001 s.
```

<!-- signal: value, 4-9024.000001 s, 51623 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 4-9024.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 9024-30635.000001 s, 104962 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 9024-30635.000001 s.
```

<!-- signal: value, 9024-30635.000001 s, 104962 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 9024-30635.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 30635-30635.000001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 30635-30635.000001 s.
```

<!-- signal: value, 30635-30635.000001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 30635-30635.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 30635-30635.000001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 30635-30635.000001 s.
```

<!-- signal: value, 30635-30635.000001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 30635-30635.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: log_id, 30635-30735.000001 s, 604 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 30635-30735.000001 s.
```

<!-- signal: value, 30635-30735.000001 s, 604 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 30635-30735.000001 s.
```

```text
        Source: part 00005
```

<!-- signal: log_id, 30735-40425.000001 s, 105571 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 30735-40425.000001 s.
```

<!-- signal: value, 30735-40425.000001 s, 105571 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 30735-40425.000001 s.
```

```text
        Source: part 00006
```

<!-- signal: log_id, 40425-43405.000001 s, 51002 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 40425-43405.000001 s.
```

<!-- signal: value, 40425-43405.000001 s, 51002 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 40425-43405.000001 s.
```

```text
        Source: part 00007
```

<!-- signal: log_id, 43405-51065.000001 s, 105013 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 43405-51065.000001 s.
```

<!-- signal: value, 43405-51065.000001 s, 105013 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 43405-51065.000001 s.
```

```text
        Source: part 00008
```

<!-- signal: log_id, 51065-51085.000001 s, 325 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 51065-51085.000001 s.
```

<!-- signal: value, 51065-51085.000001 s, 325 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 51065-51085.000001 s.
```

```text
        Source: part 00009
```

<!-- signal: log_id, 51085-58326.000001 s, 105338 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 51085-58326.000001 s.
```

<!-- signal: value, 51085-58326.000001 s, 105338 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 51085-58326.000001 s.
```

```text
        Source: part 00010
```

<!-- signal: log_id, 58326-61326.000001 s, 51468 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 58326-61326.000001 s.
```

<!-- signal: value, 58326-61326.000001 s, 51468 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 58326-61326.000001 s.
```

```text
        Source: part 00011
```

<!-- signal: log_id, 61326-67256.000001 s, 105614 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 61326-67256.000001 s.
```

<!-- signal: value, 61326-67256.000001 s, 105614 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 61326-67256.000001 s.
```

```text
        Source: part 00012
```

<!-- signal: log_id, 67256-72616.000001 s, 105614 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 67256-72616.000001 s.
```

<!-- signal: value, 67256-72616.000001 s, 105614 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 67256-72616.000001 s.
```

```text
        Source: part 00013
```

<!-- signal: log_id, 72616-76026.000001 s, 50916 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 72616-76026.000001 s.
```

<!-- signal: value, 72616-76026.000001 s, 50916 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 72616-76026.000001 s.
```

```text
        Source: part 00014
```

<!-- signal: log_id, 76026-86397.000001 s, 68971 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 76026-86397.000001 s.
```

<!-- signal: value, 76026-86397.000001 s, 68971 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 76026-86397.000001 s.
```

```text
      Source: cmdb_id=recommendationservice-0, log_name=log_recommendationservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 3-61703.000001 s, 85999 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 3-61703.000001 s.
```

<!-- signal: value, 3-61703.000001 s, 85999 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 3-61703.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 61703-86394.000001 s, 46791 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 61703-86394.000001 s.
```

<!-- signal: value, 61703-86394.000001 s, 46791 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 61703-86394.000001 s.
```

```text
      Source: cmdb_id=recommendationservice-1, log_name=log_recommendationservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 7-49718.000001 s, 60383 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 7-49718.000001 s.
```

<!-- signal: value, 7-49718.000001 s, 60383 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 7-49718.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 49728-86398.000001 s, 72392 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 49728-86398.000001 s.
```

<!-- signal: value, 49728-86398.000001 s, 72392 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 49728-86398.000001 s.
```

```text
      Source: cmdb_id=recommendationservice-2, log_name=log_recommendationservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 1-61732.000001 s, 85996 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 1-61732.000001 s.
```

<!-- signal: value, 1-61732.000001 s, 85996 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 1-61732.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 61732-86392.000001 s, 46725 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 61732-86392.000001 s.
```

<!-- signal: value, 61732-86392.000001 s, 46725 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 61732-86392.000001 s.
```

```text
      Source: cmdb_id=redis-cart-0, log_name=log_redis-cart-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 34-85938.000001 s, 112 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 34-85938.000001 s.
```

<!-- signal: value, 34-85938.000001 s, 112 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 34-85938.000001 s.
```

```text
      Source: cmdb_id=shippingservice-0, log_name=log_shippingservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 4-86396.000001 s, 40309 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 4-86396.000001 s.
```

<!-- signal: value, 4-86396.000001 s, 40309 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 4-86396.000001 s.
```

```text
      Source: cmdb_id=shippingservice-1, log_name=log_shippingservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 7-46828.000001 s, 16610 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 7-46828.000001 s.
```

<!-- signal: value, 7-46828.000001 s, 16610 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 7-46828.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 46828-86399.000001 s, 23721 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 46828-86399.000001 s.
```

<!-- signal: value, 46828-86399.000001 s, 23721 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 46828-86399.000001 s.
```

```text
      Source: cmdb_id=shippingservice-2, log_name=log_shippingservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 3-86395.000001 s, 40372 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 3-86395.000001 s.
```

<!-- signal: value, 3-86395.000001 s, 40372 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 3-86395.000001 s.
```

```text
    Source: log_service.csv
      Source: cmdb_id=adservice-0, log_name=log_adservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 5-39624.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 5-39624.000001 s.
```

<!-- signal: value, 5-39624.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 5-39624.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 39624-56485.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 39624-56485.000001 s.
```

<!-- signal: value, 39624-56485.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 39624-56485.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 56485-70252.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 56485-70252.000001 s.
```

<!-- signal: value, 56485-70252.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 56485-70252.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 70252-86399.000001 s, 176854 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 70252-86399.000001 s.
```

<!-- signal: value, 70252-86399.000001 s, 176854 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 70252-86399.000001 s.
```

```text
      Source: cmdb_id=adservice-1, log_name=log_adservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 66568-66630.000001 s, 1473 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 66568-66630.000001 s.
```

<!-- signal: value, 66568-66630.000001 s, 1473 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 66568-66630.000001 s.
```

```text
      Source: cmdb_id=adservice-2, log_name=log_adservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 66569-66579.000001 s, 243 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 66569-66579.000001 s.
```

<!-- signal: value, 66569-66579.000001 s, 243 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 66569-66579.000001 s.
```

```text
      Source: cmdb_id=cartservice-0, log_name=log_cartservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 1-20016.000001 s, 83574 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 1-20016.000001 s.
```

<!-- signal: value, 1-20016.000001 s, 83574 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 1-20016.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 20016-53797.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 20016-53797.000001 s.
```

<!-- signal: value, 20016-53797.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 20016-53797.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 53797-72616.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 53797-72616.000001 s.
```

<!-- signal: value, 53797-72616.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 53797-72616.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 72617-86399.000001 s, 91530 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 72617-86399.000001 s.
```

<!-- signal: value, 72617-86399.000001 s, 91530 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 72617-86399.000001 s.
```

```text
      Source: cmdb_id=cartservice-1, log_name=log_cartservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 1-38154.000001 s, 170614 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 1-38154.000001 s.
```

<!-- signal: value, 1-38154.000001 s, 170614 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 1-38154.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 38154-60650.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 38154-60650.000001 s.
```

<!-- signal: value, 38154-60650.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 38154-60650.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 60650-85504.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 60650-85504.000001 s.
```

<!-- signal: value, 60650-85504.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 60650-85504.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 85504-86399.000001 s, 4492 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 85504-86399.000001 s.
```

<!-- signal: value, 85504-86399.000001 s, 4492 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 85504-86399.000001 s.
```

```text
      Source: cmdb_id=cartservice-2, log_name=log_cartservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 0-44694.000001 s, 257652 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 0-44694.000001 s.
```

<!-- signal: value, 0-44694.000001 s, 257652 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 0-44694.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 44694-66926.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 44694-66926.000001 s.
```

<!-- signal: value, 44694-66926.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 44694-66926.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 66926-86399.000001 s, 179627 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 66926-86399.000001 s.
```

<!-- signal: value, 66926-86399.000001 s, 179627 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 66926-86399.000001 s.
```

```text
      Source: cmdb_id=checkoutservice-0, log_name=log_checkoutservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 6-86384.000001 s, 9629 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 6-86384.000001 s.
```

<!-- signal: value, 6-86384.000001 s, 9629 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 6-86384.000001 s.
```

```text
      Source: cmdb_id=checkoutservice-1, log_name=log_checkoutservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 1-86383.000001 s, 9630 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 1-86383.000001 s.
```

<!-- signal: value, 1-86383.000001 s, 9630 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 1-86383.000001 s.
```

```text
      Source: cmdb_id=checkoutservice-2, log_name=log_checkoutservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 117-86397.000001 s, 9621 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 117-86397.000001 s.
```

<!-- signal: value, 117-86397.000001 s, 9621 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 117-86397.000001 s.
```

```text
      Source: cmdb_id=currencyservice-0, log_name=log_currencyservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 1-21286.000001 s, 53637 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 1-21286.000001 s.
```

<!-- signal: value, 1-21286.000001 s, 53637 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 1-21286.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 21286-66748.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 21286-66748.000001 s.
```

<!-- signal: value, 21286-66748.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 21286-66748.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 66748-86399.000001 s, 111304 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 66748-86399.000001 s.
```

<!-- signal: value, 66748-86399.000001 s, 111304 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 66748-86399.000001 s.
```

```text
      Source: cmdb_id=currencyservice-1, log_name=log_currencyservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 0-43961.000001 s, 150840 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 0-43961.000001 s.
```

<!-- signal: value, 0-43961.000001 s, 150840 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 0-43961.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 43961-80981.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 43961-80981.000001 s.
```

<!-- signal: value, 43961-80981.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 43961-80981.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 80983-86399.000001 s, 13920 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 80983-86399.000001 s.
```

<!-- signal: value, 80983-86399.000001 s, 13920 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 80983-86399.000001 s.
```

```text
      Source: cmdb_id=currencyservice-2, log_name=log_currencyservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 0-58743.000001 s, 248224 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 0-58743.000001 s.
```

<!-- signal: value, 0-58743.000001 s, 248224 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 0-58743.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 58743-86399.000001 s, 178649 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 58743-86399.000001 s.
```

<!-- signal: value, 58743-86399.000001 s, 178649 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 58743-86399.000001 s.
```

```text
      Source: cmdb_id=emailservice-0, log_name=log_emailservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 106-86384.000001 s, 3350 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 106-86384.000001 s.
```

<!-- signal: value, 106-86384.000001 s, 3350 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 106-86384.000001 s.
```

```text
      Source: cmdb_id=emailservice-1, log_name=log_emailservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 97-86397.000001 s, 3194 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 97-86397.000001 s.
```

<!-- signal: value, 97-86397.000001 s, 3194 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 97-86397.000001 s.
```

```text
      Source: cmdb_id=emailservice-2, log_name=log_emailservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 1-86373.000001 s, 3194 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 1-86373.000001 s.
```

<!-- signal: value, 1-86373.000001 s, 3194 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 1-86373.000001 s.
```

```text
      Source: cmdb_id=frontend-0, log_name=log_frontend-service_application
        Source: part 00000
```

<!-- signal: log_id, 5-41156.000001 s, 73757 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 5-41156.000001 s.
```

<!-- signal: value, 5-41156.000001 s, 73757 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 5-41156.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 41156-86399.000001 s, 235165 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 41156-86399.000001 s.
```

<!-- signal: value, 41156-86399.000001 s, 235165 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 41156-86399.000001 s.
```

```text
      Source: cmdb_id=frontend-1, log_name=log_frontend-service_application
        Source: part 00000
```

<!-- signal: log_id, 2-18495.000001 s, 26979 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 2-18495.000001 s.
```

<!-- signal: value, 2-18495.000001 s, 26979 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 2-18495.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 18495-86398.000001 s, 226928 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 18495-86398.000001 s.
```

<!-- signal: value, 18495-86398.000001 s, 226928 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 18495-86398.000001 s.
```

```text
      Source: cmdb_id=frontend-2, log_name=log_frontend-service_application
        Source: part 00000
```

<!-- signal: log_id, 0-20209.000001 s, 35216 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 0-20209.000001 s.
```

<!-- signal: value, 0-20209.000001 s, 35216 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 0-20209.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 20209-86394.000001 s, 190515 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 20209-86394.000001 s.
```

<!-- signal: value, 20209-86394.000001 s, 190515 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 20209-86394.000001 s.
```

```text
      Source: cmdb_id=paymentservice-0, log_name=log_paymentservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 6-86373.000001 s, 6392 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 6-86373.000001 s.
```

<!-- signal: value, 6-86373.000001 s, 6392 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 6-86373.000001 s.
```

```text
      Source: cmdb_id=paymentservice-1, log_name=log_paymentservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 97-86397.000001 s, 6392 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 97-86397.000001 s.
```

<!-- signal: value, 97-86397.000001 s, 6392 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 97-86397.000001 s.
```

```text
      Source: cmdb_id=paymentservice-2, log_name=log_paymentservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 1-86326.000001 s, 6390 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 1-86326.000001 s.
```

<!-- signal: value, 1-86326.000001 s, 6390 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 1-86326.000001 s.
```

```text
      Source: cmdb_id=productcatalogservice-0, log_name=log_productcatalogservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 29920-29986.000001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 29920-29986.000001 s.
```

<!-- signal: value, 29920-29986.000001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 29920-29986.000001 s.
```

```text
      Source: cmdb_id=productcatalogservice-1, log_name=log_productcatalogservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 29906-55628.000001 s, 116 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 29906-55628.000001 s.
```

<!-- signal: value, 29906-55628.000001 s, 116 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 29906-55628.000001 s.
```

```text
      Source: cmdb_id=productcatalogservice-2, log_name=log_productcatalogservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 29918-29995.000001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 29918-29995.000001 s.
```

<!-- signal: value, 29918-29995.000001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 29918-29995.000001 s.
```

```text
      Source: cmdb_id=recommendationservice-0, log_name=log_recommendationservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 1-74169.000001 s, 52333 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 1-74169.000001 s.
```

<!-- signal: value, 1-74169.000001 s, 52333 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 1-74169.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 74169-86399.000001 s, 5903 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 74169-86399.000001 s.
```

<!-- signal: value, 74169-86399.000001 s, 5903 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 74169-86399.000001 s.
```

```text
      Source: cmdb_id=recommendationservice-1, log_name=log_recommendationservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 0-86399.000001 s, 58319 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 0-86399.000001 s.
```

<!-- signal: value, 0-86399.000001 s, 58319 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 0-86399.000001 s.
```

```text
      Source: cmdb_id=recommendationservice-2, log_name=log_recommendationservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 1-86399.000001 s, 58236 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 1-86399.000001 s.
```

<!-- signal: value, 1-86399.000001 s, 58236 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 1-86399.000001 s.
```

```text
      Source: cmdb_id=redis-cart-0, log_name=log_redis-cart-service_application
        Source: part 00000
```

<!-- signal: log_id, 81-86138.000001 s, 1070 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 81-86138.000001 s.
```

<!-- signal: value, 81-86138.000001 s, 1070 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 81-86138.000001 s.
```

```text
      Source: cmdb_id=shippingservice-0, log_name=log_shippingservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 4-86394.000001 s, 45125 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 4-86394.000001 s.
```

<!-- signal: value, 4-86394.000001 s, 45125 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 4-86394.000001 s.
```

```text
      Source: cmdb_id=shippingservice-1, log_name=log_shippingservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 1-86397.000001 s, 45144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 1-86397.000001 s.
```

<!-- signal: value, 1-86397.000001 s, 45144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 1-86397.000001 s.
```

```text
      Source: cmdb_id=shippingservice-2, log_name=log_shippingservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 1-86397.000001 s, 45138 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 1-86397.000001 s.
```

<!-- signal: value, 1-86397.000001 s, 45138 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 1-86397.000001 s.
```

```text
  Source: metrics
    Source: metric_container.csv
      Source: all rows
        Source: part 00000
```

<!-- signal: cmdb_id, 0-6060.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 0-6060.000001 s.
```

<!-- signal: kpi_name, 0-6060.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 0-6060.000001 s.
```

<!-- signal: value, 0-6060.000001 s, 262144 values -->
![value](../240/signal-379-value.svg)

```text
          Channel value: OpenRCA metric_container value, 0-6060.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: cmdb_id, 6060-12180.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 6060-12180.000001 s.
```

<!-- signal: kpi_name, 6060-12180.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 6060-12180.000001 s.
```

<!-- signal: value, 6060-12180.000001 s, 262144 values -->
![value](../240/signal-382-value.svg)

```text
          Channel value: OpenRCA metric_container value, 6060-12180.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: cmdb_id, 12180-18300.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 12180-18300.000001 s.
```

<!-- signal: kpi_name, 12180-18300.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 12180-18300.000001 s.
```

<!-- signal: value, 12180-18300.000001 s, 262144 values -->
![value](../240/signal-385-value.svg)

```text
          Channel value: OpenRCA metric_container value, 12180-18300.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: cmdb_id, 18300-24420.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 18300-24420.000001 s.
```

<!-- signal: kpi_name, 18300-24420.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 18300-24420.000001 s.
```

<!-- signal: value, 18300-24420.000001 s, 262144 values -->
![value](../240/signal-388-value.svg)

```text
          Channel value: OpenRCA metric_container value, 18300-24420.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: cmdb_id, 24420-30540.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 24420-30540.000001 s.
```

<!-- signal: kpi_name, 24420-30540.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 24420-30540.000001 s.
```

<!-- signal: value, 24420-30540.000001 s, 262144 values -->
![value](../240/signal-391-value.svg)

```text
          Channel value: OpenRCA metric_container value, 24420-30540.000001 s.
```

```text
        Source: part 00005
```

<!-- signal: cmdb_id, 30540-36660.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 30540-36660.000001 s.
```

<!-- signal: kpi_name, 30540-36660.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 30540-36660.000001 s.
```

<!-- signal: value, 30540-36660.000001 s, 262144 values -->
![value](../240/signal-394-value.svg)

```text
          Channel value: OpenRCA metric_container value, 30540-36660.000001 s.
```

```text
        Source: part 00006
```

<!-- signal: cmdb_id, 36660-42780.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 36660-42780.000001 s.
```

<!-- signal: kpi_name, 36660-42780.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 36660-42780.000001 s.
```

<!-- signal: value, 36660-42780.000001 s, 262144 values -->
![value](../240/signal-397-value.svg)

```text
          Channel value: OpenRCA metric_container value, 36660-42780.000001 s.
```

```text
        Source: part 00007
```

<!-- signal: cmdb_id, 42780-48900.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 42780-48900.000001 s.
```

<!-- signal: kpi_name, 42780-48900.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 42780-48900.000001 s.
```

<!-- signal: value, 42780-48900.000001 s, 262144 values -->
![value](../240/signal-400-value.svg)

```text
          Channel value: OpenRCA metric_container value, 42780-48900.000001 s.
```

```text
        Source: part 00008
```

<!-- signal: cmdb_id, 48900-55020.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 48900-55020.000001 s.
```

<!-- signal: kpi_name, 48900-55020.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 48900-55020.000001 s.
```

<!-- signal: value, 48900-55020.000001 s, 262144 values -->
![value](../240/signal-403-value.svg)

```text
          Channel value: OpenRCA metric_container value, 48900-55020.000001 s.
```

```text
        Source: part 00009
```

<!-- signal: cmdb_id, 55020-61140.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 55020-61140.000001 s.
```

<!-- signal: kpi_name, 55020-61140.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 55020-61140.000001 s.
```

<!-- signal: value, 55020-61140.000001 s, 262144 values -->
![value](../240/signal-406-value.svg)

```text
          Channel value: OpenRCA metric_container value, 55020-61140.000001 s.
```

```text
        Source: part 00010
```

<!-- signal: cmdb_id, 61140-67200.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 61140-67200.000001 s.
```

<!-- signal: kpi_name, 61140-67200.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 61140-67200.000001 s.
```

<!-- signal: value, 61140-67200.000001 s, 262144 values -->
![value](../240/signal-409-value.svg)

```text
          Channel value: OpenRCA metric_container value, 61140-67200.000001 s.
```

```text
        Source: part 00011
```

<!-- signal: cmdb_id, 67200-73320.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 67200-73320.000001 s.
```

<!-- signal: kpi_name, 67200-73320.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 67200-73320.000001 s.
```

<!-- signal: value, 67200-73320.000001 s, 262144 values -->
![value](../240/signal-412-value.svg)

```text
          Channel value: OpenRCA metric_container value, 67200-73320.000001 s.
```

```text
        Source: part 00012
```

<!-- signal: cmdb_id, 73320-79500.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 73320-79500.000001 s.
```

<!-- signal: kpi_name, 73320-79500.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 73320-79500.000001 s.
```

<!-- signal: value, 73320-79500.000001 s, 262144 values -->
![value](../240/signal-415-value.svg)

```text
          Channel value: OpenRCA metric_container value, 73320-79500.000001 s.
```

```text
        Source: part 00013
```

<!-- signal: cmdb_id, 79500-85560.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 79500-85560.000001 s.
```

<!-- signal: kpi_name, 79500-85560.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 79500-85560.000001 s.
```

<!-- signal: value, 79500-85560.000001 s, 262144 values -->
![value](../240/signal-418-value.svg)

```text
          Channel value: OpenRCA metric_container value, 79500-85560.000001 s.
```

```text
        Source: part 00014
```

<!-- signal: cmdb_id, 85560-86340.000001 s, 33770 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 85560-86340.000001 s.
```

<!-- signal: kpi_name, 85560-86340.000001 s, 33770 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 85560-86340.000001 s.
```

<!-- signal: value, 85560-86340.000001 s, 33770 values -->
![value](../240/signal-421-value.svg)

```text
          Channel value: OpenRCA metric_container value, 85560-86340.000001 s.
```

```text
    Source: metric_mesh.csv
      Source: all rows
        Source: part 00000
```

<!-- signal: cmdb_id, 0-11520.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_mesh cmdb_id, 0-11520.000001 s.
```

<!-- signal: kpi_name, 0-11520.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_mesh kpi_name, 0-11520.000001 s.
```

<!-- signal: value, 0-11520.000001 s, 262144 values -->
![value](../240/signal-424-value.svg)

```text
          Channel value: OpenRCA metric_mesh value, 0-11520.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: cmdb_id, 11520-22860.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_mesh cmdb_id, 11520-22860.000001 s.
```

<!-- signal: kpi_name, 11520-22860.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_mesh kpi_name, 11520-22860.000001 s.
```

<!-- signal: value, 11520-22860.000001 s, 262144 values -->
![value](../240/signal-427-value.svg)

```text
          Channel value: OpenRCA metric_mesh value, 11520-22860.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: cmdb_id, 22860-33900.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_mesh cmdb_id, 22860-33900.000001 s.
```

<!-- signal: kpi_name, 22860-33900.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_mesh kpi_name, 22860-33900.000001 s.
```

<!-- signal: value, 22860-33900.000001 s, 262144 values -->
![value](../240/signal-430-value.svg)

```text
          Channel value: OpenRCA metric_mesh value, 22860-33900.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: cmdb_id, 33900-44880.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_mesh cmdb_id, 33900-44880.000001 s.
```

<!-- signal: kpi_name, 33900-44880.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_mesh kpi_name, 33900-44880.000001 s.
```

<!-- signal: value, 33900-44880.000001 s, 262144 values -->
![value](../240/signal-433-value.svg)

```text
          Channel value: OpenRCA metric_mesh value, 33900-44880.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: cmdb_id, 44880-55500.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_mesh cmdb_id, 44880-55500.000001 s.
```

<!-- signal: kpi_name, 44880-55500.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_mesh kpi_name, 44880-55500.000001 s.
```

<!-- signal: value, 44880-55500.000001 s, 262144 values -->
![value](../240/signal-436-value.svg)

```text
          Channel value: OpenRCA metric_mesh value, 44880-55500.000001 s.
```

```text
        Source: part 00005
```

<!-- signal: cmdb_id, 55500-66060.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_mesh cmdb_id, 55500-66060.000001 s.
```

<!-- signal: kpi_name, 55500-66060.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_mesh kpi_name, 55500-66060.000001 s.
```

<!-- signal: value, 55500-66060.000001 s, 262144 values -->
![value](../240/signal-439-value.svg)

```text
          Channel value: OpenRCA metric_mesh value, 55500-66060.000001 s.
```

```text
        Source: part 00006
```

<!-- signal: cmdb_id, 66060-76140.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_mesh cmdb_id, 66060-76140.000001 s.
```

<!-- signal: kpi_name, 66060-76140.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_mesh kpi_name, 66060-76140.000001 s.
```

<!-- signal: value, 66060-76140.000001 s, 262144 values -->
![value](../240/signal-442-value.svg)

```text
          Channel value: OpenRCA metric_mesh value, 66060-76140.000001 s.
```

```text
        Source: part 00007
```

<!-- signal: cmdb_id, 76140-86160.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_mesh cmdb_id, 76140-86160.000001 s.
```

<!-- signal: kpi_name, 76140-86160.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_mesh kpi_name, 76140-86160.000001 s.
```

<!-- signal: value, 76140-86160.000001 s, 262144 values -->
![value](../240/signal-445-value.svg)

```text
          Channel value: OpenRCA metric_mesh value, 76140-86160.000001 s.
```

```text
        Source: part 00008
```

<!-- signal: cmdb_id, 86160-86340.000001 s, 6252 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_mesh cmdb_id, 86160-86340.000001 s.
```

<!-- signal: kpi_name, 86160-86340.000001 s, 6252 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_mesh kpi_name, 86160-86340.000001 s.
```

<!-- signal: value, 86160-86340.000001 s, 6252 values -->
![value](../240/signal-448-value.svg)

```text
          Channel value: OpenRCA metric_mesh value, 86160-86340.000001 s.
```

```text
    Source: metric_node.csv
      Source: all rows
        Source: part 00000
```

<!-- signal: cmdb_id, 0-46200.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_node cmdb_id, 0-46200.000001 s.
```

<!-- signal: kpi_name, 0-46200.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_node kpi_name, 0-46200.000001 s.
```

<!-- signal: value, 0-46200.000001 s, 262144 values -->
![value](../240/signal-451-value.svg)

```text
          Channel value: OpenRCA metric_node value, 0-46200.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: cmdb_id, 46200-86340.000001 s, 228032 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_node cmdb_id, 46200-86340.000001 s.
```

<!-- signal: kpi_name, 46200-86340.000001 s, 228032 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_node kpi_name, 46200-86340.000001 s.
```

<!-- signal: value, 46200-86340.000001 s, 228032 values -->
![value](../240/signal-454-value.svg)

```text
          Channel value: OpenRCA metric_node value, 46200-86340.000001 s.
```

```text
    Source: metric_runtime.csv
      Source: all rows
        Source: part 00000
```

<!-- signal: cmdb_id, 0-23580.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_runtime cmdb_id, 0-23580.000001 s.
```

<!-- signal: kpi_name, 0-23580.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_runtime kpi_name, 0-23580.000001 s.
```

<!-- signal: value, 0-23580.000001 s, 262144 values -->
![value](../240/signal-457-value.svg)

```text
          Channel value: OpenRCA metric_runtime value, 0-23580.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: cmdb_id, 23580-47220.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_runtime cmdb_id, 23580-47220.000001 s.
```

<!-- signal: kpi_name, 23580-47220.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_runtime kpi_name, 23580-47220.000001 s.
```

<!-- signal: value, 23580-47220.000001 s, 262144 values -->
![value](../240/signal-460-value.svg)

```text
          Channel value: OpenRCA metric_runtime value, 23580-47220.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: cmdb_id, 47220-71100.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_runtime cmdb_id, 47220-71100.000001 s.
```

<!-- signal: kpi_name, 47220-71100.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_runtime kpi_name, 47220-71100.000001 s.
```

<!-- signal: value, 47220-71100.000001 s, 262144 values -->
![value](../240/signal-463-value.svg)

```text
          Channel value: OpenRCA metric_runtime value, 47220-71100.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: cmdb_id, 71100-86340.000001 s, 169278 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_runtime cmdb_id, 71100-86340.000001 s.
```

<!-- signal: kpi_name, 71100-86340.000001 s, 169278 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_runtime kpi_name, 71100-86340.000001 s.
```

<!-- signal: value, 71100-86340.000001 s, 169278 values -->
![value](../240/signal-466-value.svg)

```text
          Channel value: OpenRCA metric_runtime value, 71100-86340.000001 s.
```

```text
    Source: metric_service.csv
      Source: service=adservice-grpc
        Source: part 00000
```

<!-- signal: count, 0-86340.000001 s, 1440 values -->
![count](../240/signal-467-count.svg)

```text
          Channel count: OpenRCA metric_service count, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1440 values -->
![mrt](../240/signal-468-mrt.svg)

```text
          Channel mrt: OpenRCA metric_service mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1440 values -->
![rr](../240/signal-469-rr.svg)

```text
          Channel rr: OpenRCA metric_service rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1440 values -->
![sr](../240/signal-470-sr.svg)

```text
          Channel sr: OpenRCA metric_service sr, 0-86340.000001 s.
```

```text
      Source: service=adservice-http
        Source: part 00000
```

<!-- signal: count, 0-86340.000001 s, 1440 values -->
![count](../240/signal-471-count.svg)

```text
          Channel count: OpenRCA metric_service count, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1440 values -->
![mrt](../240/signal-472-mrt.svg)

```text
          Channel mrt: OpenRCA metric_service mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1440 values -->
![rr](../198/signal-474-rr.svg)

```text
          Channel rr: OpenRCA metric_service rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1440 values -->
![sr](../198/signal-491-sr.svg)

```text
          Channel sr: OpenRCA metric_service sr, 0-86340.000001 s.
```

```text
      Source: service=cartservice-grpc
        Source: part 00000
```

<!-- signal: count, 0-86340.000001 s, 1437 values -->
![count](../240/signal-475-count.svg)

```text
          Channel count: OpenRCA metric_service count, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1437 values -->
![mrt](../240/signal-476-mrt.svg)

```text
          Channel mrt: OpenRCA metric_service mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1437 values -->
![rr](../240/signal-477-rr.svg)

```text
          Channel rr: OpenRCA metric_service rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1437 values -->
![sr](../240/signal-478-sr.svg)

```text
          Channel sr: OpenRCA metric_service sr, 0-86340.000001 s.
```

```text
      Source: service=checkoutservice-grpc
        Source: part 00000
```

<!-- signal: count, 0-86340.000001 s, 1435 values -->
![count](../240/signal-479-count.svg)

```text
          Channel count: OpenRCA metric_service count, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1435 values -->
![mrt](../240/signal-480-mrt.svg)

```text
          Channel mrt: OpenRCA metric_service mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1435 values -->
![rr](../240/signal-481-rr.svg)

```text
          Channel rr: OpenRCA metric_service rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1435 values -->
![sr](../240/signal-482-sr.svg)

```text
          Channel sr: OpenRCA metric_service sr, 0-86340.000001 s.
```

```text
      Source: service=currencyservice-grpc
        Source: part 00000
```

<!-- signal: count, 0-86340.000001 s, 1440 values -->
![count](../240/signal-483-count.svg)

```text
          Channel count: OpenRCA metric_service count, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1440 values -->
![mrt](../240/signal-484-mrt.svg)

```text
          Channel mrt: OpenRCA metric_service mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1440 values -->
![rr](../198/signal-474-rr.svg)

```text
          Channel rr: OpenRCA metric_service rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1440 values -->
![sr](../198/signal-491-sr.svg)

```text
          Channel sr: OpenRCA metric_service sr, 0-86340.000001 s.
```

```text
      Source: service=emailservice-grpc
        Source: part 00000
```

<!-- signal: count, 0-86340.000001 s, 1440 values -->
![count](../240/signal-487-count.svg)

```text
          Channel count: OpenRCA metric_service count, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1440 values -->
![mrt](../240/signal-488-mrt.svg)

```text
          Channel mrt: OpenRCA metric_service mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1440 values -->
![rr](../198/signal-474-rr.svg)

```text
          Channel rr: OpenRCA metric_service rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1440 values -->
![sr](../240/signal-490-sr.svg)

```text
          Channel sr: OpenRCA metric_service sr, 0-86340.000001 s.
```

```text
      Source: service=frontend-http
        Source: part 00000
```

<!-- signal: count, 0-86340.000001 s, 1435 values -->
![count](../240/signal-491-count.svg)

```text
          Channel count: OpenRCA metric_service count, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1435 values -->
![mrt](../240/signal-492-mrt.svg)

```text
          Channel mrt: OpenRCA metric_service mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1435 values -->
![rr](../240/signal-493-rr.svg)

```text
          Channel rr: OpenRCA metric_service rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1435 values -->
![sr](../240/signal-494-sr.svg)

```text
          Channel sr: OpenRCA metric_service sr, 0-86340.000001 s.
```

```text
      Source: service=paymentservice-grpc
        Source: part 00000
```

<!-- signal: count, 0-86340.000001 s, 1440 values -->
![count](../240/signal-495-count.svg)

```text
          Channel count: OpenRCA metric_service count, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1440 values -->
![mrt](../240/signal-496-mrt.svg)

```text
          Channel mrt: OpenRCA metric_service mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1440 values -->
![rr](../198/signal-474-rr.svg)

```text
          Channel rr: OpenRCA metric_service rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1440 values -->
![sr](../198/signal-491-sr.svg)

```text
          Channel sr: OpenRCA metric_service sr, 0-86340.000001 s.
```

```text
      Source: service=productcatalogservice-grpc
        Source: part 00000
```

<!-- signal: count, 0-86340.000001 s, 1440 values -->
![count](../240/signal-499-count.svg)

```text
          Channel count: OpenRCA metric_service count, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1440 values -->
![mrt](../240/signal-500-mrt.svg)

```text
          Channel mrt: OpenRCA metric_service mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1440 values -->
![rr](../198/signal-474-rr.svg)

```text
          Channel rr: OpenRCA metric_service rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1440 values -->
![sr](../240/signal-502-sr.svg)

```text
          Channel sr: OpenRCA metric_service sr, 0-86340.000001 s.
```

```text
      Source: service=recommendationservice-grpc
        Source: part 00000
```

<!-- signal: count, 0-86340.000001 s, 1440 values -->
![count](../240/signal-503-count.svg)

```text
          Channel count: OpenRCA metric_service count, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1440 values -->
![mrt](../240/signal-504-mrt.svg)

```text
          Channel mrt: OpenRCA metric_service mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1440 values -->
![rr](../198/signal-474-rr.svg)

```text
          Channel rr: OpenRCA metric_service rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1440 values -->
![sr](../240/signal-506-sr.svg)

```text
          Channel sr: OpenRCA metric_service sr, 0-86340.000001 s.
```

```text
      Source: service=shippingservice-grpc
        Source: part 00000
```

<!-- signal: count, 0-86340.000001 s, 1440 values -->
![count](../240/signal-507-count.svg)

```text
          Channel count: OpenRCA metric_service count, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1440 values -->
![mrt](../240/signal-508-mrt.svg)

```text
          Channel mrt: OpenRCA metric_service mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1440 values -->
![rr](../198/signal-474-rr.svg)

```text
          Channel rr: OpenRCA metric_service rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1440 values -->
![sr](../240/signal-510-sr.svg)

```text
          Channel sr: OpenRCA metric_service sr, 0-86340.000001 s.
```

```text
  Source: traces
    Source: trace_span.csv
      Source: all rows
        Source: part 00000
```

<!-- signal: cmdb_id, 0.679-3906.968001 s, 199514 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 0.679-3906.968001 s.
```

<!-- signal: duration, 0.679-3906.968001 s, 199514 values -->
![duration](../240/signal-512-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 0.679-3906.968001 s.
```

<!-- signal: operation_name, 0.679-3906.968001 s, 199514 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 0.679-3906.968001 s.
```

<!-- signal: parent_span, 0.679-3906.968001 s, 199514 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 0.679-3906.968001 s.
```

<!-- signal: span_id, 0.679-3906.968001 s, 199514 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 0.679-3906.968001 s.
```

<!-- signal: status_code, 0.679-3906.968001 s, 199514 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 0.679-3906.968001 s.
```

<!-- signal: trace_id, 0.679-3906.968001 s, 199514 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 0.679-3906.968001 s.
```

<!-- signal: type, 0.679-3906.968001 s, 199514 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 0.679-3906.968001 s.
```

```text
        Source: part 00001
```

<!-- signal: cmdb_id, 3908.693-5108.937001 s, 62630 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 3908.693-5108.937001 s.
```

<!-- signal: duration, 3908.693-5108.937001 s, 62630 values -->
![duration](../240/signal-520-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 3908.693-5108.937001 s.
```

<!-- signal: operation_name, 3908.693-5108.937001 s, 62630 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 3908.693-5108.937001 s.
```

<!-- signal: parent_span, 3908.693-5108.937001 s, 62630 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 3908.693-5108.937001 s.
```

<!-- signal: span_id, 3908.693-5108.937001 s, 62630 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 3908.693-5108.937001 s.
```

<!-- signal: status_code, 3908.693-5108.937001 s, 62630 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 3908.693-5108.937001 s.
```

<!-- signal: trace_id, 3908.693-5108.937001 s, 62630 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 3908.693-5108.937001 s.
```

<!-- signal: type, 3908.693-5108.937001 s, 62630 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 3908.693-5108.937001 s.
```

```text
        Source: part 00002
```

<!-- signal: cmdb_id, 5108.942-8934.761001 s, 199480 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 5108.942-8934.761001 s.
```

<!-- signal: duration, 5108.942-8934.761001 s, 199480 values -->
![duration](../240/signal-528-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 5108.942-8934.761001 s.
```

<!-- signal: operation_name, 5108.942-8934.761001 s, 199480 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 5108.942-8934.761001 s.
```

<!-- signal: parent_span, 5108.942-8934.761001 s, 199480 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 5108.942-8934.761001 s.
```

<!-- signal: span_id, 5108.942-8934.761001 s, 199480 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 5108.942-8934.761001 s.
```

<!-- signal: status_code, 5108.942-8934.761001 s, 199480 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 5108.942-8934.761001 s.
```

<!-- signal: trace_id, 5108.942-8934.761001 s, 199480 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 5108.942-8934.761001 s.
```

<!-- signal: type, 5108.942-8934.761001 s, 199480 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 5108.942-8934.761001 s.
```

```text
        Source: part 00003
```

<!-- signal: cmdb_id, 8934.761-10226.802001 s, 62664 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 8934.761-10226.802001 s.
```

<!-- signal: duration, 8934.761-10226.802001 s, 62664 values -->
![duration](../240/signal-536-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 8934.761-10226.802001 s.
```

<!-- signal: operation_name, 8934.761-10226.802001 s, 62664 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 8934.761-10226.802001 s.
```

<!-- signal: parent_span, 8934.761-10226.802001 s, 62664 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 8934.761-10226.802001 s.
```

<!-- signal: span_id, 8934.761-10226.802001 s, 62664 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 8934.761-10226.802001 s.
```

<!-- signal: status_code, 8934.761-10226.802001 s, 62664 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 8934.761-10226.802001 s.
```

<!-- signal: trace_id, 8934.761-10226.802001 s, 62664 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 8934.761-10226.802001 s.
```

<!-- signal: type, 8934.761-10226.802001 s, 62664 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 8934.761-10226.802001 s.
```

```text
        Source: part 00004
```

<!-- signal: cmdb_id, 10226.802-14005.250001 s, 199501 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 10226.802-14005.250001 s.
```

<!-- signal: duration, 10226.802-14005.250001 s, 199501 values -->
![duration](../240/signal-544-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 10226.802-14005.250001 s.
```

<!-- signal: operation_name, 10226.802-14005.250001 s, 199501 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 10226.802-14005.250001 s.
```

<!-- signal: parent_span, 10226.802-14005.250001 s, 199501 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 10226.802-14005.250001 s.
```

<!-- signal: span_id, 10226.802-14005.250001 s, 199501 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 10226.802-14005.250001 s.
```

<!-- signal: status_code, 10226.802-14005.250001 s, 199501 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 10226.802-14005.250001 s.
```

<!-- signal: trace_id, 10226.802-14005.250001 s, 199501 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 10226.802-14005.250001 s.
```

<!-- signal: type, 10226.802-14005.250001 s, 199501 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 10226.802-14005.250001 s.
```

```text
        Source: part 00005
```

<!-- signal: cmdb_id, 14005.251-14005.251001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 14005.251-14005.251001 s.
```

<!-- signal: duration, 14005.251-14005.251001 s, 1 values -->
![duration](../240/signal-552-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 14005.251-14005.251001 s.
```

<!-- signal: operation_name, 14005.251-14005.251001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 14005.251-14005.251001 s.
```

<!-- signal: parent_span, 14005.251-14005.251001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 14005.251-14005.251001 s.
```

<!-- signal: span_id, 14005.251-14005.251001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 14005.251-14005.251001 s.
```

<!-- signal: status_code, 14005.251-14005.251001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 14005.251-14005.251001 s.
```

<!-- signal: trace_id, 14005.251-14005.251001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 14005.251-14005.251001 s.
```

<!-- signal: type, 14005.251-14005.251001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 14005.251-14005.251001 s.
```

```text
        Source: part 00006
```

<!-- signal: cmdb_id, 14005.251-15192.315001 s, 62642 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 14005.251-15192.315001 s.
```

<!-- signal: duration, 14005.251-15192.315001 s, 62642 values -->
![duration](../240/signal-560-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 14005.251-15192.315001 s.
```

<!-- signal: operation_name, 14005.251-15192.315001 s, 62642 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 14005.251-15192.315001 s.
```

<!-- signal: parent_span, 14005.251-15192.315001 s, 62642 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 14005.251-15192.315001 s.
```

<!-- signal: span_id, 14005.251-15192.315001 s, 62642 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 14005.251-15192.315001 s.
```

<!-- signal: status_code, 14005.251-15192.315001 s, 62642 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 14005.251-15192.315001 s.
```

<!-- signal: trace_id, 14005.251-15192.315001 s, 62642 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 14005.251-15192.315001 s.
```

<!-- signal: type, 14005.251-15192.315001 s, 62642 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 14005.251-15192.315001 s.
```

```text
        Source: part 00007
```

<!-- signal: cmdb_id, 15192.316-19201.176001 s, 199415 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 15192.316-19201.176001 s.
```

<!-- signal: duration, 15192.316-19201.176001 s, 199415 values -->
![duration](../240/signal-568-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 15192.316-19201.176001 s.
```

<!-- signal: operation_name, 15192.316-19201.176001 s, 199415 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 15192.316-19201.176001 s.
```

<!-- signal: parent_span, 15192.316-19201.176001 s, 199415 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 15192.316-19201.176001 s.
```

<!-- signal: span_id, 15192.316-19201.176001 s, 199415 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 15192.316-19201.176001 s.
```

<!-- signal: status_code, 15192.316-19201.176001 s, 199415 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 15192.316-19201.176001 s.
```

<!-- signal: trace_id, 15192.316-19201.176001 s, 199415 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 15192.316-19201.176001 s.
```

<!-- signal: type, 15192.316-19201.176001 s, 199415 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 15192.316-19201.176001 s.
```

```text
        Source: part 00008
```

<!-- signal: cmdb_id, 19201.177-20415.131001 s, 62729 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 19201.177-20415.131001 s.
```

<!-- signal: duration, 19201.177-20415.131001 s, 62729 values -->
![duration](../240/signal-576-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 19201.177-20415.131001 s.
```

<!-- signal: operation_name, 19201.177-20415.131001 s, 62729 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 19201.177-20415.131001 s.
```

<!-- signal: parent_span, 19201.177-20415.131001 s, 62729 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 19201.177-20415.131001 s.
```

<!-- signal: span_id, 19201.177-20415.131001 s, 62729 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 19201.177-20415.131001 s.
```

<!-- signal: status_code, 19201.177-20415.131001 s, 62729 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 19201.177-20415.131001 s.
```

<!-- signal: trace_id, 19201.177-20415.131001 s, 62729 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 19201.177-20415.131001 s.
```

<!-- signal: type, 19201.177-20415.131001 s, 62729 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 19201.177-20415.131001 s.
```

```text
        Source: part 00009
```

<!-- signal: cmdb_id, 20415.133-24226.937001 s, 199334 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 20415.133-24226.937001 s.
```

<!-- signal: duration, 20415.133-24226.937001 s, 199334 values -->
![duration](../240/signal-584-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 20415.133-24226.937001 s.
```

<!-- signal: operation_name, 20415.133-24226.937001 s, 199334 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 20415.133-24226.937001 s.
```

<!-- signal: parent_span, 20415.133-24226.937001 s, 199334 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 20415.133-24226.937001 s.
```

<!-- signal: span_id, 20415.133-24226.937001 s, 199334 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 20415.133-24226.937001 s.
```

<!-- signal: status_code, 20415.133-24226.937001 s, 199334 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 20415.133-24226.937001 s.
```

<!-- signal: trace_id, 20415.133-24226.937001 s, 199334 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 20415.133-24226.937001 s.
```

<!-- signal: type, 20415.133-24226.937001 s, 199334 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 20415.133-24226.937001 s.
```

```text
        Source: part 00010
```

<!-- signal: cmdb_id, 24226.942-25511.792001 s, 62810 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 24226.942-25511.792001 s.
```

<!-- signal: duration, 24226.942-25511.792001 s, 62810 values -->
![duration](../240/signal-592-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 24226.942-25511.792001 s.
```

<!-- signal: operation_name, 24226.942-25511.792001 s, 62810 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 24226.942-25511.792001 s.
```

<!-- signal: parent_span, 24226.942-25511.792001 s, 62810 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 24226.942-25511.792001 s.
```

<!-- signal: span_id, 24226.942-25511.792001 s, 62810 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 24226.942-25511.792001 s.
```

<!-- signal: status_code, 24226.942-25511.792001 s, 62810 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 24226.942-25511.792001 s.
```

<!-- signal: trace_id, 24226.942-25511.792001 s, 62810 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 24226.942-25511.792001 s.
```

<!-- signal: type, 24226.942-25511.792001 s, 62810 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 24226.942-25511.792001 s.
```

```text
        Source: part 00011
```

<!-- signal: cmdb_id, 25511.797-29543.332001 s, 199155 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 25511.797-29543.332001 s.
```

<!-- signal: duration, 25511.797-29543.332001 s, 199155 values -->
![duration](../240/signal-600-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 25511.797-29543.332001 s.
```

<!-- signal: operation_name, 25511.797-29543.332001 s, 199155 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 25511.797-29543.332001 s.
```

<!-- signal: parent_span, 25511.797-29543.332001 s, 199155 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 25511.797-29543.332001 s.
```

<!-- signal: span_id, 25511.797-29543.332001 s, 199155 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 25511.797-29543.332001 s.
```

<!-- signal: status_code, 25511.797-29543.332001 s, 199155 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 25511.797-29543.332001 s.
```

<!-- signal: trace_id, 25511.797-29543.332001 s, 199155 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 25511.797-29543.332001 s.
```

<!-- signal: type, 25511.797-29543.332001 s, 199155 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 25511.797-29543.332001 s.
```

```text
        Source: part 00012
```

<!-- signal: cmdb_id, 29543.334-29545.353001 s, 85 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 29543.334-29545.353001 s.
```

<!-- signal: duration, 29543.334-29545.353001 s, 85 values -->
![duration](../240/signal-608-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 29543.334-29545.353001 s.
```

<!-- signal: operation_name, 29543.334-29545.353001 s, 85 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 29543.334-29545.353001 s.
```

<!-- signal: parent_span, 29543.334-29545.353001 s, 85 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 29543.334-29545.353001 s.
```

<!-- signal: span_id, 29543.334-29545.353001 s, 85 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 29543.334-29545.353001 s.
```

<!-- signal: status_code, 29543.334-29545.353001 s, 85 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 29543.334-29545.353001 s.
```

<!-- signal: trace_id, 29543.334-29545.353001 s, 85 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 29543.334-29545.353001 s.
```

<!-- signal: type, 29543.334-29545.353001 s, 85 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 29543.334-29545.353001 s.
```

```text
        Source: part 00013
```

<!-- signal: cmdb_id, 29545.354-30904.988001 s, 62904 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 29545.354-30904.988001 s.
```

<!-- signal: duration, 29545.354-30904.988001 s, 62904 values -->
![duration](../240/signal-616-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 29545.354-30904.988001 s.
```

<!-- signal: operation_name, 29545.354-30904.988001 s, 62904 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 29545.354-30904.988001 s.
```

<!-- signal: parent_span, 29545.354-30904.988001 s, 62904 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 29545.354-30904.988001 s.
```

<!-- signal: span_id, 29545.354-30904.988001 s, 62904 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 29545.354-30904.988001 s.
```

<!-- signal: status_code, 29545.354-30904.988001 s, 62904 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 29545.354-30904.988001 s.
```

<!-- signal: trace_id, 29545.354-30904.988001 s, 62904 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 29545.354-30904.988001 s.
```

<!-- signal: type, 29545.354-30904.988001 s, 62904 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 29545.354-30904.988001 s.
```

```text
        Source: part 00014
```

<!-- signal: cmdb_id, 30904.988-34521.236001 s, 199610 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 30904.988-34521.236001 s.
```

<!-- signal: duration, 30904.988-34521.236001 s, 199610 values -->
![duration](../240/signal-624-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 30904.988-34521.236001 s.
```

<!-- signal: operation_name, 30904.988-34521.236001 s, 199610 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 30904.988-34521.236001 s.
```

<!-- signal: parent_span, 30904.988-34521.236001 s, 199610 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 30904.988-34521.236001 s.
```

<!-- signal: span_id, 30904.988-34521.236001 s, 199610 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 30904.988-34521.236001 s.
```

<!-- signal: status_code, 30904.988-34521.236001 s, 199610 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 30904.988-34521.236001 s.
```

<!-- signal: trace_id, 30904.988-34521.236001 s, 199610 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 30904.988-34521.236001 s.
```

<!-- signal: type, 30904.988-34521.236001 s, 199610 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 30904.988-34521.236001 s.
```

```text
        Source: part 00015
```

<!-- signal: cmdb_id, 34521.237-35296.938001 s, 62534 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 34521.237-35296.938001 s.
```

<!-- signal: duration, 34521.237-35296.938001 s, 62534 values -->
![duration](../240/signal-632-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 34521.237-35296.938001 s.
```

<!-- signal: operation_name, 34521.237-35296.938001 s, 62534 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 34521.237-35296.938001 s.
```

<!-- signal: parent_span, 34521.237-35296.938001 s, 62534 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 34521.237-35296.938001 s.
```

<!-- signal: span_id, 34521.237-35296.938001 s, 62534 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 34521.237-35296.938001 s.
```

<!-- signal: status_code, 34521.237-35296.938001 s, 62534 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 34521.237-35296.938001 s.
```

<!-- signal: trace_id, 34521.237-35296.938001 s, 62534 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 34521.237-35296.938001 s.
```

<!-- signal: type, 34521.237-35296.938001 s, 62534 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 34521.237-35296.938001 s.
```

```text
        Source: part 00016
```

<!-- signal: cmdb_id, 35296.939-37175.434001 s, 199579 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 35296.939-37175.434001 s.
```

<!-- signal: duration, 35296.939-37175.434001 s, 199579 values -->
![duration](../240/signal-640-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 35296.939-37175.434001 s.
```

<!-- signal: operation_name, 35296.939-37175.434001 s, 199579 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 35296.939-37175.434001 s.
```

<!-- signal: parent_span, 35296.939-37175.434001 s, 199579 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 35296.939-37175.434001 s.
```

<!-- signal: span_id, 35296.939-37175.434001 s, 199579 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 35296.939-37175.434001 s.
```

<!-- signal: status_code, 35296.939-37175.434001 s, 199579 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 35296.939-37175.434001 s.
```

<!-- signal: trace_id, 35296.939-37175.434001 s, 199579 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 35296.939-37175.434001 s.
```

<!-- signal: type, 35296.939-37175.434001 s, 199579 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 35296.939-37175.434001 s.
```

```text
        Source: part 00017
```

<!-- signal: cmdb_id, 37175.439-37684.319001 s, 62565 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 37175.439-37684.319001 s.
```

<!-- signal: duration, 37175.439-37684.319001 s, 62565 values -->
![duration](../240/signal-648-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 37175.439-37684.319001 s.
```

<!-- signal: operation_name, 37175.439-37684.319001 s, 62565 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 37175.439-37684.319001 s.
```

<!-- signal: parent_span, 37175.439-37684.319001 s, 62565 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 37175.439-37684.319001 s.
```

<!-- signal: span_id, 37175.439-37684.319001 s, 62565 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 37175.439-37684.319001 s.
```

<!-- signal: status_code, 37175.439-37684.319001 s, 62565 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 37175.439-37684.319001 s.
```

<!-- signal: trace_id, 37175.439-37684.319001 s, 62565 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 37175.439-37684.319001 s.
```

<!-- signal: type, 37175.439-37684.319001 s, 62565 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 37175.439-37684.319001 s.
```

```text
        Source: part 00018
```

<!-- signal: cmdb_id, 37684.32-39163.266001 s, 199581 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 37684.32-39163.266001 s.
```

<!-- signal: duration, 37684.32-39163.266001 s, 199581 values -->
![duration](../240/signal-656-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 37684.32-39163.266001 s.
```

<!-- signal: operation_name, 37684.32-39163.266001 s, 199581 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 37684.32-39163.266001 s.
```

<!-- signal: parent_span, 37684.32-39163.266001 s, 199581 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 37684.32-39163.266001 s.
```

<!-- signal: span_id, 37684.32-39163.266001 s, 199581 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 37684.32-39163.266001 s.
```

<!-- signal: status_code, 37684.32-39163.266001 s, 199581 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 37684.32-39163.266001 s.
```

<!-- signal: trace_id, 37684.32-39163.266001 s, 199581 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 37684.32-39163.266001 s.
```

<!-- signal: type, 37684.32-39163.266001 s, 199581 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 37684.32-39163.266001 s.
```

```text
        Source: part 00019
```

<!-- signal: cmdb_id, 39163.266-39603.380001 s, 62563 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 39163.266-39603.380001 s.
```

<!-- signal: duration, 39163.266-39603.380001 s, 62563 values -->
![duration](../240/signal-664-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 39163.266-39603.380001 s.
```

<!-- signal: operation_name, 39163.266-39603.380001 s, 62563 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 39163.266-39603.380001 s.
```

<!-- signal: parent_span, 39163.266-39603.380001 s, 62563 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 39163.266-39603.380001 s.
```

<!-- signal: span_id, 39163.266-39603.380001 s, 62563 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 39163.266-39603.380001 s.
```

<!-- signal: status_code, 39163.266-39603.380001 s, 62563 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 39163.266-39603.380001 s.
```

<!-- signal: trace_id, 39163.266-39603.380001 s, 62563 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 39163.266-39603.380001 s.
```

<!-- signal: type, 39163.266-39603.380001 s, 62563 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 39163.266-39603.380001 s.
```

```text
        Source: part 00020
```

<!-- signal: cmdb_id, 39603.381-41003.747001 s, 199581 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 39603.381-41003.747001 s.
```

<!-- signal: duration, 39603.381-41003.747001 s, 199581 values -->
![duration](../240/signal-672-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 39603.381-41003.747001 s.
```

<!-- signal: operation_name, 39603.381-41003.747001 s, 199581 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 39603.381-41003.747001 s.
```

<!-- signal: parent_span, 39603.381-41003.747001 s, 199581 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 39603.381-41003.747001 s.
```

<!-- signal: span_id, 39603.381-41003.747001 s, 199581 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 39603.381-41003.747001 s.
```

<!-- signal: status_code, 39603.381-41003.747001 s, 199581 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 39603.381-41003.747001 s.
```

<!-- signal: trace_id, 39603.381-41003.747001 s, 199581 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 39603.381-41003.747001 s.
```

<!-- signal: type, 39603.381-41003.747001 s, 199581 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 39603.381-41003.747001 s.
```

```text
        Source: part 00021
```

<!-- signal: cmdb_id, 41003.749-41418.187001 s, 62563 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 41003.749-41418.187001 s.
```

<!-- signal: duration, 41003.749-41418.187001 s, 62563 values -->
![duration](../240/signal-680-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 41003.749-41418.187001 s.
```

<!-- signal: operation_name, 41003.749-41418.187001 s, 62563 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 41003.749-41418.187001 s.
```

<!-- signal: parent_span, 41003.749-41418.187001 s, 62563 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 41003.749-41418.187001 s.
```

<!-- signal: span_id, 41003.749-41418.187001 s, 62563 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 41003.749-41418.187001 s.
```

<!-- signal: status_code, 41003.749-41418.187001 s, 62563 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 41003.749-41418.187001 s.
```

<!-- signal: trace_id, 41003.749-41418.187001 s, 62563 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 41003.749-41418.187001 s.
```

<!-- signal: type, 41003.749-41418.187001 s, 62563 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 41003.749-41418.187001 s.
```

```text
        Source: part 00022
```

<!-- signal: cmdb_id, 41418.187-42672.116001 s, 199533 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 41418.187-42672.116001 s.
```

<!-- signal: duration, 41418.187-42672.116001 s, 199533 values -->
![duration](../240/signal-688-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 41418.187-42672.116001 s.
```

<!-- signal: operation_name, 41418.187-42672.116001 s, 199533 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 41418.187-42672.116001 s.
```

<!-- signal: parent_span, 41418.187-42672.116001 s, 199533 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 41418.187-42672.116001 s.
```

<!-- signal: span_id, 41418.187-42672.116001 s, 199533 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 41418.187-42672.116001 s.
```

<!-- signal: status_code, 41418.187-42672.116001 s, 199533 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 41418.187-42672.116001 s.
```

<!-- signal: trace_id, 41418.187-42672.116001 s, 199533 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 41418.187-42672.116001 s.
```

<!-- signal: type, 41418.187-42672.116001 s, 199533 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 41418.187-42672.116001 s.
```

```text
        Source: part 00023
```

<!-- signal: cmdb_id, 42672.117-43079.703001 s, 62611 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 42672.117-43079.703001 s.
```

<!-- signal: duration, 42672.117-43079.703001 s, 62611 values -->
![duration](../240/signal-696-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 42672.117-43079.703001 s.
```

<!-- signal: operation_name, 42672.117-43079.703001 s, 62611 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 42672.117-43079.703001 s.
```

<!-- signal: parent_span, 42672.117-43079.703001 s, 62611 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 42672.117-43079.703001 s.
```

<!-- signal: span_id, 42672.117-43079.703001 s, 62611 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 42672.117-43079.703001 s.
```

<!-- signal: status_code, 42672.117-43079.703001 s, 62611 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 42672.117-43079.703001 s.
```

<!-- signal: trace_id, 42672.117-43079.703001 s, 62611 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 42672.117-43079.703001 s.
```

<!-- signal: type, 42672.117-43079.703001 s, 62611 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 42672.117-43079.703001 s.
```

```text
        Source: part 00024
```

<!-- signal: cmdb_id, 43079.705-44307.036001 s, 199544 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 43079.705-44307.036001 s.
```

<!-- signal: duration, 43079.705-44307.036001 s, 199544 values -->
![duration](../240/signal-704-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 43079.705-44307.036001 s.
```

<!-- signal: operation_name, 43079.705-44307.036001 s, 199544 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 43079.705-44307.036001 s.
```

<!-- signal: parent_span, 43079.705-44307.036001 s, 199544 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 43079.705-44307.036001 s.
```

<!-- signal: span_id, 43079.705-44307.036001 s, 199544 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 43079.705-44307.036001 s.
```

<!-- signal: status_code, 43079.705-44307.036001 s, 199544 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 43079.705-44307.036001 s.
```

<!-- signal: trace_id, 43079.705-44307.036001 s, 199544 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 43079.705-44307.036001 s.
```

<!-- signal: type, 43079.705-44307.036001 s, 199544 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 43079.705-44307.036001 s.
```

```text
        Source: part 00025
```

<!-- signal: cmdb_id, 44307.042-44307.047001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 44307.042-44307.047001 s.
```

<!-- signal: duration, 44307.042-44307.047001 s, 4 values -->
![duration](../240/signal-712-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 44307.042-44307.047001 s.
```

<!-- signal: operation_name, 44307.042-44307.047001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 44307.042-44307.047001 s.
```

<!-- signal: parent_span, 44307.042-44307.047001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 44307.042-44307.047001 s.
```

<!-- signal: span_id, 44307.042-44307.047001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 44307.042-44307.047001 s.
```

<!-- signal: status_code, 44307.042-44307.047001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 44307.042-44307.047001 s.
```

<!-- signal: trace_id, 44307.042-44307.047001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 44307.042-44307.047001 s.
```

<!-- signal: type, 44307.042-44307.047001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 44307.042-44307.047001 s.
```

```text
        Source: part 00026
```

<!-- signal: cmdb_id, 44307.051-44693.135001 s, 62596 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 44307.051-44693.135001 s.
```

<!-- signal: duration, 44307.051-44693.135001 s, 62596 values -->
![duration](../240/signal-720-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 44307.051-44693.135001 s.
```

<!-- signal: operation_name, 44307.051-44693.135001 s, 62596 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 44307.051-44693.135001 s.
```

<!-- signal: parent_span, 44307.051-44693.135001 s, 62596 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 44307.051-44693.135001 s.
```

<!-- signal: span_id, 44307.051-44693.135001 s, 62596 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 44307.051-44693.135001 s.
```

<!-- signal: status_code, 44307.051-44693.135001 s, 62596 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 44307.051-44693.135001 s.
```

<!-- signal: trace_id, 44307.051-44693.135001 s, 62596 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 44307.051-44693.135001 s.
```

<!-- signal: type, 44307.051-44693.135001 s, 62596 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 44307.051-44693.135001 s.
```

```text
        Source: part 00027
```

<!-- signal: cmdb_id, 44693.136-45948.070001 s, 199490 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 44693.136-45948.070001 s.
```

<!-- signal: duration, 44693.136-45948.070001 s, 199490 values -->
![duration](../240/signal-728-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 44693.136-45948.070001 s.
```

<!-- signal: operation_name, 44693.136-45948.070001 s, 199490 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 44693.136-45948.070001 s.
```

<!-- signal: parent_span, 44693.136-45948.070001 s, 199490 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 44693.136-45948.070001 s.
```

<!-- signal: span_id, 44693.136-45948.070001 s, 199490 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 44693.136-45948.070001 s.
```

<!-- signal: status_code, 44693.136-45948.070001 s, 199490 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 44693.136-45948.070001 s.
```

<!-- signal: trace_id, 44693.136-45948.070001 s, 199490 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 44693.136-45948.070001 s.
```

<!-- signal: type, 44693.136-45948.070001 s, 199490 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 44693.136-45948.070001 s.
```

```text
        Source: part 00028
```

<!-- signal: cmdb_id, 45948.071-46421.052001 s, 62654 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 45948.071-46421.052001 s.
```

<!-- signal: duration, 45948.071-46421.052001 s, 62654 values -->
![duration](../240/signal-736-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 45948.071-46421.052001 s.
```

<!-- signal: operation_name, 45948.071-46421.052001 s, 62654 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 45948.071-46421.052001 s.
```

<!-- signal: parent_span, 45948.071-46421.052001 s, 62654 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 45948.071-46421.052001 s.
```

<!-- signal: span_id, 45948.071-46421.052001 s, 62654 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 45948.071-46421.052001 s.
```

<!-- signal: status_code, 45948.071-46421.052001 s, 62654 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 45948.071-46421.052001 s.
```

<!-- signal: trace_id, 45948.071-46421.052001 s, 62654 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 45948.071-46421.052001 s.
```

<!-- signal: type, 45948.071-46421.052001 s, 62654 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 45948.071-46421.052001 s.
```

```text
        Source: part 00029
```

<!-- signal: cmdb_id, 46421.053-47715.999001 s, 199228 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 46421.053-47715.999001 s.
```

<!-- signal: duration, 46421.053-47715.999001 s, 199228 values -->
![duration](../240/signal-744-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 46421.053-47715.999001 s.
```

<!-- signal: operation_name, 46421.053-47715.999001 s, 199228 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 46421.053-47715.999001 s.
```

<!-- signal: parent_span, 46421.053-47715.999001 s, 199228 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 46421.053-47715.999001 s.
```

<!-- signal: span_id, 46421.053-47715.999001 s, 199228 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 46421.053-47715.999001 s.
```

<!-- signal: status_code, 46421.053-47715.999001 s, 199228 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 46421.053-47715.999001 s.
```

<!-- signal: trace_id, 46421.053-47715.999001 s, 199228 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 46421.053-47715.999001 s.
```

<!-- signal: type, 46421.053-47715.999001 s, 199228 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 46421.053-47715.999001 s.
```

```text
        Source: part 00030
```

<!-- signal: cmdb_id, 47715.999-48118.888001 s, 62916 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 47715.999-48118.888001 s.
```

<!-- signal: duration, 47715.999-48118.888001 s, 62916 values -->
![duration](../240/signal-752-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 47715.999-48118.888001 s.
```

<!-- signal: operation_name, 47715.999-48118.888001 s, 62916 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 47715.999-48118.888001 s.
```

<!-- signal: parent_span, 47715.999-48118.888001 s, 62916 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 47715.999-48118.888001 s.
```

<!-- signal: span_id, 47715.999-48118.888001 s, 62916 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 47715.999-48118.888001 s.
```

<!-- signal: status_code, 47715.999-48118.888001 s, 62916 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 47715.999-48118.888001 s.
```

<!-- signal: trace_id, 47715.999-48118.888001 s, 62916 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 47715.999-48118.888001 s.
```

<!-- signal: type, 47715.999-48118.888001 s, 62916 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 47715.999-48118.888001 s.
```

```text
        Source: part 00031
```

<!-- signal: cmdb_id, 48118.888-49388.491001 s, 199228 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 48118.888-49388.491001 s.
```

<!-- signal: duration, 48118.888-49388.491001 s, 199228 values -->
![duration](../240/signal-760-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 48118.888-49388.491001 s.
```

<!-- signal: operation_name, 48118.888-49388.491001 s, 199228 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 48118.888-49388.491001 s.
```

<!-- signal: parent_span, 48118.888-49388.491001 s, 199228 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 48118.888-49388.491001 s.
```

<!-- signal: span_id, 48118.888-49388.491001 s, 199228 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 48118.888-49388.491001 s.
```

<!-- signal: status_code, 48118.888-49388.491001 s, 199228 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 48118.888-49388.491001 s.
```

<!-- signal: trace_id, 48118.888-49388.491001 s, 199228 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 48118.888-49388.491001 s.
```

<!-- signal: type, 48118.888-49388.491001 s, 199228 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 48118.888-49388.491001 s.
```

```text
        Source: part 00032
```

<!-- signal: cmdb_id, 49388.491-49388.496001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 49388.491-49388.496001 s.
```

<!-- signal: duration, 49388.491-49388.496001 s, 2 values -->
![duration](../240/signal-768-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 49388.491-49388.496001 s.
```

<!-- signal: operation_name, 49388.491-49388.496001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 49388.491-49388.496001 s.
```

<!-- signal: parent_span, 49388.491-49388.496001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 49388.491-49388.496001 s.
```

<!-- signal: span_id, 49388.491-49388.496001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 49388.491-49388.496001 s.
```

<!-- signal: status_code, 49388.491-49388.496001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 49388.491-49388.496001 s.
```

<!-- signal: trace_id, 49388.491-49388.496001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 49388.491-49388.496001 s.
```

<!-- signal: type, 49388.491-49388.496001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 49388.491-49388.496001 s.
```

```text
        Source: part 00033
```

<!-- signal: cmdb_id, 49388.496-49781.431001 s, 62914 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 49388.496-49781.431001 s.
```

<!-- signal: duration, 49388.496-49781.431001 s, 62914 values -->
![duration](../240/signal-776-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 49388.496-49781.431001 s.
```

<!-- signal: operation_name, 49388.496-49781.431001 s, 62914 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 49388.496-49781.431001 s.
```

<!-- signal: parent_span, 49388.496-49781.431001 s, 62914 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 49388.496-49781.431001 s.
```

<!-- signal: span_id, 49388.496-49781.431001 s, 62914 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 49388.496-49781.431001 s.
```

<!-- signal: status_code, 49388.496-49781.431001 s, 62914 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 49388.496-49781.431001 s.
```

<!-- signal: trace_id, 49388.496-49781.431001 s, 62914 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 49388.496-49781.431001 s.
```

<!-- signal: type, 49388.496-49781.431001 s, 62914 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 49388.496-49781.431001 s.
```

```text
        Source: part 00034
```

<!-- signal: cmdb_id, 49781.431-51057.641001 s, 199222 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 49781.431-51057.641001 s.
```

<!-- signal: duration, 49781.431-51057.641001 s, 199222 values -->
![duration](../240/signal-784-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 49781.431-51057.641001 s.
```

<!-- signal: operation_name, 49781.431-51057.641001 s, 199222 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 49781.431-51057.641001 s.
```

<!-- signal: parent_span, 49781.431-51057.641001 s, 199222 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 49781.431-51057.641001 s.
```

<!-- signal: span_id, 49781.431-51057.641001 s, 199222 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 49781.431-51057.641001 s.
```

<!-- signal: status_code, 49781.431-51057.641001 s, 199222 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 49781.431-51057.641001 s.
```

<!-- signal: trace_id, 49781.431-51057.641001 s, 199222 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 49781.431-51057.641001 s.
```

<!-- signal: type, 49781.431-51057.641001 s, 199222 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 49781.431-51057.641001 s.
```

```text
        Source: part 00035
```

<!-- signal: cmdb_id, 51057.642-51057.660001 s, 8 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 51057.642-51057.660001 s.
```

<!-- signal: duration, 51057.642-51057.660001 s, 8 values -->
![duration](../240/signal-792-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 51057.642-51057.660001 s.
```

<!-- signal: operation_name, 51057.642-51057.660001 s, 8 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 51057.642-51057.660001 s.
```

<!-- signal: parent_span, 51057.642-51057.660001 s, 8 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 51057.642-51057.660001 s.
```

<!-- signal: span_id, 51057.642-51057.660001 s, 8 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 51057.642-51057.660001 s.
```

<!-- signal: status_code, 51057.642-51057.660001 s, 8 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 51057.642-51057.660001 s.
```

<!-- signal: trace_id, 51057.642-51057.660001 s, 8 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 51057.642-51057.660001 s.
```

<!-- signal: type, 51057.642-51057.660001 s, 8 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 51057.642-51057.660001 s.
```

```text
        Source: part 00036
```

<!-- signal: cmdb_id, 51057.66-51462.808001 s, 62914 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 51057.66-51462.808001 s.
```

<!-- signal: duration, 51057.66-51462.808001 s, 62914 values -->
![duration](../240/signal-800-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 51057.66-51462.808001 s.
```

<!-- signal: operation_name, 51057.66-51462.808001 s, 62914 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 51057.66-51462.808001 s.
```

<!-- signal: parent_span, 51057.66-51462.808001 s, 62914 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 51057.66-51462.808001 s.
```

<!-- signal: span_id, 51057.66-51462.808001 s, 62914 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 51057.66-51462.808001 s.
```

<!-- signal: status_code, 51057.66-51462.808001 s, 62914 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 51057.66-51462.808001 s.
```

<!-- signal: trace_id, 51057.66-51462.808001 s, 62914 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 51057.66-51462.808001 s.
```

<!-- signal: type, 51057.66-51462.808001 s, 62914 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 51057.66-51462.808001 s.
```

```text
        Source: part 00037
```

<!-- signal: cmdb_id, 51462.814-53083.335001 s, 199395 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 51462.814-53083.335001 s.
```

<!-- signal: duration, 51462.814-53083.335001 s, 199395 values -->
![duration](../240/signal-808-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 51462.814-53083.335001 s.
```

<!-- signal: operation_name, 51462.814-53083.335001 s, 199395 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 51462.814-53083.335001 s.
```

<!-- signal: parent_span, 51462.814-53083.335001 s, 199395 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 51462.814-53083.335001 s.
```

<!-- signal: span_id, 51462.814-53083.335001 s, 199395 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 51462.814-53083.335001 s.
```

<!-- signal: status_code, 51462.814-53083.335001 s, 199395 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 51462.814-53083.335001 s.
```

<!-- signal: trace_id, 51462.814-53083.335001 s, 199395 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 51462.814-53083.335001 s.
```

<!-- signal: type, 51462.814-53083.335001 s, 199395 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 51462.814-53083.335001 s.
```

```text
        Source: part 00038
```

<!-- signal: cmdb_id, 53083.338-53083.338001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 53083.338-53083.338001 s.
```

<!-- signal: duration, 53083.338-53083.338001 s, 1 values -->
![duration](../240/signal-816-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 53083.338-53083.338001 s.
```

<!-- signal: operation_name, 53083.338-53083.338001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 53083.338-53083.338001 s.
```

<!-- signal: parent_span, 53083.338-53083.338001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 53083.338-53083.338001 s.
```

<!-- signal: span_id, 53083.338-53083.338001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 53083.338-53083.338001 s.
```

<!-- signal: status_code, 53083.338-53083.338001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 53083.338-53083.338001 s.
```

<!-- signal: trace_id, 53083.338-53083.338001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 53083.338-53083.338001 s.
```

<!-- signal: type, 53083.338-53083.338001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 53083.338-53083.338001 s.
```

```text
        Source: part 00039
```

<!-- signal: cmdb_id, 53083.64-53083.650001 s, 15 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 53083.64-53083.650001 s.
```

<!-- signal: duration, 53083.64-53083.650001 s, 15 values -->
![duration](../240/signal-824-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 53083.64-53083.650001 s.
```

<!-- signal: operation_name, 53083.64-53083.650001 s, 15 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 53083.64-53083.650001 s.
```

<!-- signal: parent_span, 53083.64-53083.650001 s, 15 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 53083.64-53083.650001 s.
```

<!-- signal: span_id, 53083.64-53083.650001 s, 15 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 53083.64-53083.650001 s.
```

<!-- signal: status_code, 53083.64-53083.650001 s, 15 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 53083.64-53083.650001 s.
```

<!-- signal: trace_id, 53083.64-53083.650001 s, 15 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 53083.64-53083.650001 s.
```

<!-- signal: type, 53083.64-53083.650001 s, 15 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 53083.64-53083.650001 s.
```

```text
        Source: part 00040
```

<!-- signal: cmdb_id, 53083.651-53485.945001 s, 62733 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 53083.651-53485.945001 s.
```

<!-- signal: duration, 53083.651-53485.945001 s, 62733 values -->
![duration](../240/signal-832-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 53083.651-53485.945001 s.
```

<!-- signal: operation_name, 53083.651-53485.945001 s, 62733 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 53083.651-53485.945001 s.
```

<!-- signal: parent_span, 53083.651-53485.945001 s, 62733 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 53083.651-53485.945001 s.
```

<!-- signal: span_id, 53083.651-53485.945001 s, 62733 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 53083.651-53485.945001 s.
```

<!-- signal: status_code, 53083.651-53485.945001 s, 62733 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 53083.651-53485.945001 s.
```

<!-- signal: trace_id, 53083.651-53485.945001 s, 62733 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 53083.651-53485.945001 s.
```

<!-- signal: type, 53083.651-53485.945001 s, 62733 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 53083.651-53485.945001 s.
```

```text
        Source: part 00041
```

<!-- signal: cmdb_id, 53485.945-54816.997001 s, 199436 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 53485.945-54816.997001 s.
```

<!-- signal: duration, 53485.945-54816.997001 s, 199436 values -->
![duration](../240/signal-840-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 53485.945-54816.997001 s.
```

<!-- signal: operation_name, 53485.945-54816.997001 s, 199436 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 53485.945-54816.997001 s.
```

<!-- signal: parent_span, 53485.945-54816.997001 s, 199436 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 53485.945-54816.997001 s.
```

<!-- signal: span_id, 53485.945-54816.997001 s, 199436 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 53485.945-54816.997001 s.
```

<!-- signal: status_code, 53485.945-54816.997001 s, 199436 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 53485.945-54816.997001 s.
```

<!-- signal: trace_id, 53485.945-54816.997001 s, 199436 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 53485.945-54816.997001 s.
```

<!-- signal: type, 53485.945-54816.997001 s, 199436 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 53485.945-54816.997001 s.
```

```text
        Source: part 00042
```

<!-- signal: cmdb_id, 54816.998-55219.742001 s, 62708 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 54816.998-55219.742001 s.
```

<!-- signal: duration, 54816.998-55219.742001 s, 62708 values -->
![duration](../240/signal-848-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 54816.998-55219.742001 s.
```

<!-- signal: operation_name, 54816.998-55219.742001 s, 62708 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 54816.998-55219.742001 s.
```

<!-- signal: parent_span, 54816.998-55219.742001 s, 62708 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 54816.998-55219.742001 s.
```

<!-- signal: span_id, 54816.998-55219.742001 s, 62708 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 54816.998-55219.742001 s.
```

<!-- signal: status_code, 54816.998-55219.742001 s, 62708 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 54816.998-55219.742001 s.
```

<!-- signal: trace_id, 54816.998-55219.742001 s, 62708 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 54816.998-55219.742001 s.
```

<!-- signal: type, 54816.998-55219.742001 s, 62708 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 54816.998-55219.742001 s.
```

```text
        Source: part 00043
```

<!-- signal: cmdb_id, 55219.742-56500.147001 s, 199452 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 55219.742-56500.147001 s.
```

<!-- signal: duration, 55219.742-56500.147001 s, 199452 values -->
![duration](../240/signal-856-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 55219.742-56500.147001 s.
```

<!-- signal: operation_name, 55219.742-56500.147001 s, 199452 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 55219.742-56500.147001 s.
```

<!-- signal: parent_span, 55219.742-56500.147001 s, 199452 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 55219.742-56500.147001 s.
```

<!-- signal: span_id, 55219.742-56500.147001 s, 199452 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 55219.742-56500.147001 s.
```

<!-- signal: status_code, 55219.742-56500.147001 s, 199452 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 55219.742-56500.147001 s.
```

<!-- signal: trace_id, 55219.742-56500.147001 s, 199452 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 55219.742-56500.147001 s.
```

<!-- signal: type, 55219.742-56500.147001 s, 199452 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 55219.742-56500.147001 s.
```

```text
        Source: part 00044
```

<!-- signal: cmdb_id, 56500.148-56500.149001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 56500.148-56500.149001 s.
```

<!-- signal: duration, 56500.148-56500.149001 s, 3 values -->
![duration](../240/signal-864-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 56500.148-56500.149001 s.
```

<!-- signal: operation_name, 56500.148-56500.149001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 56500.148-56500.149001 s.
```

<!-- signal: parent_span, 56500.148-56500.149001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 56500.148-56500.149001 s.
```

<!-- signal: span_id, 56500.148-56500.149001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 56500.148-56500.149001 s.
```

<!-- signal: status_code, 56500.148-56500.149001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 56500.148-56500.149001 s.
```

<!-- signal: trace_id, 56500.148-56500.149001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 56500.148-56500.149001 s.
```

<!-- signal: type, 56500.148-56500.149001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 56500.148-56500.149001 s.
```

```text
        Source: part 00045
```

<!-- signal: cmdb_id, 56500.151-56903.381001 s, 62689 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 56500.151-56903.381001 s.
```

<!-- signal: duration, 56500.151-56903.381001 s, 62689 values -->
![duration](../240/signal-872-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 56500.151-56903.381001 s.
```

<!-- signal: operation_name, 56500.151-56903.381001 s, 62689 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 56500.151-56903.381001 s.
```

<!-- signal: parent_span, 56500.151-56903.381001 s, 62689 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 56500.151-56903.381001 s.
```

<!-- signal: span_id, 56500.151-56903.381001 s, 62689 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 56500.151-56903.381001 s.
```

<!-- signal: status_code, 56500.151-56903.381001 s, 62689 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 56500.151-56903.381001 s.
```

<!-- signal: trace_id, 56500.151-56903.381001 s, 62689 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 56500.151-56903.381001 s.
```

<!-- signal: type, 56500.151-56903.381001 s, 62689 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 56500.151-56903.381001 s.
```

```text
        Source: part 00046
```

<!-- signal: cmdb_id, 56903.388-58134.811001 s, 199472 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 56903.388-58134.811001 s.
```

<!-- signal: duration, 56903.388-58134.811001 s, 199472 values -->
![duration](../240/signal-880-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 56903.388-58134.811001 s.
```

<!-- signal: operation_name, 56903.388-58134.811001 s, 199472 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 56903.388-58134.811001 s.
```

<!-- signal: parent_span, 56903.388-58134.811001 s, 199472 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 56903.388-58134.811001 s.
```

<!-- signal: span_id, 56903.388-58134.811001 s, 199472 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 56903.388-58134.811001 s.
```

<!-- signal: status_code, 56903.388-58134.811001 s, 199472 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 56903.388-58134.811001 s.
```

<!-- signal: trace_id, 56903.388-58134.811001 s, 199472 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 56903.388-58134.811001 s.
```

<!-- signal: type, 56903.388-58134.811001 s, 199472 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 56903.388-58134.811001 s.
```

```text
        Source: part 00047
```

<!-- signal: cmdb_id, 58134.813-58521.258001 s, 62672 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 58134.813-58521.258001 s.
```

<!-- signal: duration, 58134.813-58521.258001 s, 62672 values -->
![duration](../240/signal-888-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 58134.813-58521.258001 s.
```

<!-- signal: operation_name, 58134.813-58521.258001 s, 62672 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 58134.813-58521.258001 s.
```

<!-- signal: parent_span, 58134.813-58521.258001 s, 62672 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 58134.813-58521.258001 s.
```

<!-- signal: span_id, 58134.813-58521.258001 s, 62672 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 58134.813-58521.258001 s.
```

<!-- signal: status_code, 58134.813-58521.258001 s, 62672 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 58134.813-58521.258001 s.
```

<!-- signal: trace_id, 58134.813-58521.258001 s, 62672 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 58134.813-58521.258001 s.
```

<!-- signal: type, 58134.813-58521.258001 s, 62672 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 58134.813-58521.258001 s.
```

```text
        Source: part 00048
```

<!-- signal: cmdb_id, 58521.259-59729.592001 s, 199485 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 58521.259-59729.592001 s.
```

<!-- signal: duration, 58521.259-59729.592001 s, 199485 values -->
![duration](../240/signal-896-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 58521.259-59729.592001 s.
```

<!-- signal: operation_name, 58521.259-59729.592001 s, 199485 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 58521.259-59729.592001 s.
```

<!-- signal: parent_span, 58521.259-59729.592001 s, 199485 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 58521.259-59729.592001 s.
```

<!-- signal: span_id, 58521.259-59729.592001 s, 199485 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 58521.259-59729.592001 s.
```

<!-- signal: status_code, 58521.259-59729.592001 s, 199485 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 58521.259-59729.592001 s.
```

<!-- signal: trace_id, 58521.259-59729.592001 s, 199485 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 58521.259-59729.592001 s.
```

<!-- signal: type, 58521.259-59729.592001 s, 199485 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 58521.259-59729.592001 s.
```

```text
        Source: part 00049
```

<!-- signal: cmdb_id, 59729.592-59729.592001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 59729.592-59729.592001 s.
```

<!-- signal: duration, 59729.592-59729.592001 s, 1 values -->
![duration](../240/signal-904-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 59729.592-59729.592001 s.
```

<!-- signal: operation_name, 59729.592-59729.592001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 59729.592-59729.592001 s.
```

<!-- signal: parent_span, 59729.592-59729.592001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 59729.592-59729.592001 s.
```

<!-- signal: span_id, 59729.592-59729.592001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 59729.592-59729.592001 s.
```

<!-- signal: status_code, 59729.592-59729.592001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 59729.592-59729.592001 s.
```

<!-- signal: trace_id, 59729.592-59729.592001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 59729.592-59729.592001 s.
```

<!-- signal: type, 59729.592-59729.592001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 59729.592-59729.592001 s.
```

```text
        Source: part 00050
```

<!-- signal: cmdb_id, 59729.592-60098.802001 s, 62658 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 59729.592-60098.802001 s.
```

<!-- signal: duration, 59729.592-60098.802001 s, 62658 values -->
![duration](../240/signal-912-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 59729.592-60098.802001 s.
```

<!-- signal: operation_name, 59729.592-60098.802001 s, 62658 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 59729.592-60098.802001 s.
```

<!-- signal: parent_span, 59729.592-60098.802001 s, 62658 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 59729.592-60098.802001 s.
```

<!-- signal: span_id, 59729.592-60098.802001 s, 62658 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 59729.592-60098.802001 s.
```

<!-- signal: status_code, 59729.592-60098.802001 s, 62658 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 59729.592-60098.802001 s.
```

<!-- signal: trace_id, 59729.592-60098.802001 s, 62658 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 59729.592-60098.802001 s.
```

<!-- signal: type, 59729.592-60098.802001 s, 62658 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 59729.592-60098.802001 s.
```

```text
        Source: part 00051
```

<!-- signal: cmdb_id, 60098.807-61269.104001 s, 199457 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 60098.807-61269.104001 s.
```

<!-- signal: duration, 60098.807-61269.104001 s, 199457 values -->
![duration](../240/signal-920-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 60098.807-61269.104001 s.
```

<!-- signal: operation_name, 60098.807-61269.104001 s, 199457 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 60098.807-61269.104001 s.
```

<!-- signal: parent_span, 60098.807-61269.104001 s, 199457 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 60098.807-61269.104001 s.
```

<!-- signal: span_id, 60098.807-61269.104001 s, 199457 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 60098.807-61269.104001 s.
```

<!-- signal: status_code, 60098.807-61269.104001 s, 199457 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 60098.807-61269.104001 s.
```

<!-- signal: trace_id, 60098.807-61269.104001 s, 199457 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 60098.807-61269.104001 s.
```

<!-- signal: type, 60098.807-61269.104001 s, 199457 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 60098.807-61269.104001 s.
```

```text
        Source: part 00052
```

<!-- signal: cmdb_id, 61269.105-61269.109001 s, 7 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 61269.105-61269.109001 s.
```

<!-- signal: duration, 61269.105-61269.109001 s, 7 values -->
![duration](../240/signal-928-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 61269.105-61269.109001 s.
```

<!-- signal: operation_name, 61269.105-61269.109001 s, 7 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 61269.105-61269.109001 s.
```

<!-- signal: parent_span, 61269.105-61269.109001 s, 7 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 61269.105-61269.109001 s.
```

<!-- signal: span_id, 61269.105-61269.109001 s, 7 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 61269.105-61269.109001 s.
```

<!-- signal: status_code, 61269.105-61269.109001 s, 7 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 61269.105-61269.109001 s.
```

<!-- signal: trace_id, 61269.105-61269.109001 s, 7 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 61269.105-61269.109001 s.
```

<!-- signal: type, 61269.105-61269.109001 s, 7 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 61269.105-61269.109001 s.
```

```text
        Source: part 00053
```

<!-- signal: cmdb_id, 61269.111-61630.580001 s, 62680 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 61269.111-61630.580001 s.
```

<!-- signal: duration, 61269.111-61630.580001 s, 62680 values -->
![duration](../240/signal-936-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 61269.111-61630.580001 s.
```

<!-- signal: operation_name, 61269.111-61630.580001 s, 62680 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 61269.111-61630.580001 s.
```

<!-- signal: parent_span, 61269.111-61630.580001 s, 62680 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 61269.111-61630.580001 s.
```

<!-- signal: span_id, 61269.111-61630.580001 s, 62680 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 61269.111-61630.580001 s.
```

<!-- signal: status_code, 61269.111-61630.580001 s, 62680 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 61269.111-61630.580001 s.
```

<!-- signal: trace_id, 61269.111-61630.580001 s, 62680 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 61269.111-61630.580001 s.
```

<!-- signal: type, 61269.111-61630.580001 s, 62680 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 61269.111-61630.580001 s.
```

```text
        Source: part 00054
```

<!-- signal: cmdb_id, 61630.585-62828.412001 s, 199438 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 61630.585-62828.412001 s.
```

<!-- signal: duration, 61630.585-62828.412001 s, 199438 values -->
![duration](../240/signal-944-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 61630.585-62828.412001 s.
```

<!-- signal: operation_name, 61630.585-62828.412001 s, 199438 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 61630.585-62828.412001 s.
```

<!-- signal: parent_span, 61630.585-62828.412001 s, 199438 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 61630.585-62828.412001 s.
```

<!-- signal: span_id, 61630.585-62828.412001 s, 199438 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 61630.585-62828.412001 s.
```

<!-- signal: status_code, 61630.585-62828.412001 s, 199438 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 61630.585-62828.412001 s.
```

<!-- signal: trace_id, 61630.585-62828.412001 s, 199438 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 61630.585-62828.412001 s.
```

<!-- signal: type, 61630.585-62828.412001 s, 199438 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 61630.585-62828.412001 s.
```

```text
        Source: part 00055
```

<!-- signal: cmdb_id, 62828.417-63294.359001 s, 62706 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 62828.417-63294.359001 s.
```

<!-- signal: duration, 62828.417-63294.359001 s, 62706 values -->
![duration](../240/signal-952-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 62828.417-63294.359001 s.
```

<!-- signal: operation_name, 62828.417-63294.359001 s, 62706 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 62828.417-63294.359001 s.
```

<!-- signal: parent_span, 62828.417-63294.359001 s, 62706 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 62828.417-63294.359001 s.
```

<!-- signal: span_id, 62828.417-63294.359001 s, 62706 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 62828.417-63294.359001 s.
```

<!-- signal: status_code, 62828.417-63294.359001 s, 62706 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 62828.417-63294.359001 s.
```

<!-- signal: trace_id, 62828.417-63294.359001 s, 62706 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 62828.417-63294.359001 s.
```

<!-- signal: type, 62828.417-63294.359001 s, 62706 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 62828.417-63294.359001 s.
```

```text
        Source: part 00056
```

<!-- signal: cmdb_id, 63294.359-64389.489001 s, 199485 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 63294.359-64389.489001 s.
```

<!-- signal: duration, 63294.359-64389.489001 s, 199485 values -->
![duration](../240/signal-960-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 63294.359-64389.489001 s.
```

<!-- signal: operation_name, 63294.359-64389.489001 s, 199485 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 63294.359-64389.489001 s.
```

<!-- signal: parent_span, 63294.359-64389.489001 s, 199485 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 63294.359-64389.489001 s.
```

<!-- signal: span_id, 63294.359-64389.489001 s, 199485 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 63294.359-64389.489001 s.
```

<!-- signal: status_code, 63294.359-64389.489001 s, 199485 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 63294.359-64389.489001 s.
```

<!-- signal: trace_id, 63294.359-64389.489001 s, 199485 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 63294.359-64389.489001 s.
```

<!-- signal: type, 63294.359-64389.489001 s, 199485 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 63294.359-64389.489001 s.
```

```text
        Source: part 00057
```

<!-- signal: cmdb_id, 64389.49-64727.831001 s, 62659 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 64389.49-64727.831001 s.
```

<!-- signal: duration, 64389.49-64727.831001 s, 62659 values -->
![duration](../240/signal-968-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 64389.49-64727.831001 s.
```

<!-- signal: operation_name, 64389.49-64727.831001 s, 62659 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 64389.49-64727.831001 s.
```

<!-- signal: parent_span, 64389.49-64727.831001 s, 62659 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 64389.49-64727.831001 s.
```

<!-- signal: span_id, 64389.49-64727.831001 s, 62659 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 64389.49-64727.831001 s.
```

<!-- signal: status_code, 64389.49-64727.831001 s, 62659 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 64389.49-64727.831001 s.
```

<!-- signal: trace_id, 64389.49-64727.831001 s, 62659 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 64389.49-64727.831001 s.
```

<!-- signal: type, 64389.49-64727.831001 s, 62659 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 64389.49-64727.831001 s.
```

```text
        Source: part 00058
```

<!-- signal: cmdb_id, 64727.832-65861.576001 s, 199512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 64727.832-65861.576001 s.
```

<!-- signal: duration, 64727.832-65861.576001 s, 199512 values -->
![duration](../240/signal-976-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 64727.832-65861.576001 s.
```

<!-- signal: operation_name, 64727.832-65861.576001 s, 199512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 64727.832-65861.576001 s.
```

<!-- signal: parent_span, 64727.832-65861.576001 s, 199512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 64727.832-65861.576001 s.
```

<!-- signal: span_id, 64727.832-65861.576001 s, 199512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 64727.832-65861.576001 s.
```

<!-- signal: status_code, 64727.832-65861.576001 s, 199512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 64727.832-65861.576001 s.
```

<!-- signal: trace_id, 64727.832-65861.576001 s, 199512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 64727.832-65861.576001 s.
```

<!-- signal: type, 64727.832-65861.576001 s, 199512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 64727.832-65861.576001 s.
```

```text
        Source: part 00059
```

<!-- signal: cmdb_id, 65861.577-66189.849001 s, 62632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 65861.577-66189.849001 s.
```

<!-- signal: duration, 65861.577-66189.849001 s, 62632 values -->
![duration](../240/signal-984-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 65861.577-66189.849001 s.
```

<!-- signal: operation_name, 65861.577-66189.849001 s, 62632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 65861.577-66189.849001 s.
```

<!-- signal: parent_span, 65861.577-66189.849001 s, 62632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 65861.577-66189.849001 s.
```

<!-- signal: span_id, 65861.577-66189.849001 s, 62632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 65861.577-66189.849001 s.
```

<!-- signal: status_code, 65861.577-66189.849001 s, 62632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 65861.577-66189.849001 s.
```

<!-- signal: trace_id, 65861.577-66189.849001 s, 62632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 65861.577-66189.849001 s.
```

<!-- signal: type, 65861.577-66189.849001 s, 62632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 65861.577-66189.849001 s.
```

```text
        Source: part 00060
```

<!-- signal: cmdb_id, 66189.849-67251.963001 s, 199322 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 66189.849-67251.963001 s.
```

<!-- signal: duration, 66189.849-67251.963001 s, 199322 values -->
![duration](../240/signal-992-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 66189.849-67251.963001 s.
```

<!-- signal: operation_name, 66189.849-67251.963001 s, 199322 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 66189.849-67251.963001 s.
```

<!-- signal: parent_span, 66189.849-67251.963001 s, 199322 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 66189.849-67251.963001 s.
```

<!-- signal: span_id, 66189.849-67251.963001 s, 199322 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 66189.849-67251.963001 s.
```

<!-- signal: status_code, 66189.849-67251.963001 s, 199322 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 66189.849-67251.963001 s.
```

<!-- signal: trace_id, 66189.849-67251.963001 s, 199322 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 66189.849-67251.963001 s.
```

<!-- signal: type, 66189.849-67251.963001 s, 199322 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 66189.849-67251.963001 s.
```

```text
        Source: part 00061
```

<!-- signal: cmdb_id, 67251.966-67251.966001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 67251.966-67251.966001 s.
```

<!-- signal: duration, 67251.966-67251.966001 s, 1 values -->
![duration](../240/signal-1000-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 67251.966-67251.966001 s.
```

<!-- signal: operation_name, 67251.966-67251.966001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 67251.966-67251.966001 s.
```

<!-- signal: parent_span, 67251.966-67251.966001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 67251.966-67251.966001 s.
```

<!-- signal: span_id, 67251.966-67251.966001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 67251.966-67251.966001 s.
```

<!-- signal: status_code, 67251.966-67251.966001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 67251.966-67251.966001 s.
```

<!-- signal: trace_id, 67251.966-67251.966001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 67251.966-67251.966001 s.
```

<!-- signal: type, 67251.966-67251.966001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 67251.966-67251.966001 s.
```

```text
        Source: part 00062
```

<!-- signal: cmdb_id, 67251.967-67252.013001 s, 28 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 67251.967-67252.013001 s.
```

<!-- signal: duration, 67251.967-67252.013001 s, 28 values -->
![duration](../240/signal-1008-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 67251.967-67252.013001 s.
```

<!-- signal: operation_name, 67251.967-67252.013001 s, 28 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 67251.967-67252.013001 s.
```

<!-- signal: parent_span, 67251.967-67252.013001 s, 28 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 67251.967-67252.013001 s.
```

<!-- signal: span_id, 67251.967-67252.013001 s, 28 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 67251.967-67252.013001 s.
```

<!-- signal: status_code, 67251.967-67252.013001 s, 28 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 67251.967-67252.013001 s.
```

<!-- signal: trace_id, 67251.967-67252.013001 s, 28 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 67251.967-67252.013001 s.
```

<!-- signal: type, 67251.967-67252.013001 s, 28 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 67251.967-67252.013001 s.
```

```text
        Source: part 00063
```

<!-- signal: cmdb_id, 67252.014-67584.869001 s, 62793 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 67252.014-67584.869001 s.
```

<!-- signal: duration, 67252.014-67584.869001 s, 62793 values -->
![duration](../240/signal-1016-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 67252.014-67584.869001 s.
```

<!-- signal: operation_name, 67252.014-67584.869001 s, 62793 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 67252.014-67584.869001 s.
```

<!-- signal: parent_span, 67252.014-67584.869001 s, 62793 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 67252.014-67584.869001 s.
```

<!-- signal: span_id, 67252.014-67584.869001 s, 62793 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 67252.014-67584.869001 s.
```

<!-- signal: status_code, 67252.014-67584.869001 s, 62793 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 67252.014-67584.869001 s.
```

<!-- signal: trace_id, 67252.014-67584.869001 s, 62793 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 67252.014-67584.869001 s.
```

<!-- signal: type, 67252.014-67584.869001 s, 62793 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 67252.014-67584.869001 s.
```

```text
        Source: part 00064
```

<!-- signal: cmdb_id, 67584.869-68597.473001 s, 199461 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 67584.869-68597.473001 s.
```

<!-- signal: duration, 67584.869-68597.473001 s, 199461 values -->
![duration](../240/signal-1024-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 67584.869-68597.473001 s.
```

<!-- signal: operation_name, 67584.869-68597.473001 s, 199461 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 67584.869-68597.473001 s.
```

<!-- signal: parent_span, 67584.869-68597.473001 s, 199461 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 67584.869-68597.473001 s.
```

<!-- signal: span_id, 67584.869-68597.473001 s, 199461 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 67584.869-68597.473001 s.
```

<!-- signal: status_code, 67584.869-68597.473001 s, 199461 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 67584.869-68597.473001 s.
```

<!-- signal: trace_id, 67584.869-68597.473001 s, 199461 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 67584.869-68597.473001 s.
```

<!-- signal: type, 67584.869-68597.473001 s, 199461 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 67584.869-68597.473001 s.
```

```text
        Source: part 00065
```

<!-- signal: cmdb_id, 68597.478-68597.478001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 68597.478-68597.478001 s.
```

<!-- signal: duration, 68597.478-68597.478001 s, 1 values -->
![duration](../240/signal-1032-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 68597.478-68597.478001 s.
```

<!-- signal: operation_name, 68597.478-68597.478001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 68597.478-68597.478001 s.
```

<!-- signal: parent_span, 68597.478-68597.478001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 68597.478-68597.478001 s.
```

<!-- signal: span_id, 68597.478-68597.478001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 68597.478-68597.478001 s.
```

<!-- signal: status_code, 68597.478-68597.478001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 68597.478-68597.478001 s.
```

<!-- signal: trace_id, 68597.478-68597.478001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 68597.478-68597.478001 s.
```

<!-- signal: type, 68597.478-68597.478001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 68597.478-68597.478001 s.
```

```text
        Source: part 00066
```

<!-- signal: cmdb_id, 68597.479-68597.481001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 68597.479-68597.481001 s.
```

<!-- signal: duration, 68597.479-68597.481001 s, 4 values -->
![duration](../240/signal-1040-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 68597.479-68597.481001 s.
```

<!-- signal: operation_name, 68597.479-68597.481001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 68597.479-68597.481001 s.
```

<!-- signal: parent_span, 68597.479-68597.481001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 68597.479-68597.481001 s.
```

<!-- signal: span_id, 68597.479-68597.481001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 68597.479-68597.481001 s.
```

<!-- signal: status_code, 68597.479-68597.481001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 68597.479-68597.481001 s.
```

<!-- signal: trace_id, 68597.479-68597.481001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 68597.479-68597.481001 s.
```

<!-- signal: type, 68597.479-68597.481001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 68597.479-68597.481001 s.
```

```text
        Source: part 00067
```

<!-- signal: cmdb_id, 68597.482-68911.322001 s, 62678 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 68597.482-68911.322001 s.
```

<!-- signal: duration, 68597.482-68911.322001 s, 62678 values -->
![duration](../240/signal-1048-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 68597.482-68911.322001 s.
```

<!-- signal: operation_name, 68597.482-68911.322001 s, 62678 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 68597.482-68911.322001 s.
```

<!-- signal: parent_span, 68597.482-68911.322001 s, 62678 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 68597.482-68911.322001 s.
```

<!-- signal: span_id, 68597.482-68911.322001 s, 62678 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 68597.482-68911.322001 s.
```

<!-- signal: status_code, 68597.482-68911.322001 s, 62678 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 68597.482-68911.322001 s.
```

<!-- signal: trace_id, 68597.482-68911.322001 s, 62678 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 68597.482-68911.322001 s.
```

<!-- signal: type, 68597.482-68911.322001 s, 62678 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 68597.482-68911.322001 s.
```

```text
        Source: part 00068
```

<!-- signal: cmdb_id, 68911.322-69921.419001 s, 199482 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 68911.322-69921.419001 s.
```

<!-- signal: duration, 68911.322-69921.419001 s, 199482 values -->
![duration](../240/signal-1056-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 68911.322-69921.419001 s.
```

<!-- signal: operation_name, 68911.322-69921.419001 s, 199482 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 68911.322-69921.419001 s.
```

<!-- signal: parent_span, 68911.322-69921.419001 s, 199482 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 68911.322-69921.419001 s.
```

<!-- signal: span_id, 68911.322-69921.419001 s, 199482 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 68911.322-69921.419001 s.
```

<!-- signal: status_code, 68911.322-69921.419001 s, 199482 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 68911.322-69921.419001 s.
```

<!-- signal: trace_id, 68911.322-69921.419001 s, 199482 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 68911.322-69921.419001 s.
```

<!-- signal: type, 68911.322-69921.419001 s, 199482 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 68911.322-69921.419001 s.
```

```text
        Source: part 00069
```

<!-- signal: cmdb_id, 69921.421-70251.997001 s, 62662 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 69921.421-70251.997001 s.
```

<!-- signal: duration, 69921.421-70251.997001 s, 62662 values -->
![duration](../240/signal-1064-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 69921.421-70251.997001 s.
```

<!-- signal: operation_name, 69921.421-70251.997001 s, 62662 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 69921.421-70251.997001 s.
```

<!-- signal: parent_span, 69921.421-70251.997001 s, 62662 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 69921.421-70251.997001 s.
```

<!-- signal: span_id, 69921.421-70251.997001 s, 62662 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 69921.421-70251.997001 s.
```

<!-- signal: status_code, 69921.421-70251.997001 s, 62662 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 69921.421-70251.997001 s.
```

<!-- signal: trace_id, 69921.421-70251.997001 s, 62662 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 69921.421-70251.997001 s.
```

<!-- signal: type, 69921.421-70251.997001 s, 62662 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 69921.421-70251.997001 s.
```

```text
        Source: part 00070
```

<!-- signal: cmdb_id, 70252.003-71273.936001 s, 199469 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 70252.003-71273.936001 s.
```

<!-- signal: duration, 70252.003-71273.936001 s, 199469 values -->
![duration](../240/signal-1072-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 70252.003-71273.936001 s.
```

<!-- signal: operation_name, 70252.003-71273.936001 s, 199469 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 70252.003-71273.936001 s.
```

<!-- signal: parent_span, 70252.003-71273.936001 s, 199469 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 70252.003-71273.936001 s.
```

<!-- signal: span_id, 70252.003-71273.936001 s, 199469 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 70252.003-71273.936001 s.
```

<!-- signal: status_code, 70252.003-71273.936001 s, 199469 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 70252.003-71273.936001 s.
```

<!-- signal: trace_id, 70252.003-71273.936001 s, 199469 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 70252.003-71273.936001 s.
```

<!-- signal: type, 70252.003-71273.936001 s, 199469 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 70252.003-71273.936001 s.
```

```text
        Source: part 00071
```

<!-- signal: cmdb_id, 71273.937-71273.953001 s, 9 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 71273.937-71273.953001 s.
```

<!-- signal: duration, 71273.937-71273.953001 s, 9 values -->
![duration](../240/signal-1080-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 71273.937-71273.953001 s.
```

<!-- signal: operation_name, 71273.937-71273.953001 s, 9 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 71273.937-71273.953001 s.
```

<!-- signal: parent_span, 71273.937-71273.953001 s, 9 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 71273.937-71273.953001 s.
```

<!-- signal: span_id, 71273.937-71273.953001 s, 9 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 71273.937-71273.953001 s.
```

<!-- signal: status_code, 71273.937-71273.953001 s, 9 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 71273.937-71273.953001 s.
```

<!-- signal: trace_id, 71273.937-71273.953001 s, 9 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 71273.937-71273.953001 s.
```

<!-- signal: type, 71273.937-71273.953001 s, 9 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 71273.937-71273.953001 s.
```

```text
        Source: part 00072
```

<!-- signal: cmdb_id, 71273.958-71605.174001 s, 62666 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 71273.958-71605.174001 s.
```

<!-- signal: duration, 71273.958-71605.174001 s, 62666 values -->
![duration](../240/signal-1088-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 71273.958-71605.174001 s.
```

<!-- signal: operation_name, 71273.958-71605.174001 s, 62666 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 71273.958-71605.174001 s.
```

<!-- signal: parent_span, 71273.958-71605.174001 s, 62666 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 71273.958-71605.174001 s.
```

<!-- signal: span_id, 71273.958-71605.174001 s, 62666 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 71273.958-71605.174001 s.
```

<!-- signal: status_code, 71273.958-71605.174001 s, 62666 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 71273.958-71605.174001 s.
```

<!-- signal: trace_id, 71273.958-71605.174001 s, 62666 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 71273.958-71605.174001 s.
```

<!-- signal: type, 71273.958-71605.174001 s, 62666 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 71273.958-71605.174001 s.
```

```text
        Source: part 00073
```

<!-- signal: cmdb_id, 71605.178-72691.840001 s, 199460 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 71605.178-72691.840001 s.
```

<!-- signal: duration, 71605.178-72691.840001 s, 199460 values -->
![duration](../240/signal-1096-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 71605.178-72691.840001 s.
```

<!-- signal: operation_name, 71605.178-72691.840001 s, 199460 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 71605.178-72691.840001 s.
```

<!-- signal: parent_span, 71605.178-72691.840001 s, 199460 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 71605.178-72691.840001 s.
```

<!-- signal: span_id, 71605.178-72691.840001 s, 199460 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 71605.178-72691.840001 s.
```

<!-- signal: status_code, 71605.178-72691.840001 s, 199460 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 71605.178-72691.840001 s.
```

<!-- signal: trace_id, 71605.178-72691.840001 s, 199460 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 71605.178-72691.840001 s.
```

<!-- signal: type, 71605.178-72691.840001 s, 199460 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 71605.178-72691.840001 s.
```

```text
        Source: part 00074
```

<!-- signal: cmdb_id, 72691.84-73048.942001 s, 62684 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 72691.84-73048.942001 s.
```

<!-- signal: duration, 72691.84-73048.942001 s, 62684 values -->
![duration](../240/signal-1104-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 72691.84-73048.942001 s.
```

<!-- signal: operation_name, 72691.84-73048.942001 s, 62684 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 72691.84-73048.942001 s.
```

<!-- signal: parent_span, 72691.84-73048.942001 s, 62684 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 72691.84-73048.942001 s.
```

<!-- signal: span_id, 72691.84-73048.942001 s, 62684 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 72691.84-73048.942001 s.
```

<!-- signal: status_code, 72691.84-73048.942001 s, 62684 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 72691.84-73048.942001 s.
```

<!-- signal: trace_id, 72691.84-73048.942001 s, 62684 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 72691.84-73048.942001 s.
```

<!-- signal: type, 72691.84-73048.942001 s, 62684 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 72691.84-73048.942001 s.
```

```text
        Source: part 00075
```

<!-- signal: cmdb_id, 73048.942-74211.301001 s, 199438 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 73048.942-74211.301001 s.
```

<!-- signal: duration, 73048.942-74211.301001 s, 199438 values -->
![duration](../240/signal-1112-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 73048.942-74211.301001 s.
```

<!-- signal: operation_name, 73048.942-74211.301001 s, 199438 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 73048.942-74211.301001 s.
```

<!-- signal: parent_span, 73048.942-74211.301001 s, 199438 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 73048.942-74211.301001 s.
```

<!-- signal: span_id, 73048.942-74211.301001 s, 199438 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 73048.942-74211.301001 s.
```

<!-- signal: status_code, 73048.942-74211.301001 s, 199438 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 73048.942-74211.301001 s.
```

<!-- signal: trace_id, 73048.942-74211.301001 s, 199438 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 73048.942-74211.301001 s.
```

<!-- signal: type, 73048.942-74211.301001 s, 199438 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 73048.942-74211.301001 s.
```

```text
        Source: part 00076
```

<!-- signal: cmdb_id, 74211.302-74607.215001 s, 62706 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 74211.302-74607.215001 s.
```

<!-- signal: duration, 74211.302-74607.215001 s, 62706 values -->
![duration](../240/signal-1120-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 74211.302-74607.215001 s.
```

<!-- signal: operation_name, 74211.302-74607.215001 s, 62706 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 74211.302-74607.215001 s.
```

<!-- signal: parent_span, 74211.302-74607.215001 s, 62706 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 74211.302-74607.215001 s.
```

<!-- signal: span_id, 74211.302-74607.215001 s, 62706 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 74211.302-74607.215001 s.
```

<!-- signal: status_code, 74211.302-74607.215001 s, 62706 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 74211.302-74607.215001 s.
```

<!-- signal: trace_id, 74211.302-74607.215001 s, 62706 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 74211.302-74607.215001 s.
```

<!-- signal: type, 74211.302-74607.215001 s, 62706 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 74211.302-74607.215001 s.
```

```text
        Source: part 00077
```

<!-- signal: cmdb_id, 74607.216-75966.884001 s, 199337 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 74607.216-75966.884001 s.
```

<!-- signal: duration, 74607.216-75966.884001 s, 199337 values -->
![duration](../240/signal-1128-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 74607.216-75966.884001 s.
```

<!-- signal: operation_name, 74607.216-75966.884001 s, 199337 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 74607.216-75966.884001 s.
```

<!-- signal: parent_span, 74607.216-75966.884001 s, 199337 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 74607.216-75966.884001 s.
```

<!-- signal: span_id, 74607.216-75966.884001 s, 199337 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 74607.216-75966.884001 s.
```

<!-- signal: status_code, 74607.216-75966.884001 s, 199337 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 74607.216-75966.884001 s.
```

<!-- signal: trace_id, 74607.216-75966.884001 s, 199337 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 74607.216-75966.884001 s.
```

<!-- signal: type, 74607.216-75966.884001 s, 199337 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 74607.216-75966.884001 s.
```

```text
        Source: part 00078
```

<!-- signal: cmdb_id, 75966.884-75966.884001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 75966.884-75966.884001 s.
```

<!-- signal: duration, 75966.884-75966.884001 s, 1 values -->
![duration](../240/signal-1136-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 75966.884-75966.884001 s.
```

<!-- signal: operation_name, 75966.884-75966.884001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 75966.884-75966.884001 s.
```

<!-- signal: parent_span, 75966.884-75966.884001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 75966.884-75966.884001 s.
```

<!-- signal: span_id, 75966.884-75966.884001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 75966.884-75966.884001 s.
```

<!-- signal: status_code, 75966.884-75966.884001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 75966.884-75966.884001 s.
```

<!-- signal: trace_id, 75966.884-75966.884001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 75966.884-75966.884001 s.
```

<!-- signal: type, 75966.884-75966.884001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 75966.884-75966.884001 s.
```

```text
        Source: part 00079
```

<!-- signal: cmdb_id, 75966.885-75966.891001 s, 8 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 75966.885-75966.891001 s.
```

<!-- signal: duration, 75966.885-75966.891001 s, 8 values -->
![duration](../240/signal-1144-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 75966.885-75966.891001 s.
```

<!-- signal: operation_name, 75966.885-75966.891001 s, 8 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 75966.885-75966.891001 s.
```

<!-- signal: parent_span, 75966.885-75966.891001 s, 8 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 75966.885-75966.891001 s.
```

<!-- signal: span_id, 75966.885-75966.891001 s, 8 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 75966.885-75966.891001 s.
```

<!-- signal: status_code, 75966.885-75966.891001 s, 8 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 75966.885-75966.891001 s.
```

<!-- signal: trace_id, 75966.885-75966.891001 s, 8 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 75966.885-75966.891001 s.
```

<!-- signal: type, 75966.885-75966.891001 s, 8 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 75966.885-75966.891001 s.
```

```text
        Source: part 00080
```

<!-- signal: cmdb_id, 75966.891-76445.418001 s, 62798 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 75966.891-76445.418001 s.
```

<!-- signal: duration, 75966.891-76445.418001 s, 62798 values -->
![duration](../240/signal-1152-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 75966.891-76445.418001 s.
```

<!-- signal: operation_name, 75966.891-76445.418001 s, 62798 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 75966.891-76445.418001 s.
```

<!-- signal: parent_span, 75966.891-76445.418001 s, 62798 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 75966.891-76445.418001 s.
```

<!-- signal: span_id, 75966.891-76445.418001 s, 62798 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 75966.891-76445.418001 s.
```

<!-- signal: status_code, 75966.891-76445.418001 s, 62798 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 75966.891-76445.418001 s.
```

<!-- signal: trace_id, 75966.891-76445.418001 s, 62798 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 75966.891-76445.418001 s.
```

<!-- signal: type, 75966.891-76445.418001 s, 62798 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 75966.891-76445.418001 s.
```

```text
        Source: part 00081
```

<!-- signal: cmdb_id, 76445.525-78395.600001 s, 199427 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 76445.525-78395.600001 s.
```

<!-- signal: duration, 76445.525-78395.600001 s, 199427 values -->
![duration](../240/signal-1160-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 76445.525-78395.600001 s.
```

<!-- signal: operation_name, 76445.525-78395.600001 s, 199427 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 76445.525-78395.600001 s.
```

<!-- signal: parent_span, 76445.525-78395.600001 s, 199427 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 76445.525-78395.600001 s.
```

<!-- signal: span_id, 76445.525-78395.600001 s, 199427 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 76445.525-78395.600001 s.
```

<!-- signal: status_code, 76445.525-78395.600001 s, 199427 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 76445.525-78395.600001 s.
```

<!-- signal: trace_id, 76445.525-78395.600001 s, 199427 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 76445.525-78395.600001 s.
```

<!-- signal: type, 76445.525-78395.600001 s, 199427 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 76445.525-78395.600001 s.
```

```text
        Source: part 00082
```

<!-- signal: cmdb_id, 78395.605-79446.723001 s, 62717 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 78395.605-79446.723001 s.
```

<!-- signal: duration, 78395.605-79446.723001 s, 62717 values -->
![duration](../240/signal-1168-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 78395.605-79446.723001 s.
```

<!-- signal: operation_name, 78395.605-79446.723001 s, 62717 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 78395.605-79446.723001 s.
```

<!-- signal: parent_span, 78395.605-79446.723001 s, 62717 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 78395.605-79446.723001 s.
```

<!-- signal: span_id, 78395.605-79446.723001 s, 62717 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 78395.605-79446.723001 s.
```

<!-- signal: status_code, 78395.605-79446.723001 s, 62717 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 78395.605-79446.723001 s.
```

<!-- signal: trace_id, 78395.605-79446.723001 s, 62717 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 78395.605-79446.723001 s.
```

<!-- signal: type, 78395.605-79446.723001 s, 62717 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 78395.605-79446.723001 s.
```

```text
        Source: part 00083
```

<!-- signal: cmdb_id, 79446.723-83828.084001 s, 199472 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 79446.723-83828.084001 s.
```

<!-- signal: duration, 79446.723-83828.084001 s, 199472 values -->
![duration](../240/signal-1176-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 79446.723-83828.084001 s.
```

<!-- signal: operation_name, 79446.723-83828.084001 s, 199472 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 79446.723-83828.084001 s.
```

<!-- signal: parent_span, 79446.723-83828.084001 s, 199472 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 79446.723-83828.084001 s.
```

<!-- signal: span_id, 79446.723-83828.084001 s, 199472 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 79446.723-83828.084001 s.
```

<!-- signal: status_code, 79446.723-83828.084001 s, 199472 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 79446.723-83828.084001 s.
```

<!-- signal: trace_id, 79446.723-83828.084001 s, 199472 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 79446.723-83828.084001 s.
```

<!-- signal: type, 79446.723-83828.084001 s, 199472 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 79446.723-83828.084001 s.
```

```text
        Source: part 00084
```

<!-- signal: cmdb_id, 83828.084-83828.904001 s, 32 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 83828.084-83828.904001 s.
```

<!-- signal: duration, 83828.084-83828.904001 s, 32 values -->
![duration](../240/signal-1184-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 83828.084-83828.904001 s.
```

<!-- signal: operation_name, 83828.084-83828.904001 s, 32 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 83828.084-83828.904001 s.
```

<!-- signal: parent_span, 83828.084-83828.904001 s, 32 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 83828.084-83828.904001 s.
```

<!-- signal: span_id, 83828.084-83828.904001 s, 32 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 83828.084-83828.904001 s.
```

<!-- signal: status_code, 83828.084-83828.904001 s, 32 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 83828.084-83828.904001 s.
```

<!-- signal: trace_id, 83828.084-83828.904001 s, 32 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 83828.084-83828.904001 s.
```

<!-- signal: type, 83828.084-83828.904001 s, 32 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 83828.084-83828.904001 s.
```

```text
        Source: part 00085
```

<!-- signal: cmdb_id, 83828.904-85054.904001 s, 62640 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 83828.904-85054.904001 s.
```

<!-- signal: duration, 83828.904-85054.904001 s, 62640 values -->
![duration](../240/signal-1192-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 83828.904-85054.904001 s.
```

<!-- signal: operation_name, 83828.904-85054.904001 s, 62640 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 83828.904-85054.904001 s.
```

<!-- signal: parent_span, 83828.904-85054.904001 s, 62640 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 83828.904-85054.904001 s.
```

<!-- signal: span_id, 83828.904-85054.904001 s, 62640 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 83828.904-85054.904001 s.
```

<!-- signal: status_code, 83828.904-85054.904001 s, 62640 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 83828.904-85054.904001 s.
```

<!-- signal: trace_id, 83828.904-85054.904001 s, 62640 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 83828.904-85054.904001 s.
```

<!-- signal: type, 83828.904-85054.904001 s, 62640 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 83828.904-85054.904001 s.
```

```text
        Source: part 00086
```

<!-- signal: cmdb_id, 85054.905-86399.555001 s, 70377 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 85054.905-86399.555001 s.
```

<!-- signal: duration, 85054.905-86399.555001 s, 70377 values -->
![duration](../240/signal-1200-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 85054.905-86399.555001 s.
```

<!-- signal: operation_name, 85054.905-86399.555001 s, 70377 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 85054.905-86399.555001 s.
```

<!-- signal: parent_span, 85054.905-86399.555001 s, 70377 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 85054.905-86399.555001 s.
```

<!-- signal: span_id, 85054.905-86399.555001 s, 70377 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 85054.905-86399.555001 s.
```

<!-- signal: status_code, 85054.905-86399.555001 s, 70377 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 85054.905-86399.555001 s.
```

<!-- signal: trace_id, 85054.905-86399.555001 s, 70377 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 85054.905-86399.555001 s.
```

<!-- signal: type, 85054.905-86399.555001 s, 70377 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 85054.905-86399.555001 s.
```

```text
The cloud service system, cloudbed-2, experienced one failure within the time range of March 21, 2022, from 20:00 to 20:30. The exact component that caused the failure and the underlying reason for this failure are currently unknown. You are tasked with identifying the root cause component and the root cause reason.
```

## Target

```text
{"1":{"root cause component":"checkoutservice-2","root cause reason":"container network packet corruption"}}
```
