# microsoft/openrca@1.0.0 · Task 199 · AnswerTask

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

<!-- signal: log_id, 7-69208.000001 s, 105523 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 7-69208.000001 s.
```

<!-- signal: value, 7-69208.000001 s, 105523 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 7-69208.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 69208-69278.000001 s, 166 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 69208-69278.000001 s.
```

<!-- signal: value, 69208-69278.000001 s, 166 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 69208-69278.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 69278-86398.000001 s, 17454 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 69278-86398.000001 s.
```

<!-- signal: value, 69278-86398.000001 s, 17454 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 69278-86398.000001 s.
```

```text
      Source: cmdb_id=adservice-1, log_name=log_adservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 9-77191.000001 s, 102625 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 9-77191.000001 s.
```

<!-- signal: value, 9-77191.000001 s, 102625 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 9-77191.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 77191-77201.000001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 77191-77201.000001 s.
```

<!-- signal: value, 77191-77201.000001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 77191-77201.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 77201-86392.000001 s, 3243 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 77201-86392.000001 s.
```

<!-- signal: value, 77201-86392.000001 s, 3243 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 77201-86392.000001 s.
```

```text
      Source: cmdb_id=adservice-2, log_name=log_adservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 1-39781.000001 s, 33129 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 1-39781.000001 s.
```

<!-- signal: value, 1-39781.000001 s, 33129 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 1-39781.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 39781-86393.000001 s, 72745 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 39781-86393.000001 s.
```

<!-- signal: value, 39781-86393.000001 s, 72745 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 39781-86393.000001 s.
```

```text
      Source: cmdb_id=cartservice-0, log_name=log_cartservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 3-86396.000001 s, 84736 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 3-86396.000001 s.
```

<!-- signal: value, 3-86396.000001 s, 84736 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 3-86396.000001 s.
```

```text
      Source: cmdb_id=cartservice-1, log_name=log_cartservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 6-86397.000001 s, 84758 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 6-86397.000001 s.
```

<!-- signal: value, 6-86397.000001 s, 84758 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 6-86397.000001 s.
```

```text
      Source: cmdb_id=cartservice-2, log_name=log_cartservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 1-34992.000001 s, 19905 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 1-34992.000001 s.
```

<!-- signal: value, 1-34992.000001 s, 19905 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 1-34992.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 34992-86394.000001 s, 64837 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 34992-86394.000001 s.
```

<!-- signal: value, 34992-86394.000001 s, 64837 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 34992-86394.000001 s.
```

```text
      Source: cmdb_id=checkoutservice-0, log_name=log_checkoutservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 4-86348.000001 s, 48002 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 4-86348.000001 s.
```

<!-- signal: value, 4-86348.000001 s, 48002 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 4-86348.000001 s.
```

```text
      Source: cmdb_id=checkoutservice-1, log_name=log_checkoutservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 122-86376.000001 s, 48028 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 122-86376.000001 s.
```

<!-- signal: value, 122-86376.000001 s, 48028 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 122-86376.000001 s.
```

```text
      Source: cmdb_id=checkoutservice-2, log_name=log_checkoutservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 5-86297.000001 s, 48139 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 5-86297.000001 s.
```

<!-- signal: value, 5-86297.000001 s, 48139 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 5-86297.000001 s.
```

```text
      Source: cmdb_id=currencyservice-0, log_name=log_currencyservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 1-30573.000001 s, 53138 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 1-30573.000001 s.
```

<!-- signal: value, 1-30573.000001 s, 53138 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 1-30573.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 30573-54654.000001 s, 94145 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 30573-54654.000001 s.
```

<!-- signal: value, 30573-54654.000001 s, 94145 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 30573-54654.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 54654-70444.000001 s, 94135 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 54654-70444.000001 s.
```

<!-- signal: value, 54654-70444.000001 s, 94135 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 54654-70444.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 70444-70444.000001 s, 10 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 70444-70444.000001 s.
```

<!-- signal: value, 70444-70444.000001 s, 10 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 70444-70444.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: log_id, 70444-86395.000001 s, 28055 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 70444-86395.000001 s.
```

<!-- signal: value, 70444-86395.000001 s, 28055 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 70444-86395.000001 s.
```

```text
      Source: cmdb_id=currencyservice-1, log_name=log_currencyservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 6-27167.000001 s, 45799 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 6-27167.000001 s.
```

<!-- signal: value, 6-27167.000001 s, 45799 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 6-27167.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 27167-53008.000001 s, 94140 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 27167-53008.000001 s.
```

<!-- signal: value, 27167-53008.000001 s, 94140 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 27167-53008.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 53008-69308.000001 s, 94133 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 53008-69308.000001 s.
```

<!-- signal: value, 53008-69308.000001 s, 94133 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 53008-69308.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 69308-69308.000001 s, 7 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 69308-69308.000001 s.
```

<!-- signal: value, 69308-69308.000001 s, 7 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 69308-69308.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: log_id, 69308-86399.000001 s, 35336 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 69308-86399.000001 s.
```

<!-- signal: value, 69308-86399.000001 s, 35336 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 69308-86399.000001 s.
```

```text
      Source: cmdb_id=currencyservice-2, log_name=log_currencyservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 4-23825.000001 s, 38528 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 4-23825.000001 s.
```

<!-- signal: value, 4-23825.000001 s, 38528 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 4-23825.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 23825-51355.000001 s, 94145 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 23825-51355.000001 s.
```

<!-- signal: value, 23825-51355.000001 s, 94145 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 23825-51355.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 51355-68215.000001 s, 94140 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 51355-68215.000001 s.
```

<!-- signal: value, 51355-68215.000001 s, 94140 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 51355-68215.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 68215-68215.000001 s, 5 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 68215-68215.000001 s.
```

<!-- signal: value, 68215-68215.000001 s, 5 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 68215-68215.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: log_id, 68215-86396.000001 s, 42564 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 68215-86396.000001 s.
```

<!-- signal: value, 68215-86396.000001 s, 42564 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 68215-86396.000001 s.
```

```text
      Source: cmdb_id=emailservice-0, log_name=log_emailservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 3-86336.000001 s, 6756 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 3-86336.000001 s.
```

<!-- signal: value, 3-86336.000001 s, 6756 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 3-86336.000001 s.
```

```text
      Source: cmdb_id=emailservice-1, log_name=log_emailservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 121-86374.000001 s, 6761 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 121-86374.000001 s.
```

<!-- signal: value, 121-86374.000001 s, 6761 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 121-86374.000001 s.
```

```text
      Source: cmdb_id=emailservice-2, log_name=log_emailservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 2-86344.000001 s, 6758 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 2-86344.000001 s.
```

<!-- signal: value, 2-86344.000001 s, 6758 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 2-86344.000001 s.
```

```text
      Source: cmdb_id=frontend-0, log_name=log_frontend-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 7-1397.000001 s, 11015 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 7-1397.000001 s.
```

<!-- signal: value, 7-1397.000001 s, 11015 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 7-1397.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 1397-13777.000001 s, 97883 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 1397-13777.000001 s.
```

<!-- signal: value, 1397-13777.000001 s, 97883 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 1397-13777.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 13777-24708.000001 s, 97883 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 13777-24708.000001 s.
```

<!-- signal: value, 13777-24708.000001 s, 97883 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 13777-24708.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 24708-31088.000001 s, 66378 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 24708-31088.000001 s.
```

<!-- signal: value, 24708-31088.000001 s, 66378 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 24708-31088.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: log_id, 31088-37948.000001 s, 97827 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 31088-37948.000001 s.
```

<!-- signal: value, 31088-37948.000001 s, 97827 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 31088-37948.000001 s.
```

```text
        Source: part 00005
```

<!-- signal: log_id, 37948-43358.000001 s, 97825 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 37948-43358.000001 s.
```

<!-- signal: value, 37948-43358.000001 s, 97825 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 37948-43358.000001 s.
```

```text
        Source: part 00006
```

<!-- signal: log_id, 43358-43358.000001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 43358-43358.000001 s.
```

<!-- signal: value, 43358-43358.000001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 43358-43358.000001 s.
```

```text
        Source: part 00007
```

<!-- signal: log_id, 43358-47959.000001 s, 66490 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 43358-47959.000001 s.
```

<!-- signal: value, 43358-47959.000001 s, 66490 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 43358-47959.000001 s.
```

```text
        Source: part 00008
```

<!-- signal: log_id, 47959-54208.000001 s, 97838 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 47959-54208.000001 s.
```

<!-- signal: value, 47959-54208.000001 s, 97838 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 47959-54208.000001 s.
```

```text
        Source: part 00009
```

<!-- signal: log_id, 54208-54208.000001 s, 5 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 54208-54208.000001 s.
```

<!-- signal: value, 54208-54208.000001 s, 5 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 54208-54208.000001 s.
```

```text
        Source: part 00010
```

<!-- signal: log_id, 54208-60849.000001 s, 97842 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 54208-60849.000001 s.
```

<!-- signal: value, 54208-60849.000001 s, 97842 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 54208-60849.000001 s.
```

```text
        Source: part 00011
```

<!-- signal: log_id, 60849-60849.000001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 60849-60849.000001 s.
```

<!-- signal: value, 60849-60849.000001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 60849-60849.000001 s.
```

```text
        Source: part 00012
```

<!-- signal: log_id, 60849-65969.000001 s, 66458 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 60849-65969.000001 s.
```

<!-- signal: value, 60849-65969.000001 s, 66458 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 60849-65969.000001 s.
```

```text
        Source: part 00013
```

<!-- signal: log_id, 65969-74200.000001 s, 97855 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 65969-74200.000001 s.
```

<!-- signal: value, 65969-74200.000001 s, 97855 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 65969-74200.000001 s.
```

```text
        Source: part 00014
```

<!-- signal: log_id, 74200-74210.000001 s, 27 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 74200-74210.000001 s.
```

<!-- signal: value, 74200-74210.000001 s, 27 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 74200-74210.000001 s.
```

```text
        Source: part 00015
```

<!-- signal: log_id, 74210-86390.000001 s, 77746 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 74210-86390.000001 s.
```

<!-- signal: value, 74210-86390.000001 s, 77746 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 74210-86390.000001 s.
```

```text
      Source: cmdb_id=frontend-1, log_name=log_frontend-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 17-10878.000001 s, 86516 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 17-10878.000001 s.
```

<!-- signal: value, 17-10878.000001 s, 86516 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 17-10878.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 10888-22538.000001 s, 97865 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 10888-22538.000001 s.
```

<!-- signal: value, 10888-22538.000001 s, 97865 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 10888-22538.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 22538-31819.000001 s, 97864 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 22538-31819.000001 s.
```

<!-- signal: value, 22538-31819.000001 s, 97864 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 22538-31819.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 31819-31819.000001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 31819-31819.000001 s.
```

<!-- signal: value, 31819-31819.000001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 31819-31819.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: log_id, 31819-36709.000001 s, 66414 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 31819-36709.000001 s.
```

<!-- signal: value, 31819-36709.000001 s, 66414 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 31819-36709.000001 s.
```

```text
        Source: part 00005
```

<!-- signal: log_id, 36709-41547.000001 s, 97817 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 36709-41547.000001 s.
```

<!-- signal: value, 36709-41547.000001 s, 97817 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 36709-41547.000001 s.
```

```text
        Source: part 00006
```

<!-- signal: log_id, 41547-41547.000001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 41547-41547.000001 s.
```

<!-- signal: value, 41547-41547.000001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 41547-41547.000001 s.
```

```text
        Source: part 00007
```

<!-- signal: log_id, 41547-47199.000001 s, 97813 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 41547-47199.000001 s.
```

<!-- signal: value, 41547-47199.000001 s, 97813 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 41547-47199.000001 s.
```

```text
        Source: part 00008
```

<!-- signal: log_id, 47199-47199.000001 s, 6 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 47199-47199.000001 s.
```

<!-- signal: value, 47199-47199.000001 s, 6 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 47199-47199.000001 s.
```

```text
        Source: part 00009
```

<!-- signal: log_id, 47199-50889.000001 s, 66506 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 47199-50889.000001 s.
```

<!-- signal: value, 47199-50889.000001 s, 66506 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 47199-50889.000001 s.
```

```text
        Source: part 00010
```

<!-- signal: log_id, 50889-55716.000001 s, 97805 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 50889-55716.000001 s.
```

<!-- signal: value, 50889-55716.000001 s, 97805 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 50889-55716.000001 s.
```

```text
        Source: part 00011
```

<!-- signal: log_id, 55716-58528.000001 s, 97804 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 55716-58528.000001 s.
```

<!-- signal: value, 55716-58528.000001 s, 97804 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 55716-58528.000001 s.
```

```text
        Source: part 00012
```

<!-- signal: log_id, 58528-58528.000001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 58528-58528.000001 s.
```

<!-- signal: value, 58528-58528.000001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 58528-58528.000001 s.
```

```text
        Source: part 00013
```

<!-- signal: log_id, 58528-60020.000001 s, 66534 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 58528-60020.000001 s.
```

<!-- signal: value, 58528-60020.000001 s, 66534 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 58528-60020.000001 s.
```

```text
        Source: part 00014
```

<!-- signal: log_id, 60020-62127.000001 s, 97787 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 60020-62127.000001 s.
```

<!-- signal: value, 60020-62127.000001 s, 97787 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 60020-62127.000001 s.
```

```text
        Source: part 00015
```

<!-- signal: log_id, 62127-64219.000001 s, 97784 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 62127-64219.000001 s.
```

<!-- signal: value, 62127-64219.000001 s, 97784 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 62127-64219.000001 s.
```

```text
        Source: part 00016
```

<!-- signal: log_id, 64219-64219.000001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 64219-64219.000001 s.
```

<!-- signal: value, 64219-64219.000001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 64219-64219.000001 s.
```

```text
        Source: part 00017
```

<!-- signal: log_id, 64219-65650.000001 s, 66570 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 64219-65650.000001 s.
```

<!-- signal: value, 64219-65650.000001 s, 66570 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 64219-65650.000001 s.
```

```text
        Source: part 00018
```

<!-- signal: log_id, 65650-67644.000001 s, 97783 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 65650-67644.000001 s.
```

<!-- signal: value, 65650-67644.000001 s, 97783 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 65650-67644.000001 s.
```

```text
        Source: part 00019
```

<!-- signal: log_id, 67644-69626.000001 s, 97783 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 67644-69626.000001 s.
```

<!-- signal: value, 67644-69626.000001 s, 97783 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 67644-69626.000001 s.
```

```text
        Source: part 00020
```

<!-- signal: log_id, 69626-70963.000001 s, 66578 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 69626-70963.000001 s.
```

<!-- signal: value, 69626-70963.000001 s, 66578 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 69626-70963.000001 s.
```

```text
        Source: part 00021
```

<!-- signal: log_id, 70963-85326.000001 s, 87531 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 70963-85326.000001 s.
```

<!-- signal: value, 70963-85326.000001 s, 87531 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 70963-85326.000001 s.
```

```text
      Source: cmdb_id=frontend-2, log_name=log_frontend-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 2-28312.000001 s, 97929 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 2-28312.000001 s.
```

<!-- signal: value, 2-28312.000001 s, 97929 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 2-28312.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 28312-38383.000001 s, 76684 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 28312-38383.000001 s.
```

<!-- signal: value, 28312-38383.000001 s, 76684 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 28312-38383.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 38383-44503.000001 s, 97823 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 38383-44503.000001 s.
```

<!-- signal: value, 38383-44503.000001 s, 97823 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 38383-44503.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 44503-50003.000001 s, 97818 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 44503-50003.000001 s.
```

<!-- signal: value, 44503-50003.000001 s, 97818 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 44503-50003.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: log_id, 50003-50003.000001 s, 5 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 50003-50003.000001 s.
```

<!-- signal: value, 50003-50003.000001 s, 5 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 50003-50003.000001 s.
```

```text
        Source: part 00005
```

<!-- signal: log_id, 50003-53633.000001 s, 66498 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 50003-53633.000001 s.
```

<!-- signal: value, 50003-53633.000001 s, 66498 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 50003-53633.000001 s.
```

```text
        Source: part 00006
```

<!-- signal: log_id, 53633-59084.000001 s, 97833 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 53633-59084.000001 s.
```

<!-- signal: value, 53633-59084.000001 s, 97833 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 53633-59084.000001 s.
```

```text
        Source: part 00007
```

<!-- signal: log_id, 59084-59084.000001 s, 17 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 59084-59084.000001 s.
```

<!-- signal: value, 59084-59084.000001 s, 17 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 59084-59084.000001 s.
```

```text
        Source: part 00008
```

<!-- signal: log_id, 59084-67554.000001 s, 97850 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 59084-67554.000001 s.
```

<!-- signal: value, 59084-67554.000001 s, 97850 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 59084-67554.000001 s.
```

```text
        Source: part 00009
```

<!-- signal: log_id, 67554-73124.000001 s, 66444 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 67554-73124.000001 s.
```

<!-- signal: value, 67554-73124.000001 s, 66444 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 67554-73124.000001 s.
```

```text
        Source: part 00010
```

<!-- signal: log_id, 73124-86394.000001 s, 85888 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 73124-86394.000001 s.
```

<!-- signal: value, 73124-86394.000001 s, 85888 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 73124-86394.000001 s.
```

```text
      Source: cmdb_id=paymentservice-0, log_name=log_paymentservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 125-86378.000001 s, 3617 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 125-86378.000001 s.
```

<!-- signal: value, 125-86378.000001 s, 3617 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 125-86378.000001 s.
```

```text
      Source: cmdb_id=paymentservice-1, log_name=log_paymentservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 138-86290.000001 s, 3618 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 138-86290.000001 s.
```

<!-- signal: value, 138-86290.000001 s, 3618 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 138-86290.000001 s.
```

```text
      Source: cmdb_id=paymentservice-2, log_name=log_paymentservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 3-86345.000001 s, 3615 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 3-86345.000001 s.
```

<!-- signal: value, 3-86345.000001 s, 3615 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 3-86345.000001 s.
```

```text
      Source: cmdb_id=productcatalogservice-0, log_name=log_productcatalogservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 1-18662.000001 s, 106767 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 1-18662.000001 s.
```

<!-- signal: value, 1-18662.000001 s, 106767 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 1-18662.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 18662-18712.000001 s, 319 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 18662-18712.000001 s.
```

<!-- signal: value, 18662-18712.000001 s, 319 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 18662-18712.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 18712-26652.000001 s, 58320 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 18712-26652.000001 s.
```

<!-- signal: value, 18712-26652.000001 s, 58320 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 18712-26652.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 26652-37873.000001 s, 107302 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 26652-37873.000001 s.
```

<!-- signal: value, 26652-37873.000001 s, 107302 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 26652-37873.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: log_id, 37873-44923.000001 s, 107106 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 37873-44923.000001 s.
```

<!-- signal: value, 37873-44923.000001 s, 107106 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 37873-44923.000001 s.
```

```text
        Source: part 00005
```

<!-- signal: log_id, 44923-44933.000001 s, 196 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 44923-44933.000001 s.
```

<!-- signal: value, 44923-44933.000001 s, 196 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 44923-44933.000001 s.
```

```text
        Source: part 00006
```

<!-- signal: log_id, 44933-47943.000001 s, 47540 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 44933-47943.000001 s.
```

<!-- signal: value, 44933-47943.000001 s, 47540 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 44933-47943.000001 s.
```

```text
        Source: part 00007
```

<!-- signal: log_id, 47943-54693.000001 s, 106866 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 47943-54693.000001 s.
```

<!-- signal: value, 47943-54693.000001 s, 106866 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 47943-54693.000001 s.
```

```text
        Source: part 00008
```

<!-- signal: log_id, 54693-54693.000001 s, 5 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 54693-54693.000001 s.
```

<!-- signal: value, 54693-54693.000001 s, 5 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 54693-54693.000001 s.
```

```text
        Source: part 00009
```

<!-- signal: log_id, 54703-54712.000001 s, 412 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 54703-54712.000001 s.
```

<!-- signal: value, 54703-54712.000001 s, 412 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 54703-54712.000001 s.
```

```text
        Source: part 00010
```

<!-- signal: log_id, 54712-60164.000001 s, 107283 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 54712-60164.000001 s.
```

<!-- signal: value, 54712-60164.000001 s, 107283 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 54712-60164.000001 s.
```

```text
        Source: part 00011
```

<!-- signal: log_id, 60164-62494.000001 s, 47578 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 60164-62494.000001 s.
```

<!-- signal: value, 60164-62494.000001 s, 47578 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 60164-62494.000001 s.
```

```text
        Source: part 00012
```

<!-- signal: log_id, 62494-67443.000001 s, 106558 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 62494-67443.000001 s.
```

<!-- signal: value, 62494-67443.000001 s, 106558 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 62494-67443.000001 s.
```

```text
        Source: part 00013
```

<!-- signal: log_id, 67443-72774.000001 s, 106558 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 67443-72774.000001 s.
```

<!-- signal: value, 67443-72774.000001 s, 106558 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 67443-72774.000001 s.
```

```text
        Source: part 00014
```

<!-- signal: log_id, 72774-79574.000001 s, 49028 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 72774-79574.000001 s.
```

<!-- signal: value, 72774-79574.000001 s, 49028 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 72774-79574.000001 s.
```

```text
        Source: part 00015
```

<!-- signal: log_id, 79574-86395.000001 s, 25087 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 79574-86395.000001 s.
```

<!-- signal: value, 79574-86395.000001 s, 25087 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 79574-86395.000001 s.
```

```text
      Source: cmdb_id=productcatalogservice-1, log_name=log_productcatalogservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 1-18662.000001 s, 106775 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 1-18662.000001 s.
```

<!-- signal: value, 1-18662.000001 s, 106775 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 1-18662.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 18662-18742.000001 s, 524 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 18662-18742.000001 s.
```

<!-- signal: value, 18662-18742.000001 s, 524 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 18662-18742.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 18742-32992.000001 s, 107299 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 18742-32992.000001 s.
```

<!-- signal: value, 18742-32992.000001 s, 107299 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 18742-32992.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 32992-35402.000001 s, 22459 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 32992-35402.000001 s.
```

<!-- signal: value, 32992-35402.000001 s, 22459 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 32992-35402.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: log_id, 35402-42352.000001 s, 107051 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 35402-42352.000001 s.
```

<!-- signal: value, 35402-42352.000001 s, 107051 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 35402-42352.000001 s.
```

```text
        Source: part 00005
```

<!-- signal: log_id, 42352-49423.000001 s, 106746 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 42352-49423.000001 s.
```

<!-- signal: value, 42352-49423.000001 s, 106746 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 42352-49423.000001 s.
```

```text
        Source: part 00006
```

<!-- signal: log_id, 49423-49443.000001 s, 305 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 49423-49443.000001 s.
```

<!-- signal: value, 49423-49443.000001 s, 305 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 49423-49443.000001 s.
```

```text
        Source: part 00007
```

<!-- signal: log_id, 49443-52493.000001 s, 48042 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 49443-52493.000001 s.
```

<!-- signal: value, 49443-52493.000001 s, 48042 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 49443-52493.000001 s.
```

```text
        Source: part 00008
```

<!-- signal: log_id, 52493-58293.000001 s, 107424 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 52493-58293.000001 s.
```

<!-- signal: value, 52493-58293.000001 s, 107424 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 52493-58293.000001 s.
```

```text
        Source: part 00009
```

<!-- signal: log_id, 58293-63633.000001 s, 107373 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 58293-63633.000001 s.
```

<!-- signal: value, 58293-63633.000001 s, 107373 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 58293-63633.000001 s.
```

```text
        Source: part 00010
```

<!-- signal: log_id, 63633-63633.000001 s, 51 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 63633-63633.000001 s.
```

<!-- signal: value, 63633-63633.000001 s, 51 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 63633-63633.000001 s.
```

```text
        Source: part 00011
```

<!-- signal: log_id, 63633-65853.000001 s, 47296 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 63633-65853.000001 s.
```

<!-- signal: value, 63633-65853.000001 s, 47296 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 63633-65853.000001 s.
```

```text
        Source: part 00012
```

<!-- signal: log_id, 65853-70553.000001 s, 106067 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 65853-70553.000001 s.
```

<!-- signal: value, 65853-70553.000001 s, 106067 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 65853-70553.000001 s.
```

```text
        Source: part 00013
```

<!-- signal: log_id, 70553-85004.000001 s, 104827 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 70553-85004.000001 s.
```

<!-- signal: value, 70553-85004.000001 s, 104827 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 70553-85004.000001 s.
```

```text
        Source: part 00014
```

<!-- signal: log_id, 85004-85354.000001 s, 1240 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 85004-85354.000001 s.
```

<!-- signal: value, 85004-85354.000001 s, 1240 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 85004-85354.000001 s.
```

```text
        Source: part 00015
```

<!-- signal: log_id, 85354-86394.000001 s, 3880 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 85354-86394.000001 s.
```

<!-- signal: value, 85354-86394.000001 s, 3880 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 85354-86394.000001 s.
```

```text
      Source: cmdb_id=productcatalogservice-2, log_name=log_productcatalogservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 9-8089.000001 s, 46130 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 9-8089.000001 s.
```

<!-- signal: value, 9-8089.000001 s, 46130 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 9-8089.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 8089-25090.000001 s, 107158 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 8089-25090.000001 s.
```

<!-- signal: value, 8089-25090.000001 s, 107158 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 8089-25090.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 25090-25090.000001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 25090-25090.000001 s.
```

<!-- signal: value, 25090-25090.000001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 25090-25090.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 25090-25140.000001 s, 332 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 25090-25140.000001 s.
```

<!-- signal: value, 25090-25140.000001 s, 332 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 25090-25140.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: log_id, 25140-37150.000001 s, 107491 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 25140-37150.000001 s.
```

<!-- signal: value, 25140-37150.000001 s, 107491 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 25140-37150.000001 s.
```

```text
        Source: part 00005
```

<!-- signal: log_id, 37150-39910.000001 s, 47162 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 37150-39910.000001 s.
```

<!-- signal: value, 37150-39910.000001 s, 47162 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 37150-39910.000001 s.
```

```text
        Source: part 00006
```

<!-- signal: log_id, 39910-47151.000001 s, 106849 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 39910-47151.000001 s.
```

<!-- signal: value, 39910-47151.000001 s, 106849 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 39910-47151.000001 s.
```

```text
        Source: part 00007
```

<!-- signal: log_id, 47151-47171.000001 s, 168 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 47151-47171.000001 s.
```

<!-- signal: value, 47151-47171.000001 s, 168 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 47151-47171.000001 s.
```

```text
        Source: part 00008
```

<!-- signal: log_id, 47171-53961.000001 s, 106828 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 47171-53961.000001 s.
```

<!-- signal: value, 47171-53961.000001 s, 106828 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 47171-53961.000001 s.
```

```text
        Source: part 00009
```

<!-- signal: log_id, 53961-53971.000001 s, 189 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 53961-53971.000001 s.
```

<!-- signal: value, 53961-53971.000001 s, 189 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 53961-53971.000001 s.
```

```text
        Source: part 00010
```

<!-- signal: log_id, 53971-56280.000001 s, 48110 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 53971-56280.000001 s.
```

<!-- signal: value, 53971-56280.000001 s, 48110 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 53971-56280.000001 s.
```

```text
        Source: part 00011
```

<!-- signal: log_id, 56280-61931.000001 s, 107395 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 56280-61931.000001 s.
```

<!-- signal: value, 56280-61931.000001 s, 107395 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 56280-61931.000001 s.
```

```text
        Source: part 00012
```

<!-- signal: log_id, 61931-66941.000001 s, 107369 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 61931-66941.000001 s.
```

<!-- signal: value, 61931-66941.000001 s, 107369 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 61931-66941.000001 s.
```

```text
        Source: part 00013
```

<!-- signal: log_id, 66941-66941.000001 s, 26 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 66941-66941.000001 s.
```

<!-- signal: value, 66941-66941.000001 s, 26 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 66941-66941.000001 s.
```

```text
        Source: part 00014
```

<!-- signal: log_id, 66941-69021.000001 s, 47354 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 66941-69021.000001 s.
```

<!-- signal: value, 66941-69021.000001 s, 47354 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 66941-69021.000001 s.
```

```text
        Source: part 00015
```

<!-- signal: log_id, 69021-76632.000001 s, 105423 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 69021-76632.000001 s.
```

<!-- signal: value, 69021-76632.000001 s, 105423 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 69021-76632.000001 s.
```

```text
        Source: part 00016
```

<!-- signal: log_id, 76632-86392.000001 s, 38982 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 76632-86392.000001 s.
```

<!-- signal: value, 76632-86392.000001 s, 38982 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 76632-86392.000001 s.
```

```text
      Source: cmdb_id=recommendationservice-0, log_name=log_recommendationservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 8-56509.000001 s, 86044 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 8-56509.000001 s.
```

<!-- signal: value, 8-56509.000001 s, 86044 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 8-56509.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 56509-67470.000001 s, 31695 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 56509-67470.000001 s.
```

<!-- signal: value, 56509-67470.000001 s, 31695 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 56509-67470.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 67470-86390.000001 s, 25647 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 67470-86390.000001 s.
```

<!-- signal: value, 67470-86390.000001 s, 25647 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 67470-86390.000001 s.
```

```text
      Source: cmdb_id=recommendationservice-1, log_name=log_recommendationservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 6-56507.000001 s, 86061 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 6-56507.000001 s.
```

<!-- signal: value, 6-56507.000001 s, 86061 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 6-56507.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 56507-86397.000001 s, 57356 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 56507-86397.000001 s.
```

<!-- signal: value, 56507-86397.000001 s, 57356 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 56507-86397.000001 s.
```

```text
      Source: cmdb_id=recommendationservice-2, log_name=log_recommendationservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 1-56533.000001 s, 86085 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 1-56533.000001 s.
```

<!-- signal: value, 1-56533.000001 s, 86085 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 1-56533.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 56543-59263.000001 s, 6995 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 56543-59263.000001 s.
```

<!-- signal: value, 56543-59263.000001 s, 6995 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 56543-59263.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 59263-86394.000001 s, 50251 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 59263-86394.000001 s.
```

<!-- signal: value, 59263-86394.000001 s, 50251 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 59263-86394.000001 s.
```

```text
      Source: cmdb_id=redis-cart-0, log_name=log_redis-cart-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 24-85766.000001 s, 110 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 24-85766.000001 s.
```

<!-- signal: value, 24-85766.000001 s, 110 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 24-85766.000001 s.
```

```text
      Source: cmdb_id=shippingservice-0, log_name=log_shippingservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 7-86379.000001 s, 43556 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 7-86379.000001 s.
```

<!-- signal: value, 7-86379.000001 s, 43556 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 7-86379.000001 s.
```

```text
      Source: cmdb_id=shippingservice-1, log_name=log_shippingservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 3-86385.000001 s, 43516 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 3-86385.000001 s.
```

<!-- signal: value, 3-86385.000001 s, 43516 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 3-86385.000001 s.
```

```text
      Source: cmdb_id=shippingservice-2, log_name=log_shippingservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 5-86365.000001 s, 43501 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 5-86365.000001 s.
```

<!-- signal: value, 5-86365.000001 s, 43501 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 5-86365.000001 s.
```

```text
    Source: log_service.csv
      Source: cmdb_id=cartservice-0, log_name=log_cartservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 1-41873.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 1-41873.000001 s.
```

<!-- signal: value, 1-41873.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 1-41873.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 41873-61409.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 41873-61409.000001 s.
```

<!-- signal: value, 41873-61409.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 41873-61409.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 61409-86398.000001 s, 237963 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 61409-86398.000001 s.
```

<!-- signal: value, 61409-86398.000001 s, 237963 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 61409-86398.000001 s.
```

```text
      Source: cmdb_id=cartservice-1, log_name=log_cartservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 0-5622.000001 s, 24181 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 0-5622.000001 s.
```

<!-- signal: value, 0-5622.000001 s, 24181 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 0-5622.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 5622-43849.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 5622-43849.000001 s.
```

<!-- signal: value, 5622-43849.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 5622-43849.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 43850-62792.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 43850-62792.000001 s.
```

<!-- signal: value, 43850-62792.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 43850-62792.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 62792-86399.000001 s, 214368 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 62792-86399.000001 s.
```

<!-- signal: value, 62792-86399.000001 s, 214368 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 62792-86399.000001 s.
```

```text
      Source: cmdb_id=cartservice-2, log_name=log_cartservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 0-11081.000001 s, 47776 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 0-11081.000001 s.
```

<!-- signal: value, 0-11081.000001 s, 47776 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 0-11081.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 11081-46054.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 11081-46054.000001 s.
```

<!-- signal: value, 11081-46054.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 11081-46054.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 46054-64231.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 46054-64231.000001 s.
```

<!-- signal: value, 46054-64231.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 46054-64231.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 64231-86396.000001 s, 190480 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 64231-86396.000001 s.
```

<!-- signal: value, 64231-86396.000001 s, 190480 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 64231-86396.000001 s.
```

```text
      Source: cmdb_id=checkoutservice-0, log_name=log_checkoutservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 0-86338.000001 s, 10548 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 0-86338.000001 s.
```

<!-- signal: value, 0-86338.000001 s, 10548 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 0-86338.000001 s.
```

```text
      Source: cmdb_id=checkoutservice-1, log_name=log_checkoutservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 117-86369.000001 s, 10540 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 117-86369.000001 s.
```

<!-- signal: value, 117-86369.000001 s, 10540 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 117-86369.000001 s.
```

```text
      Source: cmdb_id=checkoutservice-2, log_name=log_checkoutservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 1-86289.000001 s, 10548 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 1-86289.000001 s.
```

<!-- signal: value, 1-86289.000001 s, 10548 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 1-86289.000001 s.
```

```text
      Source: cmdb_id=currencyservice-0, log_name=log_currencyservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 0-15181.000001 s, 40028 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 0-15181.000001 s.
```

<!-- signal: value, 0-15181.000001 s, 40028 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 0-15181.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 15181-59590.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 15181-59590.000001 s.
```

<!-- signal: value, 15181-59590.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 15181-59590.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 59590-86398.000001 s, 162700 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 59590-86398.000001 s.
```

<!-- signal: value, 59590-86398.000001 s, 162700 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 59590-86398.000001 s.
```

```text
      Source: cmdb_id=currencyservice-1, log_name=log_currencyservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 0-32656.000001 s, 99444 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 0-32656.000001 s.
```

<!-- signal: value, 0-32656.000001 s, 99444 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 0-32656.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 32656-65495.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 32656-65495.000001 s.
```

<!-- signal: value, 32656-65495.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 32656-65495.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 65495-86399.000001 s, 102850 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 65495-86399.000001 s.
```

<!-- signal: value, 65495-86399.000001 s, 102850 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 65495-86399.000001 s.
```

```text
      Source: cmdb_id=currencyservice-2, log_name=log_currencyservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 0-41782.000001 s, 159294 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 0-41782.000001 s.
```

<!-- signal: value, 0-41782.000001 s, 159294 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 0-41782.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 41782-70916.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 41782-70916.000001 s.
```

<!-- signal: value, 41782-70916.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 41782-70916.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 70916-86399.000001 s, 43234 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 70916-86399.000001 s.
```

<!-- signal: value, 70916-86399.000001 s, 43234 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 70916-86399.000001 s.
```

```text
      Source: cmdb_id=emailservice-0, log_name=log_emailservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 0-86327.000001 s, 3509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 0-86327.000001 s.
```

<!-- signal: value, 0-86327.000001 s, 3509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 0-86327.000001 s.
```

```text
      Source: cmdb_id=emailservice-1, log_name=log_emailservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 117-86369.000001 s, 3511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 117-86369.000001 s.
```

<!-- signal: value, 117-86369.000001 s, 3511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 117-86369.000001 s.
```

```text
      Source: cmdb_id=emailservice-2, log_name=log_emailservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 1-86338.000001 s, 3510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 1-86338.000001 s.
```

<!-- signal: value, 1-86338.000001 s, 3510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 1-86338.000001 s.
```

```text
      Source: cmdb_id=frontend-0, log_name=log_frontend-service_application
        Source: part 00000
```

<!-- signal: log_id, 0-69124.000001 s, 208380 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 0-69124.000001 s.
```

<!-- signal: value, 0-69124.000001 s, 208380 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 0-69124.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 69124-86399.000001 s, 32146 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 69124-86399.000001 s.
```

<!-- signal: value, 69124-86399.000001 s, 32146 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 69124-86399.000001 s.
```

```text
      Source: cmdb_id=frontend-1, log_name=log_frontend-service_application
        Source: part 00000
```

<!-- signal: log_id, 12-61157.000001 s, 229998 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 12-61157.000001 s.
```

<!-- signal: value, 12-61157.000001 s, 229998 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 12-61157.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 61158-77833.000001 s, 140346 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 61158-77833.000001 s.
```

<!-- signal: value, 61158-77833.000001 s, 140346 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 61158-77833.000001 s.
```

```text
      Source: cmdb_id=frontend-2, log_name=log_frontend-service_application
        Source: part 00000
```

<!-- signal: log_id, 1-55958.000001 s, 121798 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 1-55958.000001 s.
```

<!-- signal: value, 1-55958.000001 s, 121798 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 1-55958.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 55958-86397.000001 s, 72055 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 55958-86397.000001 s.
```

<!-- signal: value, 55958-86397.000001 s, 72055 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 55958-86397.000001 s.
```

```text
      Source: cmdb_id=paymentservice-0, log_name=log_paymentservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 119-86369.000001 s, 7023 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 119-86369.000001 s.
```

<!-- signal: value, 119-86369.000001 s, 7023 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 119-86369.000001 s.
```

```text
      Source: cmdb_id=paymentservice-1, log_name=log_paymentservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 136-86289.000001 s, 7032 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 136-86289.000001 s.
```

<!-- signal: value, 136-86289.000001 s, 7032 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 136-86289.000001 s.
```

```text
      Source: cmdb_id=paymentservice-2, log_name=log_paymentservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 0-86338.000001 s, 7021 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 0-86338.000001 s.
```

<!-- signal: value, 0-86338.000001 s, 7021 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 0-86338.000001 s.
```

```text
      Source: cmdb_id=recommendationservice-0, log_name=log_recommendationservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 1-86398.000001 s, 63433 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 1-86398.000001 s.
```

<!-- signal: value, 1-86398.000001 s, 63433 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 1-86398.000001 s.
```

```text
      Source: cmdb_id=recommendationservice-1, log_name=log_recommendationservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 0-86399.000001 s, 63433 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 0-86399.000001 s.
```

<!-- signal: value, 0-86399.000001 s, 63433 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 0-86399.000001 s.
```

```text
      Source: cmdb_id=recommendationservice-2, log_name=log_recommendationservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 1-60219.000001 s, 42147 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 1-60219.000001 s.
```

<!-- signal: value, 1-60219.000001 s, 42147 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 1-60219.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 60220-86396.000001 s, 21398 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 60220-86396.000001 s.
```

<!-- signal: value, 60220-86396.000001 s, 21398 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 60220-86396.000001 s.
```

```text
      Source: cmdb_id=redis-cart-0, log_name=log_redis-cart-service_application
        Source: part 00000
```

<!-- signal: log_id, 580-86241.000001 s, 1090 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 580-86241.000001 s.
```

<!-- signal: value, 580-86241.000001 s, 1090 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 580-86241.000001 s.
```

```text
      Source: cmdb_id=shippingservice-0, log_name=log_shippingservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 1-86369.000001 s, 49269 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 1-86369.000001 s.
```

<!-- signal: value, 1-86369.000001 s, 49269 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 1-86369.000001 s.
```

```text
      Source: cmdb_id=shippingservice-1, log_name=log_shippingservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 0-86383.000001 s, 49261 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 0-86383.000001 s.
```

<!-- signal: value, 0-86383.000001 s, 49261 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 0-86383.000001 s.
```

```text
      Source: cmdb_id=shippingservice-2, log_name=log_shippingservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 0-86396.000001 s, 49267 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 0-86396.000001 s.
```

<!-- signal: value, 0-86396.000001 s, 49267 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 0-86396.000001 s.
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
![value](../198/signal-381-value.svg)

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
![value](../198/signal-384-value.svg)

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
![value](../198/signal-387-value.svg)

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
![value](../198/signal-390-value.svg)

```text
          Channel value: OpenRCA metric_container value, 18300-24420.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: cmdb_id, 24420-30480.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 24420-30480.000001 s.
```

<!-- signal: kpi_name, 24420-30480.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 24420-30480.000001 s.
```

<!-- signal: value, 24420-30480.000001 s, 262144 values -->
![value](../198/signal-393-value.svg)

```text
          Channel value: OpenRCA metric_container value, 24420-30480.000001 s.
```

```text
        Source: part 00005
```

<!-- signal: cmdb_id, 30480-36600.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 30480-36600.000001 s.
```

<!-- signal: kpi_name, 30480-36600.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 30480-36600.000001 s.
```

<!-- signal: value, 30480-36600.000001 s, 262144 values -->
![value](../198/signal-396-value.svg)

```text
          Channel value: OpenRCA metric_container value, 30480-36600.000001 s.
```

```text
        Source: part 00006
```

<!-- signal: cmdb_id, 36600-42720.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 36600-42720.000001 s.
```

<!-- signal: kpi_name, 36600-42720.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 36600-42720.000001 s.
```

<!-- signal: value, 36600-42720.000001 s, 262144 values -->
![value](../198/signal-399-value.svg)

```text
          Channel value: OpenRCA metric_container value, 36600-42720.000001 s.
```

```text
        Source: part 00007
```

<!-- signal: cmdb_id, 42720-48840.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 42720-48840.000001 s.
```

<!-- signal: kpi_name, 42720-48840.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 42720-48840.000001 s.
```

<!-- signal: value, 42720-48840.000001 s, 262144 values -->
![value](../198/signal-402-value.svg)

```text
          Channel value: OpenRCA metric_container value, 42720-48840.000001 s.
```

```text
        Source: part 00008
```

<!-- signal: cmdb_id, 48840-54900.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 48840-54900.000001 s.
```

<!-- signal: kpi_name, 48840-54900.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 48840-54900.000001 s.
```

<!-- signal: value, 48840-54900.000001 s, 262144 values -->
![value](../198/signal-405-value.svg)

```text
          Channel value: OpenRCA metric_container value, 48840-54900.000001 s.
```

```text
        Source: part 00009
```

<!-- signal: cmdb_id, 54900-61020.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 54900-61020.000001 s.
```

<!-- signal: kpi_name, 54900-61020.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 54900-61020.000001 s.
```

<!-- signal: value, 54900-61020.000001 s, 262144 values -->
![value](../198/signal-408-value.svg)

```text
          Channel value: OpenRCA metric_container value, 54900-61020.000001 s.
```

```text
        Source: part 00010
```

<!-- signal: cmdb_id, 61020-67140.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 61020-67140.000001 s.
```

<!-- signal: kpi_name, 61020-67140.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 61020-67140.000001 s.
```

<!-- signal: value, 61020-67140.000001 s, 262144 values -->
![value](../198/signal-411-value.svg)

```text
          Channel value: OpenRCA metric_container value, 61020-67140.000001 s.
```

```text
        Source: part 00011
```

<!-- signal: cmdb_id, 67140-73260.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 67140-73260.000001 s.
```

<!-- signal: kpi_name, 67140-73260.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 67140-73260.000001 s.
```

<!-- signal: value, 67140-73260.000001 s, 262144 values -->
![value](../198/signal-414-value.svg)

```text
          Channel value: OpenRCA metric_container value, 67140-73260.000001 s.
```

```text
        Source: part 00012
```

<!-- signal: cmdb_id, 73260-79380.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 73260-79380.000001 s.
```

<!-- signal: kpi_name, 73260-79380.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 73260-79380.000001 s.
```

<!-- signal: value, 73260-79380.000001 s, 262144 values -->
![value](../198/signal-417-value.svg)

```text
          Channel value: OpenRCA metric_container value, 73260-79380.000001 s.
```

```text
        Source: part 00013
```

<!-- signal: cmdb_id, 79380-85440.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 79380-85440.000001 s.
```

<!-- signal: kpi_name, 79380-85440.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 79380-85440.000001 s.
```

<!-- signal: value, 79380-85440.000001 s, 262144 values -->
![value](../198/signal-420-value.svg)

```text
          Channel value: OpenRCA metric_container value, 79380-85440.000001 s.
```

```text
        Source: part 00014
```

<!-- signal: cmdb_id, 85440-86340.000001 s, 38711 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 85440-86340.000001 s.
```

<!-- signal: kpi_name, 85440-86340.000001 s, 38711 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 85440-86340.000001 s.
```

<!-- signal: value, 85440-86340.000001 s, 38711 values -->
![value](../198/signal-423-value.svg)

```text
          Channel value: OpenRCA metric_container value, 85440-86340.000001 s.
```

```text
    Source: metric_mesh.csv
      Source: all rows
        Source: part 00000
```

<!-- signal: cmdb_id, 0-8880.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_mesh cmdb_id, 0-8880.000001 s.
```

<!-- signal: kpi_name, 0-8880.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_mesh kpi_name, 0-8880.000001 s.
```

<!-- signal: value, 0-8880.000001 s, 262144 values -->
![value](../198/signal-426-value.svg)

```text
          Channel value: OpenRCA metric_mesh value, 0-8880.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: cmdb_id, 8880-17760.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_mesh cmdb_id, 8880-17760.000001 s.
```

<!-- signal: kpi_name, 8880-17760.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_mesh kpi_name, 8880-17760.000001 s.
```

<!-- signal: value, 8880-17760.000001 s, 262144 values -->
![value](../198/signal-429-value.svg)

```text
          Channel value: OpenRCA metric_mesh value, 8880-17760.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: cmdb_id, 17760-26640.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_mesh cmdb_id, 17760-26640.000001 s.
```

<!-- signal: kpi_name, 17760-26640.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_mesh kpi_name, 17760-26640.000001 s.
```

<!-- signal: value, 17760-26640.000001 s, 262144 values -->
![value](../198/signal-432-value.svg)

```text
          Channel value: OpenRCA metric_mesh value, 17760-26640.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: cmdb_id, 26640-35460.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_mesh cmdb_id, 26640-35460.000001 s.
```

<!-- signal: kpi_name, 26640-35460.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_mesh kpi_name, 26640-35460.000001 s.
```

<!-- signal: value, 26640-35460.000001 s, 262144 values -->
![value](../198/signal-435-value.svg)

```text
          Channel value: OpenRCA metric_mesh value, 26640-35460.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: cmdb_id, 35460-44220.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_mesh cmdb_id, 35460-44220.000001 s.
```

<!-- signal: kpi_name, 35460-44220.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_mesh kpi_name, 35460-44220.000001 s.
```

<!-- signal: value, 35460-44220.000001 s, 262144 values -->
![value](../198/signal-438-value.svg)

```text
          Channel value: OpenRCA metric_mesh value, 35460-44220.000001 s.
```

```text
        Source: part 00005
```

<!-- signal: cmdb_id, 44220-52860.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_mesh cmdb_id, 44220-52860.000001 s.
```

<!-- signal: kpi_name, 44220-52860.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_mesh kpi_name, 44220-52860.000001 s.
```

<!-- signal: value, 44220-52860.000001 s, 262144 values -->
![value](../198/signal-441-value.svg)

```text
          Channel value: OpenRCA metric_mesh value, 44220-52860.000001 s.
```

```text
        Source: part 00006
```

<!-- signal: cmdb_id, 52860-61440.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_mesh cmdb_id, 52860-61440.000001 s.
```

<!-- signal: kpi_name, 52860-61440.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_mesh kpi_name, 52860-61440.000001 s.
```

<!-- signal: value, 52860-61440.000001 s, 262144 values -->
![value](../198/signal-444-value.svg)

```text
          Channel value: OpenRCA metric_mesh value, 52860-61440.000001 s.
```

```text
        Source: part 00007
```

<!-- signal: cmdb_id, 61440-70020.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_mesh cmdb_id, 61440-70020.000001 s.
```

<!-- signal: kpi_name, 61440-70020.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_mesh kpi_name, 61440-70020.000001 s.
```

<!-- signal: value, 61440-70020.000001 s, 262144 values -->
![value](../198/signal-447-value.svg)

```text
          Channel value: OpenRCA metric_mesh value, 61440-70020.000001 s.
```

```text
        Source: part 00008
```

<!-- signal: cmdb_id, 70020-78480.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_mesh cmdb_id, 70020-78480.000001 s.
```

<!-- signal: kpi_name, 70020-78480.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_mesh kpi_name, 70020-78480.000001 s.
```

<!-- signal: value, 70020-78480.000001 s, 262144 values -->
![value](../198/signal-450-value.svg)

```text
          Channel value: OpenRCA metric_mesh value, 70020-78480.000001 s.
```

```text
        Source: part 00009
```

<!-- signal: cmdb_id, 78480-86340.000001 s, 243936 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_mesh cmdb_id, 78480-86340.000001 s.
```

<!-- signal: kpi_name, 78480-86340.000001 s, 243936 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_mesh kpi_name, 78480-86340.000001 s.
```

<!-- signal: value, 78480-86340.000001 s, 243936 values -->
![value](../198/signal-453-value.svg)

```text
          Channel value: OpenRCA metric_mesh value, 78480-86340.000001 s.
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
![value](../198/signal-456-value.svg)

```text
          Channel value: OpenRCA metric_node value, 0-46200.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: cmdb_id, 46200-86340.000001 s, 227474 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_node cmdb_id, 46200-86340.000001 s.
```

<!-- signal: kpi_name, 46200-86340.000001 s, 227474 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_node kpi_name, 46200-86340.000001 s.
```

<!-- signal: value, 46200-86340.000001 s, 227474 values -->
![value](../198/signal-459-value.svg)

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
![value](../198/signal-462-value.svg)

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
![value](../198/signal-465-value.svg)

```text
          Channel value: OpenRCA metric_runtime value, 23580-47220.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: cmdb_id, 47220-70800.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_runtime cmdb_id, 47220-70800.000001 s.
```

<!-- signal: kpi_name, 47220-70800.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_runtime kpi_name, 47220-70800.000001 s.
```

<!-- signal: value, 47220-70800.000001 s, 262144 values -->
![value](../198/signal-468-value.svg)

```text
          Channel value: OpenRCA metric_runtime value, 47220-70800.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: cmdb_id, 70800-86340.000001 s, 172608 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_runtime cmdb_id, 70800-86340.000001 s.
```

<!-- signal: kpi_name, 70800-86340.000001 s, 172608 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_runtime kpi_name, 70800-86340.000001 s.
```

<!-- signal: value, 70800-86340.000001 s, 172608 values -->
![value](../198/signal-471-value.svg)

```text
          Channel value: OpenRCA metric_runtime value, 70800-86340.000001 s.
```

```text
    Source: metric_service.csv
      Source: service=adservice-grpc
        Source: part 00000
```

<!-- signal: count, 0-86340.000001 s, 1440 values -->
![count](../198/signal-472-count.svg)

```text
          Channel count: OpenRCA metric_service count, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1440 values -->
![mrt](../198/signal-473-mrt.svg)

```text
          Channel mrt: OpenRCA metric_service mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1440 values -->
![rr](../198/signal-474-rr.svg)

```text
          Channel rr: OpenRCA metric_service rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1440 values -->
![sr](../198/signal-475-sr.svg)

```text
          Channel sr: OpenRCA metric_service sr, 0-86340.000001 s.
```

```text
      Source: service=adservice-http
        Source: part 00000
```

<!-- signal: count, 0-86340.000001 s, 1440 values -->
![count](../198/signal-476-count.svg)

```text
          Channel count: OpenRCA metric_service count, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1440 values -->
![mrt](../198/signal-477-mrt.svg)

```text
          Channel mrt: OpenRCA metric_service mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1440 values -->
![rr](../198/signal-478-rr.svg)

```text
          Channel rr: OpenRCA metric_service rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1440 values -->
![sr](../198/signal-479-sr.svg)

```text
          Channel sr: OpenRCA metric_service sr, 0-86340.000001 s.
```

```text
      Source: service=cartservice-grpc
        Source: part 00000
```

<!-- signal: count, 0-86340.000001 s, 1440 values -->
![count](../198/signal-480-count.svg)

```text
          Channel count: OpenRCA metric_service count, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1440 values -->
![mrt](../198/signal-481-mrt.svg)

```text
          Channel mrt: OpenRCA metric_service mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1440 values -->
![rr](../198/signal-482-rr.svg)

```text
          Channel rr: OpenRCA metric_service rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1440 values -->
![sr](../198/signal-483-sr.svg)

```text
          Channel sr: OpenRCA metric_service sr, 0-86340.000001 s.
```

```text
      Source: service=checkoutservice-grpc
        Source: part 00000
```

<!-- signal: count, 0-86340.000001 s, 1440 values -->
![count](../198/signal-484-count.svg)

```text
          Channel count: OpenRCA metric_service count, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1440 values -->
![mrt](../198/signal-485-mrt.svg)

```text
          Channel mrt: OpenRCA metric_service mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1440 values -->
![rr](../198/signal-486-rr.svg)

```text
          Channel rr: OpenRCA metric_service rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1440 values -->
![sr](../198/signal-487-sr.svg)

```text
          Channel sr: OpenRCA metric_service sr, 0-86340.000001 s.
```

```text
      Source: service=currencyservice-grpc
        Source: part 00000
```

<!-- signal: count, 0-86340.000001 s, 1440 values -->
![count](../198/signal-488-count.svg)

```text
          Channel count: OpenRCA metric_service count, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1440 values -->
![mrt](../198/signal-489-mrt.svg)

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
![count](../198/signal-492-count.svg)

```text
          Channel count: OpenRCA metric_service count, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1440 values -->
![mrt](../198/signal-493-mrt.svg)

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
      Source: service=frontend-http
        Source: part 00000
```

<!-- signal: count, 0-86340.000001 s, 1440 values -->
![count](../198/signal-496-count.svg)

```text
          Channel count: OpenRCA metric_service count, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1440 values -->
![mrt](../198/signal-497-mrt.svg)

```text
          Channel mrt: OpenRCA metric_service mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1440 values -->
![rr](../198/signal-498-rr.svg)

```text
          Channel rr: OpenRCA metric_service rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1440 values -->
![sr](../198/signal-499-sr.svg)

```text
          Channel sr: OpenRCA metric_service sr, 0-86340.000001 s.
```

```text
      Source: service=paymentservice-grpc
        Source: part 00000
```

<!-- signal: count, 0-86340.000001 s, 1440 values -->
![count](../198/signal-500-count.svg)

```text
          Channel count: OpenRCA metric_service count, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1440 values -->
![mrt](../198/signal-501-mrt.svg)

```text
          Channel mrt: OpenRCA metric_service mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1440 values -->
![rr](../198/signal-502-rr.svg)

```text
          Channel rr: OpenRCA metric_service rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1440 values -->
![sr](../198/signal-503-sr.svg)

```text
          Channel sr: OpenRCA metric_service sr, 0-86340.000001 s.
```

```text
      Source: service=productcatalogservice-grpc
        Source: part 00000
```

<!-- signal: count, 0-86340.000001 s, 1440 values -->
![count](../198/signal-504-count.svg)

```text
          Channel count: OpenRCA metric_service count, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1440 values -->
![mrt](../198/signal-505-mrt.svg)

```text
          Channel mrt: OpenRCA metric_service mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1440 values -->
![rr](../198/signal-474-rr.svg)

```text
          Channel rr: OpenRCA metric_service rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1440 values -->
![sr](../198/signal-507-sr.svg)

```text
          Channel sr: OpenRCA metric_service sr, 0-86340.000001 s.
```

```text
      Source: service=recommendationservice-grpc
        Source: part 00000
```

<!-- signal: count, 0-86340.000001 s, 1440 values -->
![count](../198/signal-508-count.svg)

```text
          Channel count: OpenRCA metric_service count, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1440 values -->
![mrt](../198/signal-509-mrt.svg)

```text
          Channel mrt: OpenRCA metric_service mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1440 values -->
![rr](../198/signal-474-rr.svg)

```text
          Channel rr: OpenRCA metric_service rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1440 values -->
![sr](../198/signal-511-sr.svg)

```text
          Channel sr: OpenRCA metric_service sr, 0-86340.000001 s.
```

```text
      Source: service=shippingservice-grpc
        Source: part 00000
```

<!-- signal: count, 0-86340.000001 s, 1440 values -->
![count](../198/signal-512-count.svg)

```text
          Channel count: OpenRCA metric_service count, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1440 values -->
![mrt](../198/signal-513-mrt.svg)

```text
          Channel mrt: OpenRCA metric_service mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1440 values -->
![rr](../198/signal-474-rr.svg)

```text
          Channel rr: OpenRCA metric_service rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1440 values -->
![sr](../198/signal-515-sr.svg)

```text
          Channel sr: OpenRCA metric_service sr, 0-86340.000001 s.
```

```text
  Source: traces
    Source: trace_span.csv
      Source: all rows
        Source: part 00000
```

<!-- signal: cmdb_id, 0.239-3825.561001 s, 199511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 0.239-3825.561001 s.
```

<!-- signal: duration, 0.239-3825.561001 s, 199511 values -->
![duration](../198/signal-517-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 0.239-3825.561001 s.
```

<!-- signal: operation_name, 0.239-3825.561001 s, 199511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 0.239-3825.561001 s.
```

<!-- signal: parent_span, 0.239-3825.561001 s, 199511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 0.239-3825.561001 s.
```

<!-- signal: span_id, 0.239-3825.561001 s, 199511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 0.239-3825.561001 s.
```

<!-- signal: status_code, 0.239-3825.561001 s, 199511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 0.239-3825.561001 s.
```

<!-- signal: trace_id, 0.239-3825.561001 s, 199511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 0.239-3825.561001 s.
```

<!-- signal: type, 0.239-3825.561001 s, 199511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 0.239-3825.561001 s.
```

```text
        Source: part 00001
```

<!-- signal: cmdb_id, 3825.562-5052.400001 s, 62633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 3825.562-5052.400001 s.
```

<!-- signal: duration, 3825.562-5052.400001 s, 62633 values -->
![duration](../198/signal-525-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 3825.562-5052.400001 s.
```

<!-- signal: operation_name, 3825.562-5052.400001 s, 62633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 3825.562-5052.400001 s.
```

<!-- signal: parent_span, 3825.562-5052.400001 s, 62633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 3825.562-5052.400001 s.
```

<!-- signal: span_id, 3825.562-5052.400001 s, 62633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 3825.562-5052.400001 s.
```

<!-- signal: status_code, 3825.562-5052.400001 s, 62633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 3825.562-5052.400001 s.
```

<!-- signal: trace_id, 3825.562-5052.400001 s, 62633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 3825.562-5052.400001 s.
```

<!-- signal: type, 3825.562-5052.400001 s, 62633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 3825.562-5052.400001 s.
```

```text
        Source: part 00002
```

<!-- signal: cmdb_id, 5052.401-8899.277001 s, 199500 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 5052.401-8899.277001 s.
```

<!-- signal: duration, 5052.401-8899.277001 s, 199500 values -->
![duration](../198/signal-533-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 5052.401-8899.277001 s.
```

<!-- signal: operation_name, 5052.401-8899.277001 s, 199500 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 5052.401-8899.277001 s.
```

<!-- signal: parent_span, 5052.401-8899.277001 s, 199500 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 5052.401-8899.277001 s.
```

<!-- signal: span_id, 5052.401-8899.277001 s, 199500 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 5052.401-8899.277001 s.
```

<!-- signal: status_code, 5052.401-8899.277001 s, 199500 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 5052.401-8899.277001 s.
```

<!-- signal: trace_id, 5052.401-8899.277001 s, 199500 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 5052.401-8899.277001 s.
```

<!-- signal: type, 5052.401-8899.277001 s, 199500 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 5052.401-8899.277001 s.
```

```text
        Source: part 00003
```

<!-- signal: cmdb_id, 8899.283-8899.283001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 8899.283-8899.283001 s.
```

<!-- signal: duration, 8899.283-8899.283001 s, 1 values -->
![duration](../198/signal-541-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 8899.283-8899.283001 s.
```

<!-- signal: operation_name, 8899.283-8899.283001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 8899.283-8899.283001 s.
```

<!-- signal: parent_span, 8899.283-8899.283001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 8899.283-8899.283001 s.
```

<!-- signal: span_id, 8899.283-8899.283001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 8899.283-8899.283001 s.
```

<!-- signal: status_code, 8899.283-8899.283001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 8899.283-8899.283001 s.
```

<!-- signal: trace_id, 8899.283-8899.283001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 8899.283-8899.283001 s.
```

<!-- signal: type, 8899.283-8899.283001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 8899.283-8899.283001 s.
```

```text
        Source: part 00004
```

<!-- signal: cmdb_id, 8899.284-10100.076001 s, 62643 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 8899.284-10100.076001 s.
```

<!-- signal: duration, 8899.284-10100.076001 s, 62643 values -->
![duration](../198/signal-549-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 8899.284-10100.076001 s.
```

<!-- signal: operation_name, 8899.284-10100.076001 s, 62643 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 8899.284-10100.076001 s.
```

<!-- signal: parent_span, 8899.284-10100.076001 s, 62643 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 8899.284-10100.076001 s.
```

<!-- signal: span_id, 8899.284-10100.076001 s, 62643 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 8899.284-10100.076001 s.
```

<!-- signal: status_code, 8899.284-10100.076001 s, 62643 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 8899.284-10100.076001 s.
```

<!-- signal: trace_id, 8899.284-10100.076001 s, 62643 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 8899.284-10100.076001 s.
```

<!-- signal: type, 8899.284-10100.076001 s, 62643 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 8899.284-10100.076001 s.
```

```text
        Source: part 00005
```

<!-- signal: cmdb_id, 10100.077-13938.657001 s, 199498 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 10100.077-13938.657001 s.
```

<!-- signal: duration, 10100.077-13938.657001 s, 199498 values -->
![duration](../198/signal-557-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 10100.077-13938.657001 s.
```

<!-- signal: operation_name, 10100.077-13938.657001 s, 199498 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 10100.077-13938.657001 s.
```

<!-- signal: parent_span, 10100.077-13938.657001 s, 199498 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 10100.077-13938.657001 s.
```

<!-- signal: span_id, 10100.077-13938.657001 s, 199498 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 10100.077-13938.657001 s.
```

<!-- signal: status_code, 10100.077-13938.657001 s, 199498 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 10100.077-13938.657001 s.
```

<!-- signal: trace_id, 10100.077-13938.657001 s, 199498 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 10100.077-13938.657001 s.
```

<!-- signal: type, 10100.077-13938.657001 s, 199498 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 10100.077-13938.657001 s.
```

```text
        Source: part 00006
```

<!-- signal: cmdb_id, 13938.663-13939.262001 s, 6 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 13938.663-13939.262001 s.
```

<!-- signal: duration, 13938.663-13939.262001 s, 6 values -->
![duration](../198/signal-565-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 13938.663-13939.262001 s.
```

<!-- signal: operation_name, 13938.663-13939.262001 s, 6 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 13938.663-13939.262001 s.
```

<!-- signal: parent_span, 13938.663-13939.262001 s, 6 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 13938.663-13939.262001 s.
```

<!-- signal: span_id, 13938.663-13939.262001 s, 6 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 13938.663-13939.262001 s.
```

<!-- signal: status_code, 13938.663-13939.262001 s, 6 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 13938.663-13939.262001 s.
```

<!-- signal: trace_id, 13938.663-13939.262001 s, 6 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 13938.663-13939.262001 s.
```

<!-- signal: type, 13938.663-13939.262001 s, 6 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 13938.663-13939.262001 s.
```

```text
        Source: part 00007
```

<!-- signal: cmdb_id, 13939.263-15155.435001 s, 62640 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 13939.263-15155.435001 s.
```

<!-- signal: duration, 13939.263-15155.435001 s, 62640 values -->
![duration](../198/signal-573-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 13939.263-15155.435001 s.
```

<!-- signal: operation_name, 13939.263-15155.435001 s, 62640 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 13939.263-15155.435001 s.
```

<!-- signal: parent_span, 13939.263-15155.435001 s, 62640 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 13939.263-15155.435001 s.
```

<!-- signal: span_id, 13939.263-15155.435001 s, 62640 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 13939.263-15155.435001 s.
```

<!-- signal: status_code, 13939.263-15155.435001 s, 62640 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 13939.263-15155.435001 s.
```

<!-- signal: trace_id, 13939.263-15155.435001 s, 62640 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 13939.263-15155.435001 s.
```

<!-- signal: type, 13939.263-15155.435001 s, 62640 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 13939.263-15155.435001 s.
```

```text
        Source: part 00008
```

<!-- signal: cmdb_id, 15155.441-19036.748001 s, 199503 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 15155.441-19036.748001 s.
```

<!-- signal: duration, 15155.441-19036.748001 s, 199503 values -->
![duration](../198/signal-581-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 15155.441-19036.748001 s.
```

<!-- signal: operation_name, 15155.441-19036.748001 s, 199503 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 15155.441-19036.748001 s.
```

<!-- signal: parent_span, 15155.441-19036.748001 s, 199503 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 15155.441-19036.748001 s.
```

<!-- signal: span_id, 15155.441-19036.748001 s, 199503 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 15155.441-19036.748001 s.
```

<!-- signal: status_code, 15155.441-19036.748001 s, 199503 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 15155.441-19036.748001 s.
```

<!-- signal: trace_id, 15155.441-19036.748001 s, 199503 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 15155.441-19036.748001 s.
```

<!-- signal: type, 15155.441-19036.748001 s, 199503 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 15155.441-19036.748001 s.
```

```text
        Source: part 00009
```

<!-- signal: cmdb_id, 19036.749-19036.753001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 19036.749-19036.753001 s.
```

<!-- signal: duration, 19036.749-19036.753001 s, 4 values -->
![duration](../198/signal-589-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 19036.749-19036.753001 s.
```

<!-- signal: operation_name, 19036.749-19036.753001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 19036.749-19036.753001 s.
```

<!-- signal: parent_span, 19036.749-19036.753001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 19036.749-19036.753001 s.
```

<!-- signal: span_id, 19036.749-19036.753001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 19036.749-19036.753001 s.
```

<!-- signal: status_code, 19036.749-19036.753001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 19036.749-19036.753001 s.
```

<!-- signal: trace_id, 19036.749-19036.753001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 19036.749-19036.753001 s.
```

<!-- signal: type, 19036.749-19036.753001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 19036.749-19036.753001 s.
```

```text
        Source: part 00010
```

<!-- signal: cmdb_id, 19036.754-20262.622001 s, 62637 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 19036.754-20262.622001 s.
```

<!-- signal: duration, 19036.754-20262.622001 s, 62637 values -->
![duration](../198/signal-597-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 19036.754-20262.622001 s.
```

<!-- signal: operation_name, 19036.754-20262.622001 s, 62637 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 19036.754-20262.622001 s.
```

<!-- signal: parent_span, 19036.754-20262.622001 s, 62637 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 19036.754-20262.622001 s.
```

<!-- signal: span_id, 19036.754-20262.622001 s, 62637 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 19036.754-20262.622001 s.
```

<!-- signal: status_code, 19036.754-20262.622001 s, 62637 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 19036.754-20262.622001 s.
```

<!-- signal: trace_id, 19036.754-20262.622001 s, 62637 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 19036.754-20262.622001 s.
```

<!-- signal: type, 19036.754-20262.622001 s, 62637 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 19036.754-20262.622001 s.
```

```text
        Source: part 00011
```

<!-- signal: cmdb_id, 20263.118-24119.762001 s, 199845 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 20263.118-24119.762001 s.
```

<!-- signal: duration, 20263.118-24119.762001 s, 199845 values -->
![duration](../198/signal-605-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 20263.118-24119.762001 s.
```

<!-- signal: operation_name, 20263.118-24119.762001 s, 199845 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 20263.118-24119.762001 s.
```

<!-- signal: parent_span, 20263.118-24119.762001 s, 199845 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 20263.118-24119.762001 s.
```

<!-- signal: span_id, 20263.118-24119.762001 s, 199845 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 20263.118-24119.762001 s.
```

<!-- signal: status_code, 20263.118-24119.762001 s, 199845 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 20263.118-24119.762001 s.
```

<!-- signal: trace_id, 20263.118-24119.762001 s, 199845 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 20263.118-24119.762001 s.
```

<!-- signal: type, 20263.118-24119.762001 s, 199845 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 20263.118-24119.762001 s.
```

```text
        Source: part 00012
```

<!-- signal: cmdb_id, 24119.763-25337.100001 s, 62299 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 24119.763-25337.100001 s.
```

<!-- signal: duration, 24119.763-25337.100001 s, 62299 values -->
![duration](../198/signal-613-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 24119.763-25337.100001 s.
```

<!-- signal: operation_name, 24119.763-25337.100001 s, 62299 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 24119.763-25337.100001 s.
```

<!-- signal: parent_span, 24119.763-25337.100001 s, 62299 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 24119.763-25337.100001 s.
```

<!-- signal: span_id, 24119.763-25337.100001 s, 62299 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 24119.763-25337.100001 s.
```

<!-- signal: status_code, 24119.763-25337.100001 s, 62299 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 24119.763-25337.100001 s.
```

<!-- signal: trace_id, 24119.763-25337.100001 s, 62299 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 24119.763-25337.100001 s.
```

<!-- signal: type, 24119.763-25337.100001 s, 62299 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 24119.763-25337.100001 s.
```

```text
        Source: part 00013
```

<!-- signal: cmdb_id, 25337.101-29204.758001 s, 199843 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 25337.101-29204.758001 s.
```

<!-- signal: duration, 25337.101-29204.758001 s, 199843 values -->
![duration](../198/signal-621-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 25337.101-29204.758001 s.
```

<!-- signal: operation_name, 25337.101-29204.758001 s, 199843 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 25337.101-29204.758001 s.
```

<!-- signal: parent_span, 25337.101-29204.758001 s, 199843 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 25337.101-29204.758001 s.
```

<!-- signal: span_id, 25337.101-29204.758001 s, 199843 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 25337.101-29204.758001 s.
```

<!-- signal: status_code, 25337.101-29204.758001 s, 199843 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 25337.101-29204.758001 s.
```

<!-- signal: trace_id, 25337.101-29204.758001 s, 199843 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 25337.101-29204.758001 s.
```

<!-- signal: type, 25337.101-29204.758001 s, 199843 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 25337.101-29204.758001 s.
```

```text
        Source: part 00014
```

<!-- signal: cmdb_id, 29204.759-29204.760001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 29204.759-29204.760001 s.
```

<!-- signal: duration, 29204.759-29204.760001 s, 3 values -->
![duration](../198/signal-629-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 29204.759-29204.760001 s.
```

<!-- signal: operation_name, 29204.759-29204.760001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 29204.759-29204.760001 s.
```

<!-- signal: parent_span, 29204.759-29204.760001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 29204.759-29204.760001 s.
```

<!-- signal: span_id, 29204.759-29204.760001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 29204.759-29204.760001 s.
```

<!-- signal: status_code, 29204.759-29204.760001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 29204.759-29204.760001 s.
```

<!-- signal: trace_id, 29204.759-29204.760001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 29204.759-29204.760001 s.
```

<!-- signal: type, 29204.759-29204.760001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 29204.759-29204.760001 s.
```

```text
        Source: part 00015
```

<!-- signal: cmdb_id, 29204.761-30406.334001 s, 62298 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 29204.761-30406.334001 s.
```

<!-- signal: duration, 29204.761-30406.334001 s, 62298 values -->
![duration](../198/signal-637-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 29204.761-30406.334001 s.
```

<!-- signal: operation_name, 29204.761-30406.334001 s, 62298 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 29204.761-30406.334001 s.
```

<!-- signal: parent_span, 29204.761-30406.334001 s, 62298 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 29204.761-30406.334001 s.
```

<!-- signal: span_id, 29204.761-30406.334001 s, 62298 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 29204.761-30406.334001 s.
```

<!-- signal: status_code, 29204.761-30406.334001 s, 62298 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 29204.761-30406.334001 s.
```

<!-- signal: trace_id, 29204.761-30406.334001 s, 62298 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 29204.761-30406.334001 s.
```

<!-- signal: type, 29204.761-30406.334001 s, 62298 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 29204.761-30406.334001 s.
```

```text
        Source: part 00016
```

<!-- signal: cmdb_id, 30406.334-34231.615001 s, 199822 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 30406.334-34231.615001 s.
```

<!-- signal: duration, 30406.334-34231.615001 s, 199822 values -->
![duration](../198/signal-645-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 30406.334-34231.615001 s.
```

<!-- signal: operation_name, 30406.334-34231.615001 s, 199822 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 30406.334-34231.615001 s.
```

<!-- signal: parent_span, 30406.334-34231.615001 s, 199822 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 30406.334-34231.615001 s.
```

<!-- signal: span_id, 30406.334-34231.615001 s, 199822 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 30406.334-34231.615001 s.
```

<!-- signal: status_code, 30406.334-34231.615001 s, 199822 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 30406.334-34231.615001 s.
```

<!-- signal: trace_id, 30406.334-34231.615001 s, 199822 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 30406.334-34231.615001 s.
```

<!-- signal: type, 30406.334-34231.615001 s, 199822 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 30406.334-34231.615001 s.
```

```text
        Source: part 00017
```

<!-- signal: cmdb_id, 34231.617-35057.276001 s, 62322 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 34231.617-35057.276001 s.
```

<!-- signal: duration, 34231.617-35057.276001 s, 62322 values -->
![duration](../198/signal-653-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 34231.617-35057.276001 s.
```

<!-- signal: operation_name, 34231.617-35057.276001 s, 62322 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 34231.617-35057.276001 s.
```

<!-- signal: parent_span, 34231.617-35057.276001 s, 62322 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 34231.617-35057.276001 s.
```

<!-- signal: span_id, 34231.617-35057.276001 s, 62322 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 34231.617-35057.276001 s.
```

<!-- signal: status_code, 34231.617-35057.276001 s, 62322 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 34231.617-35057.276001 s.
```

<!-- signal: trace_id, 34231.617-35057.276001 s, 62322 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 34231.617-35057.276001 s.
```

<!-- signal: type, 34231.617-35057.276001 s, 62322 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 34231.617-35057.276001 s.
```

```text
        Source: part 00018
```

<!-- signal: cmdb_id, 35057.279-37002.084001 s, 199711 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 35057.279-37002.084001 s.
```

<!-- signal: duration, 35057.279-37002.084001 s, 199711 values -->
![duration](../198/signal-661-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 35057.279-37002.084001 s.
```

<!-- signal: operation_name, 35057.279-37002.084001 s, 199711 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 35057.279-37002.084001 s.
```

<!-- signal: parent_span, 35057.279-37002.084001 s, 199711 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 35057.279-37002.084001 s.
```

<!-- signal: span_id, 35057.279-37002.084001 s, 199711 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 35057.279-37002.084001 s.
```

<!-- signal: status_code, 35057.279-37002.084001 s, 199711 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 35057.279-37002.084001 s.
```

<!-- signal: trace_id, 35057.279-37002.084001 s, 199711 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 35057.279-37002.084001 s.
```

<!-- signal: type, 35057.279-37002.084001 s, 199711 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 35057.279-37002.084001 s.
```

```text
        Source: part 00019
```

<!-- signal: cmdb_id, 37002.085-37516.239001 s, 62433 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 37002.085-37516.239001 s.
```

<!-- signal: duration, 37002.085-37516.239001 s, 62433 values -->
![duration](../198/signal-669-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 37002.085-37516.239001 s.
```

<!-- signal: operation_name, 37002.085-37516.239001 s, 62433 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 37002.085-37516.239001 s.
```

<!-- signal: parent_span, 37002.085-37516.239001 s, 62433 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 37002.085-37516.239001 s.
```

<!-- signal: span_id, 37002.085-37516.239001 s, 62433 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 37002.085-37516.239001 s.
```

<!-- signal: status_code, 37002.085-37516.239001 s, 62433 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 37002.085-37516.239001 s.
```

<!-- signal: trace_id, 37002.085-37516.239001 s, 62433 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 37002.085-37516.239001 s.
```

<!-- signal: type, 37002.085-37516.239001 s, 62433 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 37002.085-37516.239001 s.
```

```text
        Source: part 00020
```

<!-- signal: cmdb_id, 37516.245-39003.801001 s, 199672 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 37516.245-39003.801001 s.
```

<!-- signal: duration, 37516.245-39003.801001 s, 199672 values -->
![duration](../198/signal-677-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 37516.245-39003.801001 s.
```

<!-- signal: operation_name, 37516.245-39003.801001 s, 199672 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 37516.245-39003.801001 s.
```

<!-- signal: parent_span, 37516.245-39003.801001 s, 199672 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 37516.245-39003.801001 s.
```

<!-- signal: span_id, 37516.245-39003.801001 s, 199672 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 37516.245-39003.801001 s.
```

<!-- signal: status_code, 37516.245-39003.801001 s, 199672 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 37516.245-39003.801001 s.
```

<!-- signal: trace_id, 37516.245-39003.801001 s, 199672 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 37516.245-39003.801001 s.
```

<!-- signal: type, 37516.245-39003.801001 s, 199672 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 37516.245-39003.801001 s.
```

```text
        Source: part 00021
```

<!-- signal: cmdb_id, 39003.803-39003.818001 s, 8 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 39003.803-39003.818001 s.
```

<!-- signal: duration, 39003.803-39003.818001 s, 8 values -->
![duration](../198/signal-685-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 39003.803-39003.818001 s.
```

<!-- signal: operation_name, 39003.803-39003.818001 s, 8 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 39003.803-39003.818001 s.
```

<!-- signal: parent_span, 39003.803-39003.818001 s, 8 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 39003.803-39003.818001 s.
```

<!-- signal: span_id, 39003.803-39003.818001 s, 8 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 39003.803-39003.818001 s.
```

<!-- signal: status_code, 39003.803-39003.818001 s, 8 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 39003.803-39003.818001 s.
```

<!-- signal: trace_id, 39003.803-39003.818001 s, 8 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 39003.803-39003.818001 s.
```

<!-- signal: type, 39003.803-39003.818001 s, 8 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 39003.803-39003.818001 s.
```

```text
        Source: part 00022
```

<!-- signal: cmdb_id, 39003.818-39442.581001 s, 62464 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 39003.818-39442.581001 s.
```

<!-- signal: duration, 39003.818-39442.581001 s, 62464 values -->
![duration](../198/signal-693-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 39003.818-39442.581001 s.
```

<!-- signal: operation_name, 39003.818-39442.581001 s, 62464 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 39003.818-39442.581001 s.
```

<!-- signal: parent_span, 39003.818-39442.581001 s, 62464 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 39003.818-39442.581001 s.
```

<!-- signal: span_id, 39003.818-39442.581001 s, 62464 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 39003.818-39442.581001 s.
```

<!-- signal: status_code, 39003.818-39442.581001 s, 62464 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 39003.818-39442.581001 s.
```

<!-- signal: trace_id, 39003.818-39442.581001 s, 62464 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 39003.818-39442.581001 s.
```

<!-- signal: type, 39003.818-39442.581001 s, 62464 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 39003.818-39442.581001 s.
```

```text
        Source: part 00023
```

<!-- signal: cmdb_id, 39442.582-41029.907001 s, 199615 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 39442.582-41029.907001 s.
```

<!-- signal: duration, 39442.582-41029.907001 s, 199615 values -->
![duration](../198/signal-701-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 39442.582-41029.907001 s.
```

<!-- signal: operation_name, 39442.582-41029.907001 s, 199615 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 39442.582-41029.907001 s.
```

<!-- signal: parent_span, 39442.582-41029.907001 s, 199615 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 39442.582-41029.907001 s.
```

<!-- signal: span_id, 39442.582-41029.907001 s, 199615 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 39442.582-41029.907001 s.
```

<!-- signal: status_code, 39442.582-41029.907001 s, 199615 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 39442.582-41029.907001 s.
```

<!-- signal: trace_id, 39442.582-41029.907001 s, 199615 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 39442.582-41029.907001 s.
```

<!-- signal: type, 39442.582-41029.907001 s, 199615 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 39442.582-41029.907001 s.
```

```text
        Source: part 00024
```

<!-- signal: cmdb_id, 41029.908-41509.284001 s, 62529 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 41029.908-41509.284001 s.
```

<!-- signal: duration, 41029.908-41509.284001 s, 62529 values -->
![duration](../198/signal-709-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 41029.908-41509.284001 s.
```

<!-- signal: operation_name, 41029.908-41509.284001 s, 62529 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 41029.908-41509.284001 s.
```

<!-- signal: parent_span, 41029.908-41509.284001 s, 62529 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 41029.908-41509.284001 s.
```

<!-- signal: span_id, 41029.908-41509.284001 s, 62529 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 41029.908-41509.284001 s.
```

<!-- signal: status_code, 41029.908-41509.284001 s, 62529 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 41029.908-41509.284001 s.
```

<!-- signal: trace_id, 41029.908-41509.284001 s, 62529 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 41029.908-41509.284001 s.
```

<!-- signal: type, 41029.908-41509.284001 s, 62529 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 41029.908-41509.284001 s.
```

```text
        Source: part 00025
```

<!-- signal: cmdb_id, 41509.285-42781.054001 s, 199460 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 41509.285-42781.054001 s.
```

<!-- signal: duration, 41509.285-42781.054001 s, 199460 values -->
![duration](../198/signal-717-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 41509.285-42781.054001 s.
```

<!-- signal: operation_name, 41509.285-42781.054001 s, 199460 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 41509.285-42781.054001 s.
```

<!-- signal: parent_span, 41509.285-42781.054001 s, 199460 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 41509.285-42781.054001 s.
```

<!-- signal: span_id, 41509.285-42781.054001 s, 199460 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 41509.285-42781.054001 s.
```

<!-- signal: status_code, 41509.285-42781.054001 s, 199460 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 41509.285-42781.054001 s.
```

<!-- signal: trace_id, 41509.285-42781.054001 s, 199460 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 41509.285-42781.054001 s.
```

<!-- signal: type, 41509.285-42781.054001 s, 199460 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 41509.285-42781.054001 s.
```

```text
        Source: part 00026
```

<!-- signal: cmdb_id, 42781.057-42781.061001 s, 5 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 42781.057-42781.061001 s.
```

<!-- signal: duration, 42781.057-42781.061001 s, 5 values -->
![duration](../198/signal-725-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 42781.057-42781.061001 s.
```

<!-- signal: operation_name, 42781.057-42781.061001 s, 5 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 42781.057-42781.061001 s.
```

<!-- signal: parent_span, 42781.057-42781.061001 s, 5 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 42781.057-42781.061001 s.
```

<!-- signal: span_id, 42781.057-42781.061001 s, 5 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 42781.057-42781.061001 s.
```

<!-- signal: status_code, 42781.057-42781.061001 s, 5 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 42781.057-42781.061001 s.
```

<!-- signal: trace_id, 42781.057-42781.061001 s, 5 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 42781.057-42781.061001 s.
```

<!-- signal: type, 42781.057-42781.061001 s, 5 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 42781.057-42781.061001 s.
```

```text
        Source: part 00027
```

<!-- signal: cmdb_id, 42781.061-43178.423001 s, 62679 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 42781.061-43178.423001 s.
```

<!-- signal: duration, 42781.061-43178.423001 s, 62679 values -->
![duration](../198/signal-733-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 42781.061-43178.423001 s.
```

<!-- signal: operation_name, 42781.061-43178.423001 s, 62679 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 42781.061-43178.423001 s.
```

<!-- signal: parent_span, 42781.061-43178.423001 s, 62679 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 42781.061-43178.423001 s.
```

<!-- signal: span_id, 42781.061-43178.423001 s, 62679 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 42781.061-43178.423001 s.
```

<!-- signal: status_code, 42781.061-43178.423001 s, 62679 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 42781.061-43178.423001 s.
```

<!-- signal: trace_id, 42781.061-43178.423001 s, 62679 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 42781.061-43178.423001 s.
```

<!-- signal: type, 42781.061-43178.423001 s, 62679 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 42781.061-43178.423001 s.
```

```text
        Source: part 00028
```

<!-- signal: cmdb_id, 43178.424-44678.306001 s, 199434 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 43178.424-44678.306001 s.
```

<!-- signal: duration, 43178.424-44678.306001 s, 199434 values -->
![duration](../198/signal-741-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 43178.424-44678.306001 s.
```

<!-- signal: operation_name, 43178.424-44678.306001 s, 199434 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 43178.424-44678.306001 s.
```

<!-- signal: parent_span, 43178.424-44678.306001 s, 199434 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 43178.424-44678.306001 s.
```

<!-- signal: span_id, 43178.424-44678.306001 s, 199434 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 43178.424-44678.306001 s.
```

<!-- signal: status_code, 43178.424-44678.306001 s, 199434 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 43178.424-44678.306001 s.
```

<!-- signal: trace_id, 43178.424-44678.306001 s, 199434 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 43178.424-44678.306001 s.
```

<!-- signal: type, 43178.424-44678.306001 s, 199434 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 43178.424-44678.306001 s.
```

```text
        Source: part 00029
```

<!-- signal: cmdb_id, 44678.306-44678.600001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 44678.306-44678.600001 s.
```

<!-- signal: duration, 44678.306-44678.600001 s, 4 values -->
![duration](../198/signal-749-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 44678.306-44678.600001 s.
```

<!-- signal: operation_name, 44678.306-44678.600001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 44678.306-44678.600001 s.
```

<!-- signal: parent_span, 44678.306-44678.600001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 44678.306-44678.600001 s.
```

<!-- signal: span_id, 44678.306-44678.600001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 44678.306-44678.600001 s.
```

<!-- signal: status_code, 44678.306-44678.600001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 44678.306-44678.600001 s.
```

<!-- signal: trace_id, 44678.306-44678.600001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 44678.306-44678.600001 s.
```

<!-- signal: type, 44678.306-44678.600001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 44678.306-44678.600001 s.
```

```text
        Source: part 00030
```

<!-- signal: cmdb_id, 44678.6-45114.383001 s, 62706 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 44678.6-45114.383001 s.
```

<!-- signal: duration, 44678.6-45114.383001 s, 62706 values -->
![duration](../198/signal-757-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 44678.6-45114.383001 s.
```

<!-- signal: operation_name, 44678.6-45114.383001 s, 62706 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 44678.6-45114.383001 s.
```

<!-- signal: parent_span, 44678.6-45114.383001 s, 62706 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 44678.6-45114.383001 s.
```

<!-- signal: span_id, 44678.6-45114.383001 s, 62706 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 44678.6-45114.383001 s.
```

<!-- signal: status_code, 44678.6-45114.383001 s, 62706 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 44678.6-45114.383001 s.
```

<!-- signal: trace_id, 44678.6-45114.383001 s, 62706 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 44678.6-45114.383001 s.
```

<!-- signal: type, 44678.6-45114.383001 s, 62706 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 44678.6-45114.383001 s.
```

```text
        Source: part 00031
```

<!-- signal: cmdb_id, 45114.384-46333.983001 s, 199428 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 45114.384-46333.983001 s.
```

<!-- signal: duration, 45114.384-46333.983001 s, 199428 values -->
![duration](../198/signal-765-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 45114.384-46333.983001 s.
```

<!-- signal: operation_name, 45114.384-46333.983001 s, 199428 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 45114.384-46333.983001 s.
```

<!-- signal: parent_span, 45114.384-46333.983001 s, 199428 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 45114.384-46333.983001 s.
```

<!-- signal: span_id, 45114.384-46333.983001 s, 199428 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 45114.384-46333.983001 s.
```

<!-- signal: status_code, 45114.384-46333.983001 s, 199428 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 45114.384-46333.983001 s.
```

<!-- signal: trace_id, 45114.384-46333.983001 s, 199428 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 45114.384-46333.983001 s.
```

<!-- signal: type, 45114.384-46333.983001 s, 199428 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 45114.384-46333.983001 s.
```

```text
        Source: part 00032
```

<!-- signal: cmdb_id, 46333.985-46333.993001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 46333.985-46333.993001 s.
```

<!-- signal: duration, 46333.985-46333.993001 s, 4 values -->
![duration](../198/signal-773-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 46333.985-46333.993001 s.
```

<!-- signal: operation_name, 46333.985-46333.993001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 46333.985-46333.993001 s.
```

<!-- signal: parent_span, 46333.985-46333.993001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 46333.985-46333.993001 s.
```

<!-- signal: span_id, 46333.985-46333.993001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 46333.985-46333.993001 s.
```

<!-- signal: status_code, 46333.985-46333.993001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 46333.985-46333.993001 s.
```

<!-- signal: trace_id, 46333.985-46333.993001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 46333.985-46333.993001 s.
```

<!-- signal: type, 46333.985-46333.993001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 46333.985-46333.993001 s.
```

```text
        Source: part 00033
```

<!-- signal: cmdb_id, 46333.999-46738.279001 s, 62712 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 46333.999-46738.279001 s.
```

<!-- signal: duration, 46333.999-46738.279001 s, 62712 values -->
![duration](../198/signal-781-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 46333.999-46738.279001 s.
```

<!-- signal: operation_name, 46333.999-46738.279001 s, 62712 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 46333.999-46738.279001 s.
```

<!-- signal: parent_span, 46333.999-46738.279001 s, 62712 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 46333.999-46738.279001 s.
```

<!-- signal: span_id, 46333.999-46738.279001 s, 62712 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 46333.999-46738.279001 s.
```

<!-- signal: status_code, 46333.999-46738.279001 s, 62712 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 46333.999-46738.279001 s.
```

<!-- signal: trace_id, 46333.999-46738.279001 s, 62712 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 46333.999-46738.279001 s.
```

<!-- signal: type, 46333.999-46738.279001 s, 62712 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 46333.999-46738.279001 s.
```

```text
        Source: part 00034
```

<!-- signal: cmdb_id, 46738.287-48033.195001 s, 199456 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 46738.287-48033.195001 s.
```

<!-- signal: duration, 46738.287-48033.195001 s, 199456 values -->
![duration](../198/signal-789-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 46738.287-48033.195001 s.
```

<!-- signal: operation_name, 46738.287-48033.195001 s, 199456 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 46738.287-48033.195001 s.
```

<!-- signal: parent_span, 46738.287-48033.195001 s, 199456 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 46738.287-48033.195001 s.
```

<!-- signal: span_id, 46738.287-48033.195001 s, 199456 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 46738.287-48033.195001 s.
```

<!-- signal: status_code, 46738.287-48033.195001 s, 199456 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 46738.287-48033.195001 s.
```

<!-- signal: trace_id, 46738.287-48033.195001 s, 199456 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 46738.287-48033.195001 s.
```

<!-- signal: type, 46738.287-48033.195001 s, 199456 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 46738.287-48033.195001 s.
```

```text
        Source: part 00035
```

<!-- signal: cmdb_id, 48033.196-48436.604001 s, 62688 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 48033.196-48436.604001 s.
```

<!-- signal: duration, 48033.196-48436.604001 s, 62688 values -->
![duration](../198/signal-797-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 48033.196-48436.604001 s.
```

<!-- signal: operation_name, 48033.196-48436.604001 s, 62688 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 48033.196-48436.604001 s.
```

<!-- signal: parent_span, 48033.196-48436.604001 s, 62688 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 48033.196-48436.604001 s.
```

<!-- signal: span_id, 48033.196-48436.604001 s, 62688 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 48033.196-48436.604001 s.
```

<!-- signal: status_code, 48033.196-48436.604001 s, 62688 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 48033.196-48436.604001 s.
```

<!-- signal: trace_id, 48033.196-48436.604001 s, 62688 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 48033.196-48436.604001 s.
```

<!-- signal: type, 48033.196-48436.604001 s, 62688 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 48033.196-48436.604001 s.
```

```text
        Source: part 00036
```

<!-- signal: cmdb_id, 48436.609-49705.776001 s, 199462 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 48436.609-49705.776001 s.
```

<!-- signal: duration, 48436.609-49705.776001 s, 199462 values -->
![duration](../198/signal-805-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 48436.609-49705.776001 s.
```

<!-- signal: operation_name, 48436.609-49705.776001 s, 199462 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 48436.609-49705.776001 s.
```

<!-- signal: parent_span, 48436.609-49705.776001 s, 199462 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 48436.609-49705.776001 s.
```

<!-- signal: span_id, 48436.609-49705.776001 s, 199462 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 48436.609-49705.776001 s.
```

<!-- signal: status_code, 48436.609-49705.776001 s, 199462 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 48436.609-49705.776001 s.
```

<!-- signal: trace_id, 48436.609-49705.776001 s, 199462 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 48436.609-49705.776001 s.
```

<!-- signal: type, 48436.609-49705.776001 s, 199462 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 48436.609-49705.776001 s.
```

```text
        Source: part 00037
```

<!-- signal: cmdb_id, 49705.776-49705.779001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 49705.776-49705.779001 s.
```

<!-- signal: duration, 49705.776-49705.779001 s, 4 values -->
![duration](../198/signal-813-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 49705.776-49705.779001 s.
```

<!-- signal: operation_name, 49705.776-49705.779001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 49705.776-49705.779001 s.
```

<!-- signal: parent_span, 49705.776-49705.779001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 49705.776-49705.779001 s.
```

<!-- signal: span_id, 49705.776-49705.779001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 49705.776-49705.779001 s.
```

<!-- signal: status_code, 49705.776-49705.779001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 49705.776-49705.779001 s.
```

<!-- signal: trace_id, 49705.776-49705.779001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 49705.776-49705.779001 s.
```

<!-- signal: type, 49705.776-49705.779001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 49705.776-49705.779001 s.
```

```text
        Source: part 00038
```

<!-- signal: cmdb_id, 49705.779-50114.625001 s, 62678 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 49705.779-50114.625001 s.
```

<!-- signal: duration, 49705.779-50114.625001 s, 62678 values -->
![duration](../198/signal-821-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 49705.779-50114.625001 s.
```

<!-- signal: operation_name, 49705.779-50114.625001 s, 62678 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 49705.779-50114.625001 s.
```

<!-- signal: parent_span, 49705.779-50114.625001 s, 62678 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 49705.779-50114.625001 s.
```

<!-- signal: span_id, 49705.779-50114.625001 s, 62678 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 49705.779-50114.625001 s.
```

<!-- signal: status_code, 49705.779-50114.625001 s, 62678 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 49705.779-50114.625001 s.
```

<!-- signal: trace_id, 49705.779-50114.625001 s, 62678 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 49705.779-50114.625001 s.
```

<!-- signal: type, 49705.779-50114.625001 s, 62678 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 49705.779-50114.625001 s.
```

```text
        Source: part 00039
```

<!-- signal: cmdb_id, 50114.626-51390.992001 s, 199449 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 50114.626-51390.992001 s.
```

<!-- signal: duration, 50114.626-51390.992001 s, 199449 values -->
![duration](../198/signal-829-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 50114.626-51390.992001 s.
```

<!-- signal: operation_name, 50114.626-51390.992001 s, 199449 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 50114.626-51390.992001 s.
```

<!-- signal: parent_span, 50114.626-51390.992001 s, 199449 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 50114.626-51390.992001 s.
```

<!-- signal: span_id, 50114.626-51390.992001 s, 199449 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 50114.626-51390.992001 s.
```

<!-- signal: status_code, 50114.626-51390.992001 s, 199449 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 50114.626-51390.992001 s.
```

<!-- signal: trace_id, 50114.626-51390.992001 s, 199449 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 50114.626-51390.992001 s.
```

<!-- signal: type, 50114.626-51390.992001 s, 199449 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 50114.626-51390.992001 s.
```

```text
        Source: part 00040
```

<!-- signal: cmdb_id, 51390.994-51797.431001 s, 62695 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 51390.994-51797.431001 s.
```

<!-- signal: duration, 51390.994-51797.431001 s, 62695 values -->
![duration](../198/signal-837-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 51390.994-51797.431001 s.
```

<!-- signal: operation_name, 51390.994-51797.431001 s, 62695 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 51390.994-51797.431001 s.
```

<!-- signal: parent_span, 51390.994-51797.431001 s, 62695 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 51390.994-51797.431001 s.
```

<!-- signal: span_id, 51390.994-51797.431001 s, 62695 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 51390.994-51797.431001 s.
```

<!-- signal: status_code, 51390.994-51797.431001 s, 62695 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 51390.994-51797.431001 s.
```

<!-- signal: trace_id, 51390.994-51797.431001 s, 62695 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 51390.994-51797.431001 s.
```

<!-- signal: type, 51390.994-51797.431001 s, 62695 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 51390.994-51797.431001 s.
```

```text
        Source: part 00041
```

<!-- signal: cmdb_id, 51797.432-53080.137001 s, 199466 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 51797.432-53080.137001 s.
```

<!-- signal: duration, 51797.432-53080.137001 s, 199466 values -->
![duration](../198/signal-845-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 51797.432-53080.137001 s.
```

<!-- signal: operation_name, 51797.432-53080.137001 s, 199466 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 51797.432-53080.137001 s.
```

<!-- signal: parent_span, 51797.432-53080.137001 s, 199466 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 51797.432-53080.137001 s.
```

<!-- signal: span_id, 51797.432-53080.137001 s, 199466 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 51797.432-53080.137001 s.
```

<!-- signal: status_code, 51797.432-53080.137001 s, 199466 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 51797.432-53080.137001 s.
```

<!-- signal: trace_id, 51797.432-53080.137001 s, 199466 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 51797.432-53080.137001 s.
```

<!-- signal: type, 51797.432-53080.137001 s, 199466 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 51797.432-53080.137001 s.
```

```text
        Source: part 00042
```

<!-- signal: cmdb_id, 53080.138-53080.145001 s, 8 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 53080.138-53080.145001 s.
```

<!-- signal: duration, 53080.138-53080.145001 s, 8 values -->
![duration](../198/signal-853-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 53080.138-53080.145001 s.
```

<!-- signal: operation_name, 53080.138-53080.145001 s, 8 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 53080.138-53080.145001 s.
```

<!-- signal: parent_span, 53080.138-53080.145001 s, 8 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 53080.138-53080.145001 s.
```

<!-- signal: span_id, 53080.138-53080.145001 s, 8 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 53080.138-53080.145001 s.
```

<!-- signal: status_code, 53080.138-53080.145001 s, 8 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 53080.138-53080.145001 s.
```

<!-- signal: trace_id, 53080.138-53080.145001 s, 8 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 53080.138-53080.145001 s.
```

<!-- signal: type, 53080.138-53080.145001 s, 8 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 53080.138-53080.145001 s.
```

```text
        Source: part 00043
```

<!-- signal: cmdb_id, 53080.146-53482.517001 s, 62670 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 53080.146-53482.517001 s.
```

<!-- signal: duration, 53080.146-53482.517001 s, 62670 values -->
![duration](../198/signal-861-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 53080.146-53482.517001 s.
```

<!-- signal: operation_name, 53080.146-53482.517001 s, 62670 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 53080.146-53482.517001 s.
```

<!-- signal: parent_span, 53080.146-53482.517001 s, 62670 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 53080.146-53482.517001 s.
```

<!-- signal: span_id, 53080.146-53482.517001 s, 62670 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 53080.146-53482.517001 s.
```

<!-- signal: status_code, 53080.146-53482.517001 s, 62670 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 53080.146-53482.517001 s.
```

<!-- signal: trace_id, 53080.146-53482.517001 s, 62670 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 53080.146-53482.517001 s.
```

<!-- signal: type, 53080.146-53482.517001 s, 62670 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 53080.146-53482.517001 s.
```

```text
        Source: part 00044
```

<!-- signal: cmdb_id, 53482.518-54779.353001 s, 199522 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 53482.518-54779.353001 s.
```

<!-- signal: duration, 53482.518-54779.353001 s, 199522 values -->
![duration](../198/signal-869-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 53482.518-54779.353001 s.
```

<!-- signal: operation_name, 53482.518-54779.353001 s, 199522 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 53482.518-54779.353001 s.
```

<!-- signal: parent_span, 53482.518-54779.353001 s, 199522 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 53482.518-54779.353001 s.
```

<!-- signal: span_id, 53482.518-54779.353001 s, 199522 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 53482.518-54779.353001 s.
```

<!-- signal: status_code, 53482.518-54779.353001 s, 199522 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 53482.518-54779.353001 s.
```

<!-- signal: trace_id, 53482.518-54779.353001 s, 199522 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 53482.518-54779.353001 s.
```

<!-- signal: type, 53482.518-54779.353001 s, 199522 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 53482.518-54779.353001 s.
```

```text
        Source: part 00045
```

<!-- signal: cmdb_id, 54779.359-54779.359001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 54779.359-54779.359001 s.
```

<!-- signal: duration, 54779.359-54779.359001 s, 1 values -->
![duration](../198/signal-877-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 54779.359-54779.359001 s.
```

<!-- signal: operation_name, 54779.359-54779.359001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 54779.359-54779.359001 s.
```

<!-- signal: parent_span, 54779.359-54779.359001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 54779.359-54779.359001 s.
```

<!-- signal: span_id, 54779.359-54779.359001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 54779.359-54779.359001 s.
```

<!-- signal: status_code, 54779.359-54779.359001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 54779.359-54779.359001 s.
```

<!-- signal: trace_id, 54779.359-54779.359001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 54779.359-54779.359001 s.
```

<!-- signal: type, 54779.359-54779.359001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 54779.359-54779.359001 s.
```

```text
        Source: part 00046
```

<!-- signal: cmdb_id, 54779.359-54780.202001 s, 82 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 54779.359-54780.202001 s.
```

<!-- signal: duration, 54779.359-54780.202001 s, 82 values -->
![duration](../198/signal-885-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 54779.359-54780.202001 s.
```

<!-- signal: operation_name, 54779.359-54780.202001 s, 82 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 54779.359-54780.202001 s.
```

<!-- signal: parent_span, 54779.359-54780.202001 s, 82 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 54779.359-54780.202001 s.
```

<!-- signal: span_id, 54779.359-54780.202001 s, 82 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 54779.359-54780.202001 s.
```

<!-- signal: status_code, 54779.359-54780.202001 s, 82 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 54779.359-54780.202001 s.
```

<!-- signal: trace_id, 54779.359-54780.202001 s, 82 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 54779.359-54780.202001 s.
```

<!-- signal: type, 54779.359-54780.202001 s, 82 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 54779.359-54780.202001 s.
```

```text
        Source: part 00047
```

<!-- signal: cmdb_id, 54780.202-55178.044001 s, 62539 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 54780.202-55178.044001 s.
```

<!-- signal: duration, 54780.202-55178.044001 s, 62539 values -->
![duration](../198/signal-893-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 54780.202-55178.044001 s.
```

<!-- signal: operation_name, 54780.202-55178.044001 s, 62539 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 54780.202-55178.044001 s.
```

<!-- signal: parent_span, 54780.202-55178.044001 s, 62539 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 54780.202-55178.044001 s.
```

<!-- signal: span_id, 54780.202-55178.044001 s, 62539 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 54780.202-55178.044001 s.
```

<!-- signal: status_code, 54780.202-55178.044001 s, 62539 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 54780.202-55178.044001 s.
```

<!-- signal: trace_id, 54780.202-55178.044001 s, 62539 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 54780.202-55178.044001 s.
```

<!-- signal: type, 54780.202-55178.044001 s, 62539 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 54780.202-55178.044001 s.
```

```text
        Source: part 00048
```

<!-- signal: cmdb_id, 55178.045-56452.313001 s, 199759 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 55178.045-56452.313001 s.
```

<!-- signal: duration, 55178.045-56452.313001 s, 199759 values -->
![duration](../198/signal-901-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 55178.045-56452.313001 s.
```

<!-- signal: operation_name, 55178.045-56452.313001 s, 199759 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 55178.045-56452.313001 s.
```

<!-- signal: parent_span, 55178.045-56452.313001 s, 199759 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 55178.045-56452.313001 s.
```

<!-- signal: span_id, 55178.045-56452.313001 s, 199759 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 55178.045-56452.313001 s.
```

<!-- signal: status_code, 55178.045-56452.313001 s, 199759 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 55178.045-56452.313001 s.
```

<!-- signal: trace_id, 55178.045-56452.313001 s, 199759 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 55178.045-56452.313001 s.
```

<!-- signal: type, 55178.045-56452.313001 s, 199759 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 55178.045-56452.313001 s.
```

```text
        Source: part 00049
```

<!-- signal: cmdb_id, 56452.315-57034.622001 s, 62385 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 56452.315-57034.622001 s.
```

<!-- signal: duration, 56452.315-57034.622001 s, 62385 values -->
![duration](../198/signal-909-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 56452.315-57034.622001 s.
```

<!-- signal: operation_name, 56452.315-57034.622001 s, 62385 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 56452.315-57034.622001 s.
```

<!-- signal: parent_span, 56452.315-57034.622001 s, 62385 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 56452.315-57034.622001 s.
```

<!-- signal: span_id, 56452.315-57034.622001 s, 62385 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 56452.315-57034.622001 s.
```

<!-- signal: status_code, 56452.315-57034.622001 s, 62385 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 56452.315-57034.622001 s.
```

<!-- signal: trace_id, 56452.315-57034.622001 s, 62385 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 56452.315-57034.622001 s.
```

<!-- signal: type, 56452.315-57034.622001 s, 62385 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 56452.315-57034.622001 s.
```

```text
        Source: part 00050
```

<!-- signal: cmdb_id, 57034.624-58262.276001 s, 199577 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 57034.624-58262.276001 s.
```

<!-- signal: duration, 57034.624-58262.276001 s, 199577 values -->
![duration](../198/signal-917-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 57034.624-58262.276001 s.
```

<!-- signal: operation_name, 57034.624-58262.276001 s, 199577 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 57034.624-58262.276001 s.
```

<!-- signal: parent_span, 57034.624-58262.276001 s, 199577 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 57034.624-58262.276001 s.
```

<!-- signal: span_id, 57034.624-58262.276001 s, 199577 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 57034.624-58262.276001 s.
```

<!-- signal: status_code, 57034.624-58262.276001 s, 199577 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 57034.624-58262.276001 s.
```

<!-- signal: trace_id, 57034.624-58262.276001 s, 199577 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 57034.624-58262.276001 s.
```

<!-- signal: type, 57034.624-58262.276001 s, 199577 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 57034.624-58262.276001 s.
```

```text
        Source: part 00051
```

<!-- signal: cmdb_id, 58262.281-58262.282001 s, 5 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 58262.281-58262.282001 s.
```

<!-- signal: duration, 58262.281-58262.282001 s, 5 values -->
![duration](../198/signal-925-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 58262.281-58262.282001 s.
```

<!-- signal: operation_name, 58262.281-58262.282001 s, 5 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 58262.281-58262.282001 s.
```

<!-- signal: parent_span, 58262.281-58262.282001 s, 5 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 58262.281-58262.282001 s.
```

<!-- signal: span_id, 58262.281-58262.282001 s, 5 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 58262.281-58262.282001 s.
```

<!-- signal: status_code, 58262.281-58262.282001 s, 5 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 58262.281-58262.282001 s.
```

<!-- signal: trace_id, 58262.281-58262.282001 s, 5 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 58262.281-58262.282001 s.
```

<!-- signal: type, 58262.281-58262.282001 s, 5 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 58262.281-58262.282001 s.
```

```text
        Source: part 00052
```

<!-- signal: cmdb_id, 58262.282-58646.214001 s, 62562 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 58262.282-58646.214001 s.
```

<!-- signal: duration, 58262.282-58646.214001 s, 62562 values -->
![duration](../198/signal-933-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 58262.282-58646.214001 s.
```

<!-- signal: operation_name, 58262.282-58646.214001 s, 62562 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 58262.282-58646.214001 s.
```

<!-- signal: parent_span, 58262.282-58646.214001 s, 62562 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 58262.282-58646.214001 s.
```

<!-- signal: span_id, 58262.282-58646.214001 s, 62562 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 58262.282-58646.214001 s.
```

<!-- signal: status_code, 58262.282-58646.214001 s, 62562 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 58262.282-58646.214001 s.
```

<!-- signal: trace_id, 58262.282-58646.214001 s, 62562 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 58262.282-58646.214001 s.
```

<!-- signal: type, 58262.282-58646.214001 s, 62562 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 58262.282-58646.214001 s.
```

```text
        Source: part 00053
```

<!-- signal: cmdb_id, 58646.215-59844.188001 s, 199591 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 58646.215-59844.188001 s.
```

<!-- signal: duration, 58646.215-59844.188001 s, 199591 values -->
![duration](../198/signal-941-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 58646.215-59844.188001 s.
```

<!-- signal: operation_name, 58646.215-59844.188001 s, 199591 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 58646.215-59844.188001 s.
```

<!-- signal: parent_span, 58646.215-59844.188001 s, 199591 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 58646.215-59844.188001 s.
```

<!-- signal: span_id, 58646.215-59844.188001 s, 199591 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 58646.215-59844.188001 s.
```

<!-- signal: status_code, 58646.215-59844.188001 s, 199591 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 58646.215-59844.188001 s.
```

<!-- signal: trace_id, 58646.215-59844.188001 s, 199591 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 58646.215-59844.188001 s.
```

<!-- signal: type, 58646.215-59844.188001 s, 199591 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 58646.215-59844.188001 s.
```

```text
        Source: part 00054
```

<!-- signal: cmdb_id, 59844.189-59844.191001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 59844.189-59844.191001 s.
```

<!-- signal: duration, 59844.189-59844.191001 s, 3 values -->
![duration](../198/signal-949-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 59844.189-59844.191001 s.
```

<!-- signal: operation_name, 59844.189-59844.191001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 59844.189-59844.191001 s.
```

<!-- signal: parent_span, 59844.189-59844.191001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 59844.189-59844.191001 s.
```

<!-- signal: span_id, 59844.189-59844.191001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 59844.189-59844.191001 s.
```

<!-- signal: status_code, 59844.189-59844.191001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 59844.189-59844.191001 s.
```

<!-- signal: trace_id, 59844.189-59844.191001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 59844.189-59844.191001 s.
```

<!-- signal: type, 59844.189-59844.191001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 59844.189-59844.191001 s.
```

```text
        Source: part 00055
```

<!-- signal: cmdb_id, 59844.192-60221.967001 s, 62550 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 59844.192-60221.967001 s.
```

<!-- signal: duration, 59844.192-60221.967001 s, 62550 values -->
![duration](../198/signal-957-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 59844.192-60221.967001 s.
```

<!-- signal: operation_name, 59844.192-60221.967001 s, 62550 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 59844.192-60221.967001 s.
```

<!-- signal: parent_span, 59844.192-60221.967001 s, 62550 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 59844.192-60221.967001 s.
```

<!-- signal: span_id, 59844.192-60221.967001 s, 62550 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 59844.192-60221.967001 s.
```

<!-- signal: status_code, 59844.192-60221.967001 s, 62550 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 59844.192-60221.967001 s.
```

<!-- signal: trace_id, 59844.192-60221.967001 s, 62550 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 59844.192-60221.967001 s.
```

<!-- signal: type, 59844.192-60221.967001 s, 62550 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 59844.192-60221.967001 s.
```

```text
        Source: part 00056
```

<!-- signal: cmdb_id, 60221.967-61395.880001 s, 199606 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 60221.967-61395.880001 s.
```

<!-- signal: duration, 60221.967-61395.880001 s, 199606 values -->
![duration](../198/signal-965-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 60221.967-61395.880001 s.
```

<!-- signal: operation_name, 60221.967-61395.880001 s, 199606 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 60221.967-61395.880001 s.
```

<!-- signal: parent_span, 60221.967-61395.880001 s, 199606 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 60221.967-61395.880001 s.
```

<!-- signal: span_id, 60221.967-61395.880001 s, 199606 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 60221.967-61395.880001 s.
```

<!-- signal: status_code, 60221.967-61395.880001 s, 199606 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 60221.967-61395.880001 s.
```

<!-- signal: trace_id, 60221.967-61395.880001 s, 199606 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 60221.967-61395.880001 s.
```

<!-- signal: type, 60221.967-61395.880001 s, 199606 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 60221.967-61395.880001 s.
```

```text
        Source: part 00057
```

<!-- signal: cmdb_id, 61395.881-61395.881001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 61395.881-61395.881001 s.
```

<!-- signal: duration, 61395.881-61395.881001 s, 1 values -->
![duration](../198/signal-973-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 61395.881-61395.881001 s.
```

<!-- signal: operation_name, 61395.881-61395.881001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 61395.881-61395.881001 s.
```

<!-- signal: parent_span, 61395.881-61395.881001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 61395.881-61395.881001 s.
```

<!-- signal: span_id, 61395.881-61395.881001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 61395.881-61395.881001 s.
```

<!-- signal: status_code, 61395.881-61395.881001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 61395.881-61395.881001 s.
```

<!-- signal: trace_id, 61395.881-61395.881001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 61395.881-61395.881001 s.
```

<!-- signal: type, 61395.881-61395.881001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 61395.881-61395.881001 s.
```

```text
        Source: part 00058
```

<!-- signal: cmdb_id, 61395.881-61745.677001 s, 62537 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 61395.881-61745.677001 s.
```

<!-- signal: duration, 61395.881-61745.677001 s, 62537 values -->
![duration](../198/signal-981-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 61395.881-61745.677001 s.
```

<!-- signal: operation_name, 61395.881-61745.677001 s, 62537 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 61395.881-61745.677001 s.
```

<!-- signal: parent_span, 61395.881-61745.677001 s, 62537 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 61395.881-61745.677001 s.
```

<!-- signal: span_id, 61395.881-61745.677001 s, 62537 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 61395.881-61745.677001 s.
```

<!-- signal: status_code, 61395.881-61745.677001 s, 62537 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 61395.881-61745.677001 s.
```

<!-- signal: trace_id, 61395.881-61745.677001 s, 62537 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 61395.881-61745.677001 s.
```

<!-- signal: type, 61395.881-61745.677001 s, 62537 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 61395.881-61745.677001 s.
```

```text
        Source: part 00059
```

<!-- signal: cmdb_id, 61745.677-62851.268001 s, 199602 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 61745.677-62851.268001 s.
```

<!-- signal: duration, 61745.677-62851.268001 s, 199602 values -->
![duration](../198/signal-989-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 61745.677-62851.268001 s.
```

<!-- signal: operation_name, 61745.677-62851.268001 s, 199602 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 61745.677-62851.268001 s.
```

<!-- signal: parent_span, 61745.677-62851.268001 s, 199602 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 61745.677-62851.268001 s.
```

<!-- signal: span_id, 61745.677-62851.268001 s, 199602 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 61745.677-62851.268001 s.
```

<!-- signal: status_code, 61745.677-62851.268001 s, 199602 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 61745.677-62851.268001 s.
```

<!-- signal: trace_id, 61745.677-62851.268001 s, 199602 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 61745.677-62851.268001 s.
```

<!-- signal: type, 61745.677-62851.268001 s, 199602 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 61745.677-62851.268001 s.
```

```text
        Source: part 00060
```

<!-- signal: cmdb_id, 62851.268-63194.953001 s, 62542 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 62851.268-63194.953001 s.
```

<!-- signal: duration, 62851.268-63194.953001 s, 62542 values -->
![duration](../198/signal-997-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 62851.268-63194.953001 s.
```

<!-- signal: operation_name, 62851.268-63194.953001 s, 62542 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 62851.268-63194.953001 s.
```

<!-- signal: parent_span, 62851.268-63194.953001 s, 62542 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 62851.268-63194.953001 s.
```

<!-- signal: span_id, 62851.268-63194.953001 s, 62542 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 62851.268-63194.953001 s.
```

<!-- signal: status_code, 62851.268-63194.953001 s, 62542 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 62851.268-63194.953001 s.
```

<!-- signal: trace_id, 62851.268-63194.953001 s, 62542 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 62851.268-63194.953001 s.
```

<!-- signal: type, 62851.268-63194.953001 s, 62542 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 62851.268-63194.953001 s.
```

```text
        Source: part 00061
```

<!-- signal: cmdb_id, 63194.954-64285.827001 s, 199585 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 63194.954-64285.827001 s.
```

<!-- signal: duration, 63194.954-64285.827001 s, 199585 values -->
![duration](../198/signal-1005-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 63194.954-64285.827001 s.
```

<!-- signal: operation_name, 63194.954-64285.827001 s, 199585 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 63194.954-64285.827001 s.
```

<!-- signal: parent_span, 63194.954-64285.827001 s, 199585 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 63194.954-64285.827001 s.
```

<!-- signal: span_id, 63194.954-64285.827001 s, 199585 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 63194.954-64285.827001 s.
```

<!-- signal: status_code, 63194.954-64285.827001 s, 199585 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 63194.954-64285.827001 s.
```

<!-- signal: trace_id, 63194.954-64285.827001 s, 199585 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 63194.954-64285.827001 s.
```

<!-- signal: type, 63194.954-64285.827001 s, 199585 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 63194.954-64285.827001 s.
```

```text
        Source: part 00062
```

<!-- signal: cmdb_id, 64285.833-64285.834001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 64285.833-64285.834001 s.
```

<!-- signal: duration, 64285.833-64285.834001 s, 3 values -->
![duration](../198/signal-1013-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 64285.833-64285.834001 s.
```

<!-- signal: operation_name, 64285.833-64285.834001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 64285.833-64285.834001 s.
```

<!-- signal: parent_span, 64285.833-64285.834001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 64285.833-64285.834001 s.
```

<!-- signal: span_id, 64285.833-64285.834001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 64285.833-64285.834001 s.
```

<!-- signal: status_code, 64285.833-64285.834001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 64285.833-64285.834001 s.
```

<!-- signal: trace_id, 64285.833-64285.834001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 64285.833-64285.834001 s.
```

<!-- signal: type, 64285.833-64285.834001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 64285.833-64285.834001 s.
```

```text
        Source: part 00063
```

<!-- signal: cmdb_id, 64285.835-64619.865001 s, 62556 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 64285.835-64619.865001 s.
```

<!-- signal: duration, 64285.835-64619.865001 s, 62556 values -->
![duration](../198/signal-1021-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 64285.835-64619.865001 s.
```

<!-- signal: operation_name, 64285.835-64619.865001 s, 62556 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 64285.835-64619.865001 s.
```

<!-- signal: parent_span, 64285.835-64619.865001 s, 62556 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 64285.835-64619.865001 s.
```

<!-- signal: span_id, 64285.835-64619.865001 s, 62556 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 64285.835-64619.865001 s.
```

<!-- signal: status_code, 64285.835-64619.865001 s, 62556 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 64285.835-64619.865001 s.
```

<!-- signal: trace_id, 64285.835-64619.865001 s, 62556 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 64285.835-64619.865001 s.
```

<!-- signal: type, 64285.835-64619.865001 s, 62556 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 64285.835-64619.865001 s.
```

```text
        Source: part 00064
```

<!-- signal: cmdb_id, 64619.866-65684.029001 s, 199581 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 64619.866-65684.029001 s.
```

<!-- signal: duration, 64619.866-65684.029001 s, 199581 values -->
![duration](../198/signal-1029-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 64619.866-65684.029001 s.
```

<!-- signal: operation_name, 64619.866-65684.029001 s, 199581 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 64619.866-65684.029001 s.
```

<!-- signal: parent_span, 64619.866-65684.029001 s, 199581 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 64619.866-65684.029001 s.
```

<!-- signal: span_id, 64619.866-65684.029001 s, 199581 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 64619.866-65684.029001 s.
```

<!-- signal: status_code, 64619.866-65684.029001 s, 199581 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 64619.866-65684.029001 s.
```

<!-- signal: trace_id, 64619.866-65684.029001 s, 199581 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 64619.866-65684.029001 s.
```

<!-- signal: type, 64619.866-65684.029001 s, 199581 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 64619.866-65684.029001 s.
```

```text
        Source: part 00065
```

<!-- signal: cmdb_id, 65684.03-66008.872001 s, 62563 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 65684.03-66008.872001 s.
```

<!-- signal: duration, 65684.03-66008.872001 s, 62563 values -->
![duration](../198/signal-1037-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 65684.03-66008.872001 s.
```

<!-- signal: operation_name, 65684.03-66008.872001 s, 62563 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 65684.03-66008.872001 s.
```

<!-- signal: parent_span, 65684.03-66008.872001 s, 62563 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 65684.03-66008.872001 s.
```

<!-- signal: span_id, 65684.03-66008.872001 s, 62563 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 65684.03-66008.872001 s.
```

<!-- signal: status_code, 65684.03-66008.872001 s, 62563 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 65684.03-66008.872001 s.
```

<!-- signal: trace_id, 65684.03-66008.872001 s, 62563 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 65684.03-66008.872001 s.
```

<!-- signal: type, 65684.03-66008.872001 s, 62563 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 65684.03-66008.872001 s.
```

```text
        Source: part 00066
```

<!-- signal: cmdb_id, 66008.872-67051.315001 s, 199593 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 66008.872-67051.315001 s.
```

<!-- signal: duration, 66008.872-67051.315001 s, 199593 values -->
![duration](../198/signal-1045-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 66008.872-67051.315001 s.
```

<!-- signal: operation_name, 66008.872-67051.315001 s, 199593 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 66008.872-67051.315001 s.
```

<!-- signal: parent_span, 66008.872-67051.315001 s, 199593 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 66008.872-67051.315001 s.
```

<!-- signal: span_id, 66008.872-67051.315001 s, 199593 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 66008.872-67051.315001 s.
```

<!-- signal: status_code, 66008.872-67051.315001 s, 199593 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 66008.872-67051.315001 s.
```

<!-- signal: trace_id, 66008.872-67051.315001 s, 199593 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 66008.872-67051.315001 s.
```

<!-- signal: type, 66008.872-67051.315001 s, 199593 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 66008.872-67051.315001 s.
```

```text
        Source: part 00067
```

<!-- signal: cmdb_id, 67051.317-67378.606001 s, 62551 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 67051.317-67378.606001 s.
```

<!-- signal: duration, 67051.317-67378.606001 s, 62551 values -->
![duration](../198/signal-1053-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 67051.317-67378.606001 s.
```

<!-- signal: operation_name, 67051.317-67378.606001 s, 62551 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 67051.317-67378.606001 s.
```

<!-- signal: parent_span, 67051.317-67378.606001 s, 62551 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 67051.317-67378.606001 s.
```

<!-- signal: span_id, 67051.317-67378.606001 s, 62551 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 67051.317-67378.606001 s.
```

<!-- signal: status_code, 67051.317-67378.606001 s, 62551 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 67051.317-67378.606001 s.
```

<!-- signal: trace_id, 67051.317-67378.606001 s, 62551 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 67051.317-67378.606001 s.
```

<!-- signal: type, 67051.317-67378.606001 s, 62551 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 67051.317-67378.606001 s.
```

```text
        Source: part 00068
```

<!-- signal: cmdb_id, 67378.607-68402.739001 s, 199596 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 67378.607-68402.739001 s.
```

<!-- signal: duration, 67378.607-68402.739001 s, 199596 values -->
![duration](../198/signal-1061-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 67378.607-68402.739001 s.
```

<!-- signal: operation_name, 67378.607-68402.739001 s, 199596 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 67378.607-68402.739001 s.
```

<!-- signal: parent_span, 67378.607-68402.739001 s, 199596 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 67378.607-68402.739001 s.
```

<!-- signal: span_id, 67378.607-68402.739001 s, 199596 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 67378.607-68402.739001 s.
```

<!-- signal: status_code, 67378.607-68402.739001 s, 199596 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 67378.607-68402.739001 s.
```

<!-- signal: trace_id, 67378.607-68402.739001 s, 199596 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 67378.607-68402.739001 s.
```

<!-- signal: type, 67378.607-68402.739001 s, 199596 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 67378.607-68402.739001 s.
```

```text
        Source: part 00069
```

<!-- signal: cmdb_id, 68402.74-68402.759001 s, 7 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 68402.74-68402.759001 s.
```

<!-- signal: duration, 68402.74-68402.759001 s, 7 values -->
![duration](../198/signal-1069-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 68402.74-68402.759001 s.
```

<!-- signal: operation_name, 68402.74-68402.759001 s, 7 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 68402.74-68402.759001 s.
```

<!-- signal: parent_span, 68402.74-68402.759001 s, 7 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 68402.74-68402.759001 s.
```

<!-- signal: span_id, 68402.74-68402.759001 s, 7 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 68402.74-68402.759001 s.
```

<!-- signal: status_code, 68402.74-68402.759001 s, 7 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 68402.74-68402.759001 s.
```

<!-- signal: trace_id, 68402.74-68402.759001 s, 7 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 68402.74-68402.759001 s.
```

<!-- signal: type, 68402.74-68402.759001 s, 7 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 68402.74-68402.759001 s.
```

```text
        Source: part 00070
```

<!-- signal: cmdb_id, 68402.765-68712.416001 s, 62541 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 68402.765-68712.416001 s.
```

<!-- signal: duration, 68402.765-68712.416001 s, 62541 values -->
![duration](../198/signal-1077-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 68402.765-68712.416001 s.
```

<!-- signal: operation_name, 68402.765-68712.416001 s, 62541 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 68402.765-68712.416001 s.
```

<!-- signal: parent_span, 68402.765-68712.416001 s, 62541 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 68402.765-68712.416001 s.
```

<!-- signal: span_id, 68402.765-68712.416001 s, 62541 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 68402.765-68712.416001 s.
```

<!-- signal: status_code, 68402.765-68712.416001 s, 62541 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 68402.765-68712.416001 s.
```

<!-- signal: trace_id, 68402.765-68712.416001 s, 62541 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 68402.765-68712.416001 s.
```

<!-- signal: type, 68402.765-68712.416001 s, 62541 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 68402.765-68712.416001 s.
```

```text
        Source: part 00071
```

<!-- signal: cmdb_id, 68712.416-69717.557001 s, 199588 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 68712.416-69717.557001 s.
```

<!-- signal: duration, 68712.416-69717.557001 s, 199588 values -->
![duration](../198/signal-1085-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 68712.416-69717.557001 s.
```

<!-- signal: operation_name, 68712.416-69717.557001 s, 199588 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 68712.416-69717.557001 s.
```

<!-- signal: parent_span, 68712.416-69717.557001 s, 199588 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 68712.416-69717.557001 s.
```

<!-- signal: span_id, 68712.416-69717.557001 s, 199588 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 68712.416-69717.557001 s.
```

<!-- signal: status_code, 68712.416-69717.557001 s, 199588 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 68712.416-69717.557001 s.
```

<!-- signal: trace_id, 68712.416-69717.557001 s, 199588 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 68712.416-69717.557001 s.
```

<!-- signal: type, 68712.416-69717.557001 s, 199588 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 68712.416-69717.557001 s.
```

```text
        Source: part 00072
```

<!-- signal: cmdb_id, 69717.562-70038.984001 s, 62556 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 69717.562-70038.984001 s.
```

<!-- signal: duration, 69717.562-70038.984001 s, 62556 values -->
![duration](../198/signal-1093-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 69717.562-70038.984001 s.
```

<!-- signal: operation_name, 69717.562-70038.984001 s, 62556 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 69717.562-70038.984001 s.
```

<!-- signal: parent_span, 69717.562-70038.984001 s, 62556 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 69717.562-70038.984001 s.
```

<!-- signal: span_id, 69717.562-70038.984001 s, 62556 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 69717.562-70038.984001 s.
```

<!-- signal: status_code, 69717.562-70038.984001 s, 62556 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 69717.562-70038.984001 s.
```

<!-- signal: trace_id, 69717.562-70038.984001 s, 62556 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 69717.562-70038.984001 s.
```

<!-- signal: type, 69717.562-70038.984001 s, 62556 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 69717.562-70038.984001 s.
```

```text
        Source: part 00073
```

<!-- signal: cmdb_id, 70038.99-71092.192001 s, 199610 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 70038.99-71092.192001 s.
```

<!-- signal: duration, 70038.99-71092.192001 s, 199610 values -->
![duration](../198/signal-1101-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 70038.99-71092.192001 s.
```

<!-- signal: operation_name, 70038.99-71092.192001 s, 199610 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 70038.99-71092.192001 s.
```

<!-- signal: parent_span, 70038.99-71092.192001 s, 199610 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 70038.99-71092.192001 s.
```

<!-- signal: span_id, 70038.99-71092.192001 s, 199610 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 70038.99-71092.192001 s.
```

<!-- signal: status_code, 70038.99-71092.192001 s, 199610 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 70038.99-71092.192001 s.
```

<!-- signal: trace_id, 70038.99-71092.192001 s, 199610 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 70038.99-71092.192001 s.
```

<!-- signal: type, 70038.99-71092.192001 s, 199610 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 70038.99-71092.192001 s.
```

```text
        Source: part 00074
```

<!-- signal: cmdb_id, 71092.193-71417.558001 s, 62534 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 71092.193-71417.558001 s.
```

<!-- signal: duration, 71092.193-71417.558001 s, 62534 values -->
![duration](../198/signal-1109-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 71092.193-71417.558001 s.
```

<!-- signal: operation_name, 71092.193-71417.558001 s, 62534 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 71092.193-71417.558001 s.
```

<!-- signal: parent_span, 71092.193-71417.558001 s, 62534 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 71092.193-71417.558001 s.
```

<!-- signal: span_id, 71092.193-71417.558001 s, 62534 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 71092.193-71417.558001 s.
```

<!-- signal: status_code, 71092.193-71417.558001 s, 62534 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 71092.193-71417.558001 s.
```

<!-- signal: trace_id, 71092.193-71417.558001 s, 62534 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 71092.193-71417.558001 s.
```

<!-- signal: type, 71092.193-71417.558001 s, 62534 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 71092.193-71417.558001 s.
```

```text
        Source: part 00075
```

<!-- signal: cmdb_id, 71417.558-72621.991001 s, 199202 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 71417.558-72621.991001 s.
```

<!-- signal: duration, 71417.558-72621.991001 s, 199202 values -->
![duration](../198/signal-1117-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 71417.558-72621.991001 s.
```

<!-- signal: operation_name, 71417.558-72621.991001 s, 199202 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 71417.558-72621.991001 s.
```

<!-- signal: parent_span, 71417.558-72621.991001 s, 199202 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 71417.558-72621.991001 s.
```

<!-- signal: span_id, 71417.558-72621.991001 s, 199202 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 71417.558-72621.991001 s.
```

<!-- signal: status_code, 71417.558-72621.991001 s, 199202 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 71417.558-72621.991001 s.
```

<!-- signal: trace_id, 71417.558-72621.991001 s, 199202 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 71417.558-72621.991001 s.
```

<!-- signal: type, 71417.558-72621.991001 s, 199202 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 71417.558-72621.991001 s.
```

```text
        Source: part 00076
```

<!-- signal: cmdb_id, 72621.998-72978.551001 s, 62942 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 72621.998-72978.551001 s.
```

<!-- signal: duration, 72621.998-72978.551001 s, 62942 values -->
![duration](../198/signal-1125-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 72621.998-72978.551001 s.
```

<!-- signal: operation_name, 72621.998-72978.551001 s, 62942 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 72621.998-72978.551001 s.
```

<!-- signal: parent_span, 72621.998-72978.551001 s, 62942 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 72621.998-72978.551001 s.
```

<!-- signal: span_id, 72621.998-72978.551001 s, 62942 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 72621.998-72978.551001 s.
```

<!-- signal: status_code, 72621.998-72978.551001 s, 62942 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 72621.998-72978.551001 s.
```

<!-- signal: trace_id, 72621.998-72978.551001 s, 62942 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 72621.998-72978.551001 s.
```

<!-- signal: type, 72621.998-72978.551001 s, 62942 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 72621.998-72978.551001 s.
```

```text
        Source: part 00077
```

<!-- signal: cmdb_id, 72978.551-74123.578001 s, 199103 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 72978.551-74123.578001 s.
```

<!-- signal: duration, 72978.551-74123.578001 s, 199103 values -->
![duration](../198/signal-1133-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 72978.551-74123.578001 s.
```

<!-- signal: operation_name, 72978.551-74123.578001 s, 199103 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 72978.551-74123.578001 s.
```

<!-- signal: parent_span, 72978.551-74123.578001 s, 199103 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 72978.551-74123.578001 s.
```

<!-- signal: span_id, 72978.551-74123.578001 s, 199103 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 72978.551-74123.578001 s.
```

<!-- signal: status_code, 72978.551-74123.578001 s, 199103 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 72978.551-74123.578001 s.
```

<!-- signal: trace_id, 72978.551-74123.578001 s, 199103 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 72978.551-74123.578001 s.
```

<!-- signal: type, 72978.551-74123.578001 s, 199103 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 72978.551-74123.578001 s.
```

```text
        Source: part 00078
```

<!-- signal: cmdb_id, 74123.578-74123.578001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 74123.578-74123.578001 s.
```

<!-- signal: duration, 74123.578-74123.578001 s, 1 values -->
![duration](../198/signal-1141-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 74123.578-74123.578001 s.
```

<!-- signal: operation_name, 74123.578-74123.578001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 74123.578-74123.578001 s.
```

<!-- signal: parent_span, 74123.578-74123.578001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 74123.578-74123.578001 s.
```

<!-- signal: span_id, 74123.578-74123.578001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 74123.578-74123.578001 s.
```

<!-- signal: status_code, 74123.578-74123.578001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 74123.578-74123.578001 s.
```

<!-- signal: trace_id, 74123.578-74123.578001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 74123.578-74123.578001 s.
```

<!-- signal: type, 74123.578-74123.578001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 74123.578-74123.578001 s.
```

```text
        Source: part 00079
```

<!-- signal: cmdb_id, 74123.583-74123.584001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 74123.583-74123.584001 s.
```

<!-- signal: duration, 74123.583-74123.584001 s, 2 values -->
![duration](../198/signal-1149-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 74123.583-74123.584001 s.
```

<!-- signal: operation_name, 74123.583-74123.584001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 74123.583-74123.584001 s.
```

<!-- signal: parent_span, 74123.583-74123.584001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 74123.583-74123.584001 s.
```

<!-- signal: span_id, 74123.583-74123.584001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 74123.583-74123.584001 s.
```

<!-- signal: status_code, 74123.583-74123.584001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 74123.583-74123.584001 s.
```

<!-- signal: trace_id, 74123.583-74123.584001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 74123.583-74123.584001 s.
```

<!-- signal: type, 74123.583-74123.584001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 74123.583-74123.584001 s.
```

```text
        Source: part 00080
```

<!-- signal: cmdb_id, 74123.689-74521.879001 s, 63038 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 74123.689-74521.879001 s.
```

<!-- signal: duration, 74123.689-74521.879001 s, 63038 values -->
![duration](../198/signal-1157-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 74123.689-74521.879001 s.
```

<!-- signal: operation_name, 74123.689-74521.879001 s, 63038 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 74123.689-74521.879001 s.
```

<!-- signal: parent_span, 74123.689-74521.879001 s, 63038 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 74123.689-74521.879001 s.
```

<!-- signal: span_id, 74123.689-74521.879001 s, 63038 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 74123.689-74521.879001 s.
```

<!-- signal: status_code, 74123.689-74521.879001 s, 63038 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 74123.689-74521.879001 s.
```

<!-- signal: trace_id, 74123.689-74521.879001 s, 63038 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 74123.689-74521.879001 s.
```

<!-- signal: type, 74123.689-74521.879001 s, 63038 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 74123.689-74521.879001 s.
```

```text
        Source: part 00081
```

<!-- signal: cmdb_id, 74521.879-75842.316001 s, 199082 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 74521.879-75842.316001 s.
```

<!-- signal: duration, 74521.879-75842.316001 s, 199082 values -->
![duration](../198/signal-1165-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 74521.879-75842.316001 s.
```

<!-- signal: operation_name, 74521.879-75842.316001 s, 199082 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 74521.879-75842.316001 s.
```

<!-- signal: parent_span, 74521.879-75842.316001 s, 199082 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 74521.879-75842.316001 s.
```

<!-- signal: span_id, 74521.879-75842.316001 s, 199082 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 74521.879-75842.316001 s.
```

<!-- signal: status_code, 74521.879-75842.316001 s, 199082 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 74521.879-75842.316001 s.
```

<!-- signal: trace_id, 74521.879-75842.316001 s, 199082 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 74521.879-75842.316001 s.
```

<!-- signal: type, 74521.879-75842.316001 s, 199082 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 74521.879-75842.316001 s.
```

```text
        Source: part 00082
```

<!-- signal: cmdb_id, 75842.317-76306.946001 s, 63062 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 75842.317-76306.946001 s.
```

<!-- signal: duration, 75842.317-76306.946001 s, 63062 values -->
![duration](../198/signal-1173-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 75842.317-76306.946001 s.
```

<!-- signal: operation_name, 75842.317-76306.946001 s, 63062 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 75842.317-76306.946001 s.
```

<!-- signal: parent_span, 75842.317-76306.946001 s, 63062 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 75842.317-76306.946001 s.
```

<!-- signal: span_id, 75842.317-76306.946001 s, 63062 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 75842.317-76306.946001 s.
```

<!-- signal: status_code, 75842.317-76306.946001 s, 63062 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 75842.317-76306.946001 s.
```

<!-- signal: trace_id, 75842.317-76306.946001 s, 63062 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 75842.317-76306.946001 s.
```

<!-- signal: type, 75842.317-76306.946001 s, 63062 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 75842.317-76306.946001 s.
```

```text
        Source: part 00083
```

<!-- signal: cmdb_id, 76306.946-78174.136001 s, 199028 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 76306.946-78174.136001 s.
```

<!-- signal: duration, 76306.946-78174.136001 s, 199028 values -->
![duration](../198/signal-1181-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 76306.946-78174.136001 s.
```

<!-- signal: operation_name, 76306.946-78174.136001 s, 199028 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 76306.946-78174.136001 s.
```

<!-- signal: parent_span, 76306.946-78174.136001 s, 199028 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 76306.946-78174.136001 s.
```

<!-- signal: span_id, 76306.946-78174.136001 s, 199028 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 76306.946-78174.136001 s.
```

<!-- signal: status_code, 76306.946-78174.136001 s, 199028 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 76306.946-78174.136001 s.
```

<!-- signal: trace_id, 76306.946-78174.136001 s, 199028 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 76306.946-78174.136001 s.
```

<!-- signal: type, 76306.946-78174.136001 s, 199028 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 76306.946-78174.136001 s.
```

```text
        Source: part 00084
```

<!-- signal: cmdb_id, 78174.137-78174.141001 s, 8 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 78174.137-78174.141001 s.
```

<!-- signal: duration, 78174.137-78174.141001 s, 8 values -->
![duration](../198/signal-1189-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 78174.137-78174.141001 s.
```

<!-- signal: operation_name, 78174.137-78174.141001 s, 8 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 78174.137-78174.141001 s.
```

<!-- signal: parent_span, 78174.137-78174.141001 s, 8 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 78174.137-78174.141001 s.
```

<!-- signal: span_id, 78174.137-78174.141001 s, 8 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 78174.137-78174.141001 s.
```

<!-- signal: status_code, 78174.137-78174.141001 s, 8 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 78174.137-78174.141001 s.
```

<!-- signal: trace_id, 78174.137-78174.141001 s, 8 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 78174.137-78174.141001 s.
```

<!-- signal: type, 78174.137-78174.141001 s, 8 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 78174.137-78174.141001 s.
```

```text
        Source: part 00085
```

<!-- signal: cmdb_id, 78174.142-79141.034001 s, 63108 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 78174.142-79141.034001 s.
```

<!-- signal: duration, 78174.142-79141.034001 s, 63108 values -->
![duration](../198/signal-1197-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 78174.142-79141.034001 s.
```

<!-- signal: operation_name, 78174.142-79141.034001 s, 63108 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 78174.142-79141.034001 s.
```

<!-- signal: parent_span, 78174.142-79141.034001 s, 63108 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 78174.142-79141.034001 s.
```

<!-- signal: span_id, 78174.142-79141.034001 s, 63108 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 78174.142-79141.034001 s.
```

<!-- signal: status_code, 78174.142-79141.034001 s, 63108 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 78174.142-79141.034001 s.
```

<!-- signal: trace_id, 78174.142-79141.034001 s, 63108 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 78174.142-79141.034001 s.
```

<!-- signal: type, 78174.142-79141.034001 s, 63108 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 78174.142-79141.034001 s.
```

```text
        Source: part 00086
```

<!-- signal: cmdb_id, 79141.04-82991.154001 s, 199150 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 79141.04-82991.154001 s.
```

<!-- signal: duration, 79141.04-82991.154001 s, 199150 values -->
![duration](../198/signal-1205-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 79141.04-82991.154001 s.
```

<!-- signal: operation_name, 79141.04-82991.154001 s, 199150 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 79141.04-82991.154001 s.
```

<!-- signal: parent_span, 79141.04-82991.154001 s, 199150 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 79141.04-82991.154001 s.
```

<!-- signal: span_id, 79141.04-82991.154001 s, 199150 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 79141.04-82991.154001 s.
```

<!-- signal: status_code, 79141.04-82991.154001 s, 199150 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 79141.04-82991.154001 s.
```

<!-- signal: trace_id, 79141.04-82991.154001 s, 199150 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 79141.04-82991.154001 s.
```

<!-- signal: type, 79141.04-82991.154001 s, 199150 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 79141.04-82991.154001 s.
```

```text
        Source: part 00087
```

<!-- signal: cmdb_id, 82991.155-82991.159001 s, 5 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 82991.155-82991.159001 s.
```

<!-- signal: duration, 82991.155-82991.159001 s, 5 values -->
![duration](../198/signal-1213-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 82991.155-82991.159001 s.
```

<!-- signal: operation_name, 82991.155-82991.159001 s, 5 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 82991.155-82991.159001 s.
```

<!-- signal: parent_span, 82991.155-82991.159001 s, 5 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 82991.155-82991.159001 s.
```

<!-- signal: span_id, 82991.155-82991.159001 s, 5 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 82991.155-82991.159001 s.
```

<!-- signal: status_code, 82991.155-82991.159001 s, 5 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 82991.155-82991.159001 s.
```

<!-- signal: trace_id, 82991.155-82991.159001 s, 5 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 82991.155-82991.159001 s.
```

<!-- signal: type, 82991.155-82991.159001 s, 5 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 82991.155-82991.159001 s.
```

```text
        Source: part 00088
```

<!-- signal: cmdb_id, 82991.16-84213.058001 s, 62989 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 82991.16-84213.058001 s.
```

<!-- signal: duration, 82991.16-84213.058001 s, 62989 values -->
![duration](../198/signal-1221-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 82991.16-84213.058001 s.
```

<!-- signal: operation_name, 82991.16-84213.058001 s, 62989 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 82991.16-84213.058001 s.
```

<!-- signal: parent_span, 82991.16-84213.058001 s, 62989 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 82991.16-84213.058001 s.
```

<!-- signal: span_id, 82991.16-84213.058001 s, 62989 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 82991.16-84213.058001 s.
```

<!-- signal: status_code, 82991.16-84213.058001 s, 62989 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 82991.16-84213.058001 s.
```

<!-- signal: trace_id, 82991.16-84213.058001 s, 62989 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 82991.16-84213.058001 s.
```

<!-- signal: type, 82991.16-84213.058001 s, 62989 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 82991.16-84213.058001 s.
```

```text
        Source: part 00089
```

<!-- signal: cmdb_id, 84213.059-86399.205001 s, 114569 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 84213.059-86399.205001 s.
```

<!-- signal: duration, 84213.059-86399.205001 s, 114569 values -->
![duration](../198/signal-1229-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 84213.059-86399.205001 s.
```

<!-- signal: operation_name, 84213.059-86399.205001 s, 114569 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 84213.059-86399.205001 s.
```

<!-- signal: parent_span, 84213.059-86399.205001 s, 114569 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 84213.059-86399.205001 s.
```

<!-- signal: span_id, 84213.059-86399.205001 s, 114569 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 84213.059-86399.205001 s.
```

<!-- signal: status_code, 84213.059-86399.205001 s, 114569 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 84213.059-86399.205001 s.
```

<!-- signal: trace_id, 84213.059-86399.205001 s, 114569 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 84213.059-86399.205001 s.
```

<!-- signal: type, 84213.059-86399.205001 s, 114569 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 84213.059-86399.205001 s.
```

```text
On March 21, 2022, between 20:00 and 20:30, the cloud service system cloudbed-1 experienced a failure. The exact time of the root cause occurrence is unknown, complicating the diagnosis process. Please identify the root cause occurrence datetime.
```

## Target

```text
{"1":{"root cause occurrence datetime":"2022-03-21 20:26:07"}}
```
