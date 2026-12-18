# microsoft/openrca@1.0.0 · Task 163 · AnswerTask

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
  incident_window (Thirty-minute incident interval stated in the source question.) (84600-86400 s)
  Source: logs
    Source: log_proxy.csv
      Source: cmdb_id=adservice-0, log_name=log_adservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 4-73466.000001 s, 105669 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 4-73466.000001 s.
```

<!-- signal: value, 4-73466.000001 s, 105669 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 4-73466.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 73476-73596.000001 s, 134 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 73476-73596.000001 s.
```

<!-- signal: value, 73476-73596.000001 s, 134 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 73476-73596.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 73596-86397.000001 s, 12150 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 73596-86397.000001 s.
```

<!-- signal: value, 73596-86397.000001 s, 12150 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 73596-86397.000001 s.
```

```text
      Source: cmdb_id=adservice-1, log_name=log_adservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 5-86399.000001 s, 100680 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 5-86399.000001 s.
```

<!-- signal: value, 5-86399.000001 s, 100680 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 5-86399.000001 s.
```

```text
      Source: cmdb_id=adservice-2, log_name=log_adservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 9-44130.000001 s, 43511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 9-44130.000001 s.
```

<!-- signal: value, 9-44130.000001 s, 43511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 9-44130.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 44130-86391.000001 s, 57159 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 44130-86391.000001 s.
```

<!-- signal: value, 44130-86391.000001 s, 57159 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 44130-86391.000001 s.
```

```text
      Source: cmdb_id=cartservice-0, log_name=log_cartservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 2-86393.000001 s, 80516 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 2-86393.000001 s.
```

<!-- signal: value, 2-86393.000001 s, 80516 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 2-86393.000001 s.
```

```text
      Source: cmdb_id=cartservice-1, log_name=log_cartservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 4-86396.000001 s, 80514 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 4-86396.000001 s.
```

<!-- signal: value, 4-86396.000001 s, 80514 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 4-86396.000001 s.
```

```text
      Source: cmdb_id=cartservice-2, log_name=log_cartservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 9-49710.000001 s, 43955 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 9-49710.000001 s.
```

<!-- signal: value, 9-49710.000001 s, 43955 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 9-49710.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 49710-86391.000001 s, 36550 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 49710-86391.000001 s.
```

<!-- signal: value, 49710-86391.000001 s, 36550 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 49710-86391.000001 s.
```

```text
      Source: cmdb_id=checkoutservice-0, log_name=log_checkoutservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 101-86384.000001 s, 45693 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 101-86384.000001 s.
```

<!-- signal: value, 101-86384.000001 s, 45693 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 101-86384.000001 s.
```

```text
      Source: cmdb_id=checkoutservice-1, log_name=log_checkoutservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 9-86372.000001 s, 45677 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 9-86372.000001 s.
```

<!-- signal: value, 9-86372.000001 s, 45677 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 9-86372.000001 s.
```

```text
      Source: cmdb_id=checkoutservice-2, log_name=log_checkoutservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 4-86395.000001 s, 45779 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 4-86395.000001 s.
```

<!-- signal: value, 4-86395.000001 s, 45779 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 4-86395.000001 s.
```

```text
      Source: cmdb_id=currencyservice-0, log_name=log_currencyservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 9-39710.000001 s, 88445 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 9-39710.000001 s.
```

<!-- signal: value, 9-39710.000001 s, 88445 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 9-39710.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 39710-57860.000001 s, 94143 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 39710-57860.000001 s.
```

<!-- signal: value, 39710-57860.000001 s, 94143 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 39710-57860.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 57860-57860.000001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 57860-57860.000001 s.
```

<!-- signal: value, 57860-57860.000001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 57860-57860.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 57860-86391.000001 s, 73685 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 57860-86391.000001 s.
```

<!-- signal: value, 57860-86391.000001 s, 73685 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 57860-86391.000001 s.
```

```text
      Source: cmdb_id=currencyservice-1, log_name=log_currencyservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 2-40844.000001 s, 94160 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 2-40844.000001 s.
```

<!-- signal: value, 2-40844.000001 s, 94160 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 2-40844.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 40844-40874.000001 s, 155 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 40844-40874.000001 s.
```

<!-- signal: value, 40844-40874.000001 s, 155 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 40844-40874.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 40874-58935.000001 s, 94146 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 40874-58935.000001 s.
```

<!-- signal: value, 40874-58935.000001 s, 94146 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 40874-58935.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 58935-58935.000001 s, 8 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 58935-58935.000001 s.
```

<!-- signal: value, 58935-58935.000001 s, 8 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 58935-58935.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: log_id, 58935-86396.000001 s, 67775 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 58935-86396.000001 s.
```

<!-- signal: value, 58935-86396.000001 s, 67775 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 58935-86396.000001 s.
```

```text
      Source: cmdb_id=currencyservice-2, log_name=log_currencyservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 1-40842.000001 s, 94157 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 1-40842.000001 s.
```

<!-- signal: value, 1-40842.000001 s, 94157 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 1-40842.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 40842-42102.000001 s, 6058 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 40842-42102.000001 s.
```

<!-- signal: value, 40842-42102.000001 s, 6058 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 40842-42102.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 42102-60733.000001 s, 94138 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 42102-60733.000001 s.
```

<!-- signal: value, 42102-60733.000001 s, 94138 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 42102-60733.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 60733-60733.000001 s, 5 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 60733-60733.000001 s.
```

<!-- signal: value, 60733-60733.000001 s, 5 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 60733-60733.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: log_id, 60733-86394.000001 s, 61911 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 60733-86394.000001 s.
```

<!-- signal: value, 60733-86394.000001 s, 61911 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 60733-86394.000001 s.
```

```text
      Source: cmdb_id=emailservice-0, log_name=log_emailservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 115-86393.000001 s, 6483 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 115-86393.000001 s.
```

<!-- signal: value, 115-86393.000001 s, 6483 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 115-86393.000001 s.
```

```text
      Source: cmdb_id=emailservice-1, log_name=log_emailservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 8-86361.000001 s, 6525 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 8-86361.000001 s.
```

<!-- signal: value, 8-86361.000001 s, 6525 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 8-86361.000001 s.
```

```text
      Source: cmdb_id=emailservice-2, log_name=log_emailservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 101-86382.000001 s, 6516 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 101-86382.000001 s.
```

<!-- signal: value, 101-86382.000001 s, 6516 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 101-86382.000001 s.
```

```text
      Source: cmdb_id=frontend-0, log_name=log_frontend-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 3-10854.000001 s, 86566 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 3-10854.000001 s.
```

<!-- signal: value, 3-10854.000001 s, 86566 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 3-10854.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 10854-23164.000001 s, 97859 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 10854-23164.000001 s.
```

<!-- signal: value, 10854-23164.000001 s, 97859 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 10854-23164.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 23164-35085.000001 s, 97859 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 23164-35085.000001 s.
```

<!-- signal: value, 23164-35085.000001 s, 97859 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 23164-35085.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 35085-39395.000001 s, 66426 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 35085-39395.000001 s.
```

<!-- signal: value, 35085-39395.000001 s, 66426 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 35085-39395.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: log_id, 39395-43525.000001 s, 97777 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 39395-43525.000001 s.
```

<!-- signal: value, 39395-43525.000001 s, 97777 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 39395-43525.000001 s.
```

```text
        Source: part 00005
```

<!-- signal: log_id, 43525-46671.000001 s, 97767 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 43525-46671.000001 s.
```

<!-- signal: value, 43525-46671.000001 s, 97767 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 43525-46671.000001 s.
```

```text
        Source: part 00006
```

<!-- signal: log_id, 46671-46671.000001 s, 10 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 46671-46671.000001 s.
```

<!-- signal: value, 46671-46671.000001 s, 10 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 46671-46671.000001 s.
```

```text
        Source: part 00007
```

<!-- signal: log_id, 46671-48805.000001 s, 66590 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 46671-48805.000001 s.
```

<!-- signal: value, 46671-48805.000001 s, 66590 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 46671-48805.000001 s.
```

```text
        Source: part 00008
```

<!-- signal: log_id, 48805-51972.000001 s, 97770 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 48805-51972.000001 s.
```

<!-- signal: value, 48805-51972.000001 s, 97770 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 48805-51972.000001 s.
```

```text
        Source: part 00009
```

<!-- signal: log_id, 51972-55143.000001 s, 97770 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 51972-55143.000001 s.
```

<!-- signal: value, 51972-55143.000001 s, 97770 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 51972-55143.000001 s.
```

```text
        Source: part 00010
```

<!-- signal: log_id, 55143-57326.000001 s, 66604 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 55143-57326.000001 s.
```

<!-- signal: value, 55143-57326.000001 s, 66604 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 55143-57326.000001 s.
```

```text
        Source: part 00011
```

<!-- signal: log_id, 57326-65516.000001 s, 97818 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 57326-65516.000001 s.
```

<!-- signal: value, 57326-65516.000001 s, 97818 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 57326-65516.000001 s.
```

```text
        Source: part 00012
```

<!-- signal: log_id, 65516-65526.000001 s, 33 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 65516-65526.000001 s.
```

<!-- signal: value, 65516-65526.000001 s, 33 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 65516-65526.000001 s.
```

```text
        Source: part 00013
```

<!-- signal: log_id, 65526-80967.000001 s, 97851 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 65526-80967.000001 s.
```

<!-- signal: value, 65526-80967.000001 s, 97851 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 65526-80967.000001 s.
```

```text
        Source: part 00014
```

<!-- signal: log_id, 80967-86397.000001 s, 40774 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 80967-86397.000001 s.
```

<!-- signal: value, 80967-86397.000001 s, 40774 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 80967-86397.000001 s.
```

```text
      Source: cmdb_id=frontend-1, log_name=log_frontend-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 5-3235.000001 s, 25668 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 5-3235.000001 s.
```

<!-- signal: value, 5-3235.000001 s, 25668 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 5-3235.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 3235-15406.000001 s, 97872 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 3235-15406.000001 s.
```

<!-- signal: value, 3235-15406.000001 s, 97872 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 3235-15406.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 15406-27656.000001 s, 97872 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 15406-27656.000001 s.
```

<!-- signal: value, 15406-27656.000001 s, 97872 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 15406-27656.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 27656-35436.000001 s, 66400 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 27656-35436.000001 s.
```

<!-- signal: value, 27656-35436.000001 s, 66400 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 27656-35436.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: log_id, 35436-41054.000001 s, 97806 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 35436-41054.000001 s.
```

<!-- signal: value, 35436-41054.000001 s, 97806 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 35436-41054.000001 s.
```

```text
        Source: part 00005
```

<!-- signal: log_id, 41054-41054.000001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 41054-41054.000001 s.
```

<!-- signal: value, 41054-41054.000001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 41054-41054.000001 s.
```

```text
        Source: part 00006
```

<!-- signal: log_id, 41054-41054.000001 s, 28 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 41054-41054.000001 s.
```

<!-- signal: value, 41054-41054.000001 s, 28 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 41054-41054.000001 s.
```

```text
        Source: part 00007
```

<!-- signal: log_id, 41054-61606.000001 s, 97835 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 41054-61606.000001 s.
```

<!-- signal: value, 41054-61606.000001 s, 97835 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 41054-61606.000001 s.
```

```text
        Source: part 00008
```

<!-- signal: log_id, 61606-65066.000001 s, 66474 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 61606-65066.000001 s.
```

<!-- signal: value, 61606-65066.000001 s, 66474 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 61606-65066.000001 s.
```

```text
        Source: part 00009
```

<!-- signal: log_id, 65066-69787.000001 s, 97793 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 65066-69787.000001 s.
```

<!-- signal: value, 65066-69787.000001 s, 97793 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 65066-69787.000001 s.
```

```text
        Source: part 00010
```

<!-- signal: log_id, 69787-69787.000001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 69787-69787.000001 s.
```

<!-- signal: value, 69787-69787.000001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 69787-69787.000001 s.
```

```text
        Source: part 00011
```

<!-- signal: log_id, 69787-69787.000001 s, 6 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 69787-69787.000001 s.
```

<!-- signal: value, 69787-69787.000001 s, 6 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 69787-69787.000001 s.
```

```text
        Source: part 00012
```

<!-- signal: log_id, 69787-74847.000001 s, 97799 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 69787-74847.000001 s.
```

<!-- signal: value, 69787-74847.000001 s, 97799 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 69787-74847.000001 s.
```

```text
        Source: part 00013
```

<!-- signal: log_id, 74847-74847.000001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 74847-74847.000001 s.
```

<!-- signal: value, 74847-74847.000001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 74847-74847.000001 s.
```

```text
        Source: part 00014
```

<!-- signal: log_id, 74847-79897.000001 s, 66544 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 74847-79897.000001 s.
```

<!-- signal: value, 74847-79897.000001 s, 66544 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 74847-79897.000001 s.
```

```text
        Source: part 00015
```

<!-- signal: log_id, 79897-85030.000001 s, 11102 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 79897-85030.000001 s.
```

<!-- signal: value, 79897-85030.000001 s, 11102 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 79897-85030.000001 s.
```

```text
      Source: cmdb_id=frontend-2, log_name=log_frontend-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 0-12340.000001 s, 97874 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 0-12340.000001 s.
```

<!-- signal: value, 0-12340.000001 s, 97874 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 0-12340.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 12340-24550.000001 s, 97874 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 12340-24550.000001 s.
```

<!-- signal: value, 12340-24550.000001 s, 97874 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 12340-24550.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 24550-31550.000001 s, 55294 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 24550-31550.000001 s.
```

<!-- signal: value, 24550-31550.000001 s, 55294 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 24550-31550.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 31550-39119.000001 s, 97797 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 31550-39119.000001 s.
```

<!-- signal: value, 31550-39119.000001 s, 97797 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 31550-39119.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: log_id, 39119-43351.000001 s, 97787 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 39119-43351.000001 s.
```

<!-- signal: value, 39119-43351.000001 s, 97787 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 39119-43351.000001 s.
```

```text
        Source: part 00005
```

<!-- signal: log_id, 43351-43351.000001 s, 10 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 43351-43351.000001 s.
```

<!-- signal: value, 43351-43351.000001 s, 10 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 43351-43351.000001 s.
```

```text
        Source: part 00006
```

<!-- signal: log_id, 43357-45711.000001 s, 66550 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 43357-45711.000001 s.
```

<!-- signal: value, 43357-45711.000001 s, 66550 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 43357-45711.000001 s.
```

```text
        Source: part 00007
```

<!-- signal: log_id, 45711-49126.000001 s, 97776 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 45711-49126.000001 s.
```

<!-- signal: value, 45711-49126.000001 s, 97776 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 45711-49126.000001 s.
```

```text
        Source: part 00008
```

<!-- signal: log_id, 49126-52541.000001 s, 97770 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 49126-52541.000001 s.
```

<!-- signal: value, 49126-52541.000001 s, 97770 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 49126-52541.000001 s.
```

```text
        Source: part 00009
```

<!-- signal: log_id, 52541-52541.000001 s, 6 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 52541-52541.000001 s.
```

<!-- signal: value, 52541-52541.000001 s, 6 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 52541-52541.000001 s.
```

```text
        Source: part 00010
```

<!-- signal: log_id, 52541-54841.000001 s, 66592 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 52541-54841.000001 s.
```

<!-- signal: value, 52541-54841.000001 s, 66592 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 52541-54841.000001 s.
```

```text
        Source: part 00011
```

<!-- signal: log_id, 54841-58127.000001 s, 97766 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 54841-58127.000001 s.
```

<!-- signal: value, 54841-58127.000001 s, 97766 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 54841-58127.000001 s.
```

```text
        Source: part 00012
```

<!-- signal: log_id, 58127-58127.000001 s, 45 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 58127-58127.000001 s.
```

<!-- signal: value, 58127-58127.000001 s, 45 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 58127-58127.000001 s.
```

```text
        Source: part 00013
```

<!-- signal: log_id, 58127-65571.000001 s, 97811 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 58127-65571.000001 s.
```

<!-- signal: value, 58127-65571.000001 s, 97811 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 58127-65571.000001 s.
```

```text
        Source: part 00014
```

<!-- signal: log_id, 65571-73161.000001 s, 66522 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 65571-73161.000001 s.
```

<!-- signal: value, 65571-73161.000001 s, 66522 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 65571-73161.000001 s.
```

```text
        Source: part 00015
```

<!-- signal: log_id, 73161-84542.000001 s, 97845 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 73161-84542.000001 s.
```

<!-- signal: value, 73161-84542.000001 s, 97845 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 73161-84542.000001 s.
```

```text
        Source: part 00016
```

<!-- signal: log_id, 84542-86392.000001 s, 17695 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 84542-86392.000001 s.
```

<!-- signal: value, 84542-86392.000001 s, 17695 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 84542-86392.000001 s.
```

```text
      Source: cmdb_id=paymentservice-0, log_name=log_paymentservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 3-86365.000001 s, 3446 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 3-86365.000001 s.
```

<!-- signal: value, 3-86365.000001 s, 3446 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 3-86365.000001 s.
```

```text
      Source: cmdb_id=paymentservice-1, log_name=log_paymentservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 97-86398.000001 s, 3445 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 97-86398.000001 s.
```

<!-- signal: value, 97-86398.000001 s, 3445 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 97-86398.000001 s.
```

```text
      Source: cmdb_id=paymentservice-2, log_name=log_paymentservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 120-86293.000001 s, 3454 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 120-86293.000001 s.
```

<!-- signal: value, 120-86293.000001 s, 3454 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 120-86293.000001 s.
```

```text
      Source: cmdb_id=productcatalogservice-0, log_name=log_productcatalogservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 8-15099.000001 s, 107551 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 8-15099.000001 s.
```

<!-- signal: value, 8-15099.000001 s, 107551 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 8-15099.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 15099-15109.000001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 15099-15109.000001 s.
```

<!-- signal: value, 15099-15109.000001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 15099-15109.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 15109-19169.000001 s, 28706 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 15109-19169.000001 s.
```

<!-- signal: value, 15109-19169.000001 s, 28706 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 15109-19169.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 19169-34159.000001 s, 107460 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 19169-34159.000001 s.
```

<!-- signal: value, 19169-34159.000001 s, 107460 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 19169-34159.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: log_id, 34159-41490.000001 s, 107387 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 34159-41490.000001 s.
```

<!-- signal: value, 34159-41490.000001 s, 107387 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 34159-41490.000001 s.
```

```text
        Source: part 00005
```

<!-- signal: log_id, 41490-41500.000001 s, 73 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 41490-41500.000001 s.
```

<!-- signal: value, 41490-41500.000001 s, 73 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 41490-41500.000001 s.
```

```text
        Source: part 00006
```

<!-- signal: log_id, 41500-44150.000001 s, 47224 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 41500-44150.000001 s.
```

<!-- signal: value, 41500-44150.000001 s, 47224 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 41500-44150.000001 s.
```

```text
        Source: part 00007
```

<!-- signal: log_id, 44150-49959.000001 s, 107381 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 44150-49959.000001 s.
```

<!-- signal: value, 44150-49959.000001 s, 107381 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 44150-49959.000001 s.
```

```text
        Source: part 00008
```

<!-- signal: log_id, 49959-49959.000001 s, 26 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 49959-49959.000001 s.
```

<!-- signal: value, 49959-49959.000001 s, 26 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 49959-49959.000001 s.
```

```text
        Source: part 00009
```

<!-- signal: log_id, 49959-55780.000001 s, 107407 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 49959-55780.000001 s.
```

<!-- signal: value, 49959-55780.000001 s, 107407 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 49959-55780.000001 s.
```

```text
        Source: part 00010
```

<!-- signal: log_id, 55780-58300.000001 s, 47330 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 55780-58300.000001 s.
```

<!-- signal: value, 55780-58300.000001 s, 47330 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 55780-58300.000001 s.
```

```text
        Source: part 00011
```

<!-- signal: log_id, 58300-66861.000001 s, 105077 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 58300-66861.000001 s.
```

<!-- signal: value, 58300-66861.000001 s, 105077 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 58300-66861.000001 s.
```

```text
        Source: part 00012
```

<!-- signal: log_id, 66861-66861.000001 s, 53 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 66861-66861.000001 s.
```

<!-- signal: value, 66861-66861.000001 s, 53 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 66861-66861.000001 s.
```

```text
        Source: part 00013
```

<!-- signal: log_id, 66861-76541.000001 s, 104256 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 66861-76541.000001 s.
```

<!-- signal: value, 66861-76541.000001 s, 104256 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 66861-76541.000001 s.
```

```text
        Source: part 00014
```

<!-- signal: log_id, 76541-76541.000001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 76541-76541.000001 s.
```

<!-- signal: value, 76541-76541.000001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 76541-76541.000001 s.
```

```text
        Source: part 00015
```

<!-- signal: log_id, 76541-76671.000001 s, 872 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 76541-76671.000001 s.
```

<!-- signal: value, 76541-76671.000001 s, 872 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 76541-76671.000001 s.
```

```text
        Source: part 00016
```

<!-- signal: log_id, 76671-83851.000001 s, 51884 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 76671-83851.000001 s.
```

<!-- signal: value, 76671-83851.000001 s, 51884 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 76671-83851.000001 s.
```

```text
        Source: part 00017
```

<!-- signal: log_id, 83851-86391.000001 s, 13782 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 83851-86391.000001 s.
```

<!-- signal: value, 83851-86391.000001 s, 13782 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 83851-86391.000001 s.
```

```text
      Source: cmdb_id=productcatalogservice-1, log_name=log_productcatalogservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 7-15108.000001 s, 107555 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 7-15108.000001 s.
```

<!-- signal: value, 7-15108.000001 s, 107555 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 7-15108.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 15108-30149.000001 s, 107550 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 15108-30149.000001 s.
```

<!-- signal: value, 15108-30149.000001 s, 107550 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 15108-30149.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 30149-30149.000001 s, 5 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 30149-30149.000001 s.
```

<!-- signal: value, 30149-30149.000001 s, 5 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 30149-30149.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 30149-34669.000001 s, 33252 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 30149-34669.000001 s.
```

<!-- signal: value, 30149-34669.000001 s, 33252 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 30149-34669.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: log_id, 34669-41749.000001 s, 107385 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 34669-41749.000001 s.
```

<!-- signal: value, 34669-41749.000001 s, 107385 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 34669-41749.000001 s.
```

```text
        Source: part 00005
```

<!-- signal: log_id, 41749-41749.000001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 41749-41749.000001 s.
```

<!-- signal: value, 41749-41749.000001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 41749-41749.000001 s.
```

```text
        Source: part 00006
```

<!-- signal: log_id, 41749-47649.000001 s, 107376 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 41749-47649.000001 s.
```

<!-- signal: value, 41749-47649.000001 s, 107376 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 41749-47649.000001 s.
```

```text
        Source: part 00007
```

<!-- signal: log_id, 47649-47649.000001 s, 13 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 47649-47649.000001 s.
```

<!-- signal: value, 47649-47649.000001 s, 13 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 47649-47649.000001 s.
```

```text
        Source: part 00008
```

<!-- signal: log_id, 47649-50209.000001 s, 47366 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 47649-50209.000001 s.
```

<!-- signal: value, 47649-50209.000001 s, 47366 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 47649-50209.000001 s.
```

```text
        Source: part 00009
```

<!-- signal: log_id, 50209-55980.000001 s, 106385 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 50209-55980.000001 s.
```

<!-- signal: value, 50209-55980.000001 s, 106385 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 50209-55980.000001 s.
```

```text
        Source: part 00010
```

<!-- signal: log_id, 55980-63360.000001 s, 106211 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 55980-63360.000001 s.
```

<!-- signal: value, 55980-63360.000001 s, 106211 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 55980-63360.000001 s.
```

```text
        Source: part 00011
```

<!-- signal: log_id, 63360-63370.000001 s, 174 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 63360-63370.000001 s.
```

<!-- signal: value, 63360-63370.000001 s, 174 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 63360-63370.000001 s.
```

```text
        Source: part 00012
```

<!-- signal: log_id, 63370-67490.000001 s, 49374 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 63370-67490.000001 s.
```

<!-- signal: value, 63370-67490.000001 s, 49374 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 63370-67490.000001 s.
```

```text
        Source: part 00013
```

<!-- signal: log_id, 67490-77221.000001 s, 104432 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 67490-77221.000001 s.
```

<!-- signal: value, 67490-77221.000001 s, 104432 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 67490-77221.000001 s.
```

```text
        Source: part 00014
```

<!-- signal: log_id, 77221-77221.000001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 77221-77221.000001 s.
```

<!-- signal: value, 77221-77221.000001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 77221-77221.000001 s.
```

```text
        Source: part 00015
```

<!-- signal: log_id, 77221-77221.000001 s, 20 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 77221-77221.000001 s.
```

<!-- signal: value, 77221-77221.000001 s, 20 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 77221-77221.000001 s.
```

```text
        Source: part 00016
```

<!-- signal: log_id, 77221-77301.000001 s, 868 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 77221-77301.000001 s.
```

<!-- signal: value, 77221-77301.000001 s, 868 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 77221-77301.000001 s.
```

```text
        Source: part 00017
```

<!-- signal: log_id, 77301-86391.000001 s, 58423 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 77301-86391.000001 s.
```

<!-- signal: value, 77301-86391.000001 s, 58423 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 77301-86391.000001 s.
```

```text
      Source: cmdb_id=productcatalogservice-2, log_name=log_productcatalogservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 6-13816.000001 s, 98400 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 6-13816.000001 s.
```

<!-- signal: value, 6-13816.000001 s, 98400 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 6-13816.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 13816-28857.000001 s, 107477 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 13816-28857.000001 s.
```

<!-- signal: value, 13816-28857.000001 s, 107477 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 13816-28857.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 28857-39367.000001 s, 107443 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 28857-39367.000001 s.
```

<!-- signal: value, 28857-39367.000001 s, 107443 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 28857-39367.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 39367-39367.000001 s, 34 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 39367-39367.000001 s.
```

<!-- signal: value, 39367-39367.000001 s, 34 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 39367-39367.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: log_id, 39367-42097.000001 s, 47190 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 39367-42097.000001 s.
```

<!-- signal: value, 39367-42097.000001 s, 47190 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 39367-42097.000001 s.
```

```text
        Source: part 00005
```

<!-- signal: log_id, 42097-47897.000001 s, 107382 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 42097-47897.000001 s.
```

<!-- signal: value, 42097-47897.000001 s, 107382 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 42097-47897.000001 s.
```

```text
        Source: part 00006
```

<!-- signal: log_id, 47897-47897.000001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 47897-47897.000001 s.
```

<!-- signal: value, 47897-47897.000001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 47897-47897.000001 s.
```

```text
        Source: part 00007
```

<!-- signal: log_id, 47897-47897.000001 s, 20 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 47897-47897.000001 s.
```

<!-- signal: value, 47897-47897.000001 s, 20 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 47897-47897.000001 s.
```

```text
        Source: part 00008
```

<!-- signal: log_id, 47897-53728.000001 s, 107402 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 47897-53728.000001 s.
```

<!-- signal: value, 47897-53728.000001 s, 107402 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 47897-53728.000001 s.
```

```text
        Source: part 00009
```

<!-- signal: log_id, 53728-53728.000001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 53728-53728.000001 s.
```

<!-- signal: value, 53728-53728.000001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 53728-53728.000001 s.
```

```text
        Source: part 00010
```

<!-- signal: log_id, 53728-56278.000001 s, 47338 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 53728-56278.000001 s.
```

<!-- signal: value, 53728-56278.000001 s, 47338 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 53728-56278.000001 s.
```

```text
        Source: part 00011
```

<!-- signal: log_id, 56278-63758.000001 s, 105182 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 56278-63758.000001 s.
```

<!-- signal: value, 56278-63758.000001 s, 105182 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 56278-63758.000001 s.
```

```text
        Source: part 00012
```

<!-- signal: log_id, 63758-72438.000001 s, 104515 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 63758-72438.000001 s.
```

<!-- signal: value, 63758-72438.000001 s, 104515 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 63758-72438.000001 s.
```

```text
        Source: part 00013
```

<!-- signal: log_id, 72438-72498.000001 s, 667 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 72438-72498.000001 s.
```

<!-- signal: value, 72438-72498.000001 s, 667 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 72438-72498.000001 s.
```

```text
        Source: part 00014
```

<!-- signal: log_id, 72498-77929.000001 s, 51780 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 72498-77929.000001 s.
```

<!-- signal: value, 72498-77929.000001 s, 51780 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 72498-77929.000001 s.
```

```text
        Source: part 00015
```

<!-- signal: log_id, 77929-86399.000001 s, 51742 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 77929-86399.000001 s.
```

<!-- signal: value, 77929-86399.000001 s, 51742 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 77929-86399.000001 s.
```

```text
      Source: cmdb_id=recommendationservice-0, log_name=log_recommendationservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 6-53647.000001 s, 86085 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 6-53647.000001 s.
```

<!-- signal: value, 6-53647.000001 s, 86085 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 6-53647.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 53647-53647.000001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 53647-53647.000001 s.
```

<!-- signal: value, 53647-53647.000001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 53647-53647.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 53647-86398.000001 s, 51547 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 53647-86398.000001 s.
```

<!-- signal: value, 53647-86398.000001 s, 51547 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 53647-86398.000001 s.
```

```text
      Source: cmdb_id=recommendationservice-1, log_name=log_recommendationservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 4-48635.000001 s, 72767 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 4-48635.000001 s.
```

<!-- signal: value, 4-48635.000001 s, 72767 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 4-48635.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 48635-86396.000001 s, 64864 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 48635-86396.000001 s.
```

<!-- signal: value, 48635-86396.000001 s, 64864 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 48635-86396.000001 s.
```

```text
      Source: cmdb_id=recommendationservice-2, log_name=log_recommendationservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 8-53640.000001 s, 86084 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 8-53640.000001 s.
```

<!-- signal: value, 8-53640.000001 s, 86084 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 8-53640.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 53650-53650.000001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 53650-53650.000001 s.
```

<!-- signal: value, 53650-53650.000001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 53650-53650.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 53650-86391.000001 s, 51543 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 53650-86391.000001 s.
```

<!-- signal: value, 53650-86391.000001 s, 51543 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 53650-86391.000001 s.
```

```text
      Source: cmdb_id=redis-cart-0, log_name=log_redis-cart-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 282-84767.000001 s, 111 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 282-84767.000001 s.
```

<!-- signal: value, 282-84767.000001 s, 111 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 282-84767.000001 s.
```

```text
      Source: cmdb_id=shippingservice-0, log_name=log_shippingservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 6-86397.000001 s, 42105 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 6-86397.000001 s.
```

<!-- signal: value, 6-86397.000001 s, 42105 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 6-86397.000001 s.
```

```text
      Source: cmdb_id=shippingservice-1, log_name=log_shippingservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 1-42833.000001 s, 17434 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 1-42833.000001 s.
```

<!-- signal: value, 1-42833.000001 s, 17434 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 1-42833.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 42833-86393.000001 s, 24698 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 42833-86393.000001 s.
```

<!-- signal: value, 42833-86393.000001 s, 24698 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 42833-86393.000001 s.
```

```text
      Source: cmdb_id=shippingservice-2, log_name=log_shippingservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 3-86395.000001 s, 42098 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 3-86395.000001 s.
```

<!-- signal: value, 3-86395.000001 s, 42098 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 3-86395.000001 s.
```

```text
    Source: log_service.csv
      Source: cmdb_id=cartservice-0, log_name=log_cartservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 0-40591.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 0-40591.000001 s.
```

<!-- signal: value, 0-40591.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 0-40591.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 40592-58414.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 40592-58414.000001 s.
```

<!-- signal: value, 40592-58414.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 40592-58414.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 58414-86399.000001 s, 199401 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 58414-86399.000001 s.
```

<!-- signal: value, 58414-86399.000001 s, 199401 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 58414-86399.000001 s.
```

```text
      Source: cmdb_id=cartservice-1, log_name=log_cartservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 0-11299.000001 s, 62743 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 0-11299.000001 s.
```

<!-- signal: value, 0-11299.000001 s, 62743 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 0-11299.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 11299-44955.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 11299-44955.000001 s.
```

<!-- signal: value, 11299-44955.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 11299-44955.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 44955-65526.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 44955-65526.000001 s.
```

<!-- signal: value, 44955-65526.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 44955-65526.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 65526-86399.000001 s, 136651 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 65526-86399.000001 s.
```

<!-- signal: value, 65526-86399.000001 s, 136651 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 65526-86399.000001 s.
```

```text
      Source: cmdb_id=cartservice-2, log_name=log_cartservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 4-22599.000001 s, 125493 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 4-22599.000001 s.
```

<!-- signal: value, 4-22599.000001 s, 125493 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 4-22599.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 22599-49199.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 22599-49199.000001 s.
```

<!-- signal: value, 22599-49199.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 22599-49199.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 49199-72827.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 49199-72827.000001 s.
```

<!-- signal: value, 49199-72827.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 49199-72827.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 72827-86398.000001 s, 73848 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 72827-86398.000001 s.
```

<!-- signal: value, 72827-86398.000001 s, 73848 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 72827-86398.000001 s.
```

```text
      Source: cmdb_id=checkoutservice-0, log_name=log_checkoutservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 93-86374.000001 s, 10029 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 93-86374.000001 s.
```

<!-- signal: value, 93-86374.000001 s, 10029 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 93-86374.000001 s.
```

```text
      Source: cmdb_id=checkoutservice-1, log_name=log_checkoutservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 7-86369.000001 s, 10029 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 7-86369.000001 s.
```

<!-- signal: value, 7-86369.000001 s, 10029 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 7-86369.000001 s.
```

```text
      Source: cmdb_id=checkoutservice-2, log_name=log_checkoutservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 0-86389.000001 s, 10035 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 0-86389.000001 s.
```

<!-- signal: value, 0-86389.000001 s, 10035 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 0-86389.000001 s.
```

```text
      Source: cmdb_id=currencyservice-0, log_name=log_currencyservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 0-40373.000001 s, 158203 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 0-40373.000001 s.
```

<!-- signal: value, 0-40373.000001 s, 158203 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 0-40373.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 40373-78489.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 40373-78489.000001 s.
```

<!-- signal: value, 40373-78489.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 40373-78489.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 78489-86399.000001 s, 21460 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 78489-86399.000001 s.
```

<!-- signal: value, 78489-86399.000001 s, 21460 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 78489-86399.000001 s.
```

```text
      Source: cmdb_id=currencyservice-1, log_name=log_currencyservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 0-49615.000001 s, 240684 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 0-49615.000001 s.
```

<!-- signal: value, 0-49615.000001 s, 240684 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 0-49615.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 49615-86399.000001 s, 201664 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 49615-86399.000001 s.
```

<!-- signal: value, 49615-86399.000001 s, 201664 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 49615-86399.000001 s.
```

```text
      Source: cmdb_id=currencyservice-2, log_name=log_currencyservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 0-17851.000001 s, 60480 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 0-17851.000001 s.
```

<!-- signal: value, 0-17851.000001 s, 60480 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 0-17851.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 17851-58679.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 17851-58679.000001 s.
```

<!-- signal: value, 17851-58679.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 17851-58679.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 58679-86399.000001 s, 119298 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 58679-86399.000001 s.
```

<!-- signal: value, 58679-86399.000001 s, 119298 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 58679-86399.000001 s.
```

```text
      Source: cmdb_id=emailservice-0, log_name=log_emailservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 119-86389.000001 s, 3574 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 119-86389.000001 s.
```

<!-- signal: value, 119-86389.000001 s, 3574 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 119-86389.000001 s.
```

```text
      Source: cmdb_id=emailservice-1, log_name=log_emailservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 0-86355.000001 s, 3550 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 0-86355.000001 s.
```

<!-- signal: value, 0-86355.000001 s, 3550 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 0-86355.000001 s.
```

```text
      Source: cmdb_id=emailservice-2, log_name=log_emailservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 94-86374.000001 s, 3479 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 94-86374.000001 s.
```

<!-- signal: value, 94-86374.000001 s, 3479 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 94-86374.000001 s.
```

```text
      Source: cmdb_id=frontend-0, log_name=log_frontend-service_application
        Source: part 00000
```

<!-- signal: log_id, 0-46359.000001 s, 132243 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 0-46359.000001 s.
```

<!-- signal: value, 0-46359.000001 s, 132243 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 0-46359.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 46360-86399.000001 s, 142944 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 46360-86399.000001 s.
```

<!-- signal: value, 46360-86399.000001 s, 142944 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 46360-86399.000001 s.
```

```text
      Source: cmdb_id=frontend-1, log_name=log_frontend-service_application
        Source: part 00000
```

<!-- signal: log_id, 2-61668.000001 s, 119200 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 2-61668.000001 s.
```

<!-- signal: value, 2-61668.000001 s, 119200 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 2-61668.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 61668-81421.000001 s, 84227 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 61668-81421.000001 s.
```

<!-- signal: value, 61668-81421.000001 s, 84227 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 61668-81421.000001 s.
```

```text
      Source: cmdb_id=frontend-2, log_name=log_frontend-service_application
        Source: part 00000
```

<!-- signal: log_id, 6-52856.000001 s, 177917 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 6-52856.000001 s.
```

<!-- signal: value, 6-52856.000001 s, 177917 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 6-52856.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 52856-86399.000001 s, 107851 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 52856-86399.000001 s.
```

<!-- signal: value, 52856-86399.000001 s, 107851 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 52856-86399.000001 s.
```

```text
      Source: cmdb_id=paymentservice-0, log_name=log_paymentservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 0-86355.000001 s, 6688 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 0-86355.000001 s.
```

<!-- signal: value, 0-86355.000001 s, 6688 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 0-86355.000001 s.
```

```text
      Source: cmdb_id=paymentservice-1, log_name=log_paymentservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 94-86389.000001 s, 6690 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 94-86389.000001 s.
```

<!-- signal: value, 94-86389.000001 s, 6690 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 94-86389.000001 s.
```

```text
      Source: cmdb_id=paymentservice-2, log_name=log_paymentservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 119-86286.000001 s, 6684 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 119-86286.000001 s.
```

<!-- signal: value, 119-86286.000001 s, 6684 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 119-86286.000001 s.
```

```text
      Source: cmdb_id=recommendationservice-0, log_name=log_recommendationservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 0-86399.000001 s, 60431 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 0-86399.000001 s.
```

<!-- signal: value, 0-86399.000001 s, 60431 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 0-86399.000001 s.
```

```text
      Source: cmdb_id=recommendationservice-1, log_name=log_recommendationservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 0-86399.000001 s, 60384 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 0-86399.000001 s.
```

<!-- signal: value, 0-86399.000001 s, 60384 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 0-86399.000001 s.
```

```text
      Source: cmdb_id=recommendationservice-2, log_name=log_recommendationservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 2-28990.000001 s, 13416 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 2-28990.000001 s.
```

<!-- signal: value, 2-28990.000001 s, 13416 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 2-28990.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 28990-86399.000001 s, 46991 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 28990-86399.000001 s.
```

<!-- signal: value, 28990-86399.000001 s, 46991 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 28990-86399.000001 s.
```

```text
      Source: cmdb_id=redis-cart-0, log_name=log_redis-cart-service_application
        Source: part 00000
```

<!-- signal: log_id, 231-86371.000001 s, 1180 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 231-86371.000001 s.
```

<!-- signal: value, 231-86371.000001 s, 1180 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 231-86371.000001 s.
```

```text
      Source: cmdb_id=shippingservice-0, log_name=log_shippingservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 0-86397.000001 s, 46826 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 0-86397.000001 s.
```

<!-- signal: value, 0-86397.000001 s, 46826 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 0-86397.000001 s.
```

```text
      Source: cmdb_id=shippingservice-1, log_name=log_shippingservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 0-86399.000001 s, 46832 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 0-86399.000001 s.
```

<!-- signal: value, 0-86399.000001 s, 46832 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 0-86399.000001 s.
```

```text
      Source: cmdb_id=shippingservice-2, log_name=log_shippingservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 4-86395.000001 s, 46822 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 4-86395.000001 s.
```

<!-- signal: value, 4-86395.000001 s, 46822 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 4-86395.000001 s.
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
![value](../138/signal-379-value.svg)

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
![value](../138/signal-382-value.svg)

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
![value](../138/signal-385-value.svg)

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
![value](../138/signal-388-value.svg)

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
![value](../138/signal-391-value.svg)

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
![value](../138/signal-394-value.svg)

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
![value](../138/signal-397-value.svg)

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
![value](../138/signal-400-value.svg)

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
![value](../138/signal-403-value.svg)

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
![value](../138/signal-406-value.svg)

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
![value](../138/signal-409-value.svg)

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
![value](../138/signal-412-value.svg)

```text
          Channel value: OpenRCA metric_container value, 67140-73260.000001 s.
```

```text
        Source: part 00012
```

<!-- signal: cmdb_id, 73260-79320.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 73260-79320.000001 s.
```

<!-- signal: kpi_name, 73260-79320.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 73260-79320.000001 s.
```

<!-- signal: value, 73260-79320.000001 s, 262144 values -->
![value](../138/signal-415-value.svg)

```text
          Channel value: OpenRCA metric_container value, 73260-79320.000001 s.
```

```text
        Source: part 00013
```

<!-- signal: cmdb_id, 79320-85440.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 79320-85440.000001 s.
```

<!-- signal: kpi_name, 79320-85440.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 79320-85440.000001 s.
```

<!-- signal: value, 79320-85440.000001 s, 262144 values -->
![value](../138/signal-418-value.svg)

```text
          Channel value: OpenRCA metric_container value, 79320-85440.000001 s.
```

```text
        Source: part 00014
```

<!-- signal: cmdb_id, 85440-86340.000001 s, 39648 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 85440-86340.000001 s.
```

<!-- signal: kpi_name, 85440-86340.000001 s, 39648 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 85440-86340.000001 s.
```

<!-- signal: value, 85440-86340.000001 s, 39648 values -->
![value](../138/signal-421-value.svg)

```text
          Channel value: OpenRCA metric_container value, 85440-86340.000001 s.
```

```text
    Source: metric_mesh.csv
      Source: all rows
        Source: part 00000
```

<!-- signal: cmdb_id, 0-9060.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_mesh cmdb_id, 0-9060.000001 s.
```

<!-- signal: kpi_name, 0-9060.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_mesh kpi_name, 0-9060.000001 s.
```

<!-- signal: value, 0-9060.000001 s, 262144 values -->
![value](../138/signal-424-value.svg)

```text
          Channel value: OpenRCA metric_mesh value, 0-9060.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: cmdb_id, 9060-18120.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_mesh cmdb_id, 9060-18120.000001 s.
```

<!-- signal: kpi_name, 9060-18120.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_mesh kpi_name, 9060-18120.000001 s.
```

<!-- signal: value, 9060-18120.000001 s, 262144 values -->
![value](../138/signal-427-value.svg)

```text
          Channel value: OpenRCA metric_mesh value, 9060-18120.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: cmdb_id, 18120-27240.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_mesh cmdb_id, 18120-27240.000001 s.
```

<!-- signal: kpi_name, 18120-27240.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_mesh kpi_name, 18120-27240.000001 s.
```

<!-- signal: value, 18120-27240.000001 s, 262144 values -->
![value](../138/signal-430-value.svg)

```text
          Channel value: OpenRCA metric_mesh value, 18120-27240.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: cmdb_id, 27240-36300.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_mesh cmdb_id, 27240-36300.000001 s.
```

<!-- signal: kpi_name, 27240-36300.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_mesh kpi_name, 27240-36300.000001 s.
```

<!-- signal: value, 27240-36300.000001 s, 262144 values -->
![value](../138/signal-433-value.svg)

```text
          Channel value: OpenRCA metric_mesh value, 27240-36300.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: cmdb_id, 36300-45360.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_mesh cmdb_id, 36300-45360.000001 s.
```

<!-- signal: kpi_name, 36300-45360.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_mesh kpi_name, 36300-45360.000001 s.
```

<!-- signal: value, 36300-45360.000001 s, 262144 values -->
![value](../138/signal-436-value.svg)

```text
          Channel value: OpenRCA metric_mesh value, 36300-45360.000001 s.
```

```text
        Source: part 00005
```

<!-- signal: cmdb_id, 45360-54420.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_mesh cmdb_id, 45360-54420.000001 s.
```

<!-- signal: kpi_name, 45360-54420.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_mesh kpi_name, 45360-54420.000001 s.
```

<!-- signal: value, 45360-54420.000001 s, 262144 values -->
![value](../138/signal-439-value.svg)

```text
          Channel value: OpenRCA metric_mesh value, 45360-54420.000001 s.
```

```text
        Source: part 00006
```

<!-- signal: cmdb_id, 54420-63420.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_mesh cmdb_id, 54420-63420.000001 s.
```

<!-- signal: kpi_name, 54420-63420.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_mesh kpi_name, 54420-63420.000001 s.
```

<!-- signal: value, 54420-63420.000001 s, 262144 values -->
![value](../138/signal-442-value.svg)

```text
          Channel value: OpenRCA metric_mesh value, 54420-63420.000001 s.
```

```text
        Source: part 00007
```

<!-- signal: cmdb_id, 63420-72420.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_mesh cmdb_id, 63420-72420.000001 s.
```

<!-- signal: kpi_name, 63420-72420.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_mesh kpi_name, 63420-72420.000001 s.
```

<!-- signal: value, 63420-72420.000001 s, 262144 values -->
![value](../138/signal-445-value.svg)

```text
          Channel value: OpenRCA metric_mesh value, 63420-72420.000001 s.
```

```text
        Source: part 00008
```

<!-- signal: cmdb_id, 72420-81420.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_mesh cmdb_id, 72420-81420.000001 s.
```

<!-- signal: kpi_name, 72420-81420.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_mesh kpi_name, 72420-81420.000001 s.
```

<!-- signal: value, 72420-81420.000001 s, 262144 values -->
![value](../138/signal-448-value.svg)

```text
          Channel value: OpenRCA metric_mesh value, 72420-81420.000001 s.
```

```text
        Source: part 00009
```

<!-- signal: cmdb_id, 81420-86340.000001 s, 146696 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_mesh cmdb_id, 81420-86340.000001 s.
```

<!-- signal: kpi_name, 81420-86340.000001 s, 146696 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_mesh kpi_name, 81420-86340.000001 s.
```

<!-- signal: value, 81420-86340.000001 s, 146696 values -->
![value](../138/signal-451-value.svg)

```text
          Channel value: OpenRCA metric_mesh value, 81420-86340.000001 s.
```

```text
    Source: metric_node.csv
      Source: all rows
        Source: part 00000
```

<!-- signal: cmdb_id, 0-46380.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_node cmdb_id, 0-46380.000001 s.
```

<!-- signal: kpi_name, 0-46380.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_node kpi_name, 0-46380.000001 s.
```

<!-- signal: value, 0-46380.000001 s, 262144 values -->
![value](../138/signal-454-value.svg)

```text
          Channel value: OpenRCA metric_node value, 0-46380.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: cmdb_id, 46380-86340.000001 s, 226097 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_node cmdb_id, 46380-86340.000001 s.
```

<!-- signal: kpi_name, 46380-86340.000001 s, 226097 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_node kpi_name, 46380-86340.000001 s.
```

<!-- signal: value, 46380-86340.000001 s, 226097 values -->
![value](../138/signal-457-value.svg)

```text
          Channel value: OpenRCA metric_node value, 46380-86340.000001 s.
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
![value](../138/signal-460-value.svg)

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
![value](../138/signal-463-value.svg)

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
![value](../138/signal-466-value.svg)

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
![value](../138/signal-469-value.svg)

```text
          Channel value: OpenRCA metric_runtime value, 70800-86340.000001 s.
```

```text
    Source: metric_service.csv
      Source: service=adservice-grpc
        Source: part 00000
```

<!-- signal: count, 0-86340.000001 s, 1440 values -->
![count](../138/signal-470-count.svg)

```text
          Channel count: OpenRCA metric_service count, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1440 values -->
![mrt](../138/signal-471-mrt.svg)

```text
          Channel mrt: OpenRCA metric_service mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1440 values -->
![rr](../198/signal-474-rr.svg)

```text
          Channel rr: OpenRCA metric_service rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1440 values -->
![sr](../138/signal-473-sr.svg)

```text
          Channel sr: OpenRCA metric_service sr, 0-86340.000001 s.
```

```text
      Source: service=adservice-http
        Source: part 00000
```

<!-- signal: count, 0-86340.000001 s, 1440 values -->
![count](../138/signal-474-count.svg)

```text
          Channel count: OpenRCA metric_service count, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1440 values -->
![mrt](../138/signal-475-mrt.svg)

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

<!-- signal: count, 0-86340.000001 s, 1440 values -->
![count](../138/signal-478-count.svg)

```text
          Channel count: OpenRCA metric_service count, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1440 values -->
![mrt](../138/signal-479-mrt.svg)

```text
          Channel mrt: OpenRCA metric_service mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1440 values -->
![rr](../138/signal-480-rr.svg)

```text
          Channel rr: OpenRCA metric_service rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1440 values -->
![sr](../138/signal-481-sr.svg)

```text
          Channel sr: OpenRCA metric_service sr, 0-86340.000001 s.
```

```text
      Source: service=checkoutservice-grpc
        Source: part 00000
```

<!-- signal: count, 0-86340.000001 s, 1440 values -->
![count](../138/signal-482-count.svg)

```text
          Channel count: OpenRCA metric_service count, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1440 values -->
![mrt](../138/signal-483-mrt.svg)

```text
          Channel mrt: OpenRCA metric_service mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1440 values -->
![rr](../138/signal-484-rr.svg)

```text
          Channel rr: OpenRCA metric_service rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1440 values -->
![sr](../138/signal-485-sr.svg)

```text
          Channel sr: OpenRCA metric_service sr, 0-86340.000001 s.
```

```text
      Source: service=currencyservice-grpc
        Source: part 00000
```

<!-- signal: count, 0-86340.000001 s, 1440 values -->
![count](../138/signal-486-count.svg)

```text
          Channel count: OpenRCA metric_service count, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1440 values -->
![mrt](../138/signal-487-mrt.svg)

```text
          Channel mrt: OpenRCA metric_service mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1440 values -->
![rr](../198/signal-474-rr.svg)

```text
          Channel rr: OpenRCA metric_service rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1440 values -->
![sr](../138/signal-489-sr.svg)

```text
          Channel sr: OpenRCA metric_service sr, 0-86340.000001 s.
```

```text
      Source: service=emailservice-grpc
        Source: part 00000
```

<!-- signal: count, 0-86340.000001 s, 1440 values -->
![count](../138/signal-490-count.svg)

```text
          Channel count: OpenRCA metric_service count, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1440 values -->
![mrt](../138/signal-491-mrt.svg)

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
![count](../138/signal-494-count.svg)

```text
          Channel count: OpenRCA metric_service count, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1440 values -->
![mrt](../138/signal-495-mrt.svg)

```text
          Channel mrt: OpenRCA metric_service mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1440 values -->
![rr](../138/signal-496-rr.svg)

```text
          Channel rr: OpenRCA metric_service rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1440 values -->
![sr](../138/signal-497-sr.svg)

```text
          Channel sr: OpenRCA metric_service sr, 0-86340.000001 s.
```

```text
      Source: service=paymentservice-grpc
        Source: part 00000
```

<!-- signal: count, 0-86340.000001 s, 1440 values -->
![count](../138/signal-498-count.svg)

```text
          Channel count: OpenRCA metric_service count, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1440 values -->
![mrt](../138/signal-499-mrt.svg)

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
![count](../138/signal-502-count.svg)

```text
          Channel count: OpenRCA metric_service count, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1440 values -->
![mrt](../138/signal-503-mrt.svg)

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
      Source: service=recommendationservice-grpc
        Source: part 00000
```

<!-- signal: count, 0-86340.000001 s, 1440 values -->
![count](../138/signal-506-count.svg)

```text
          Channel count: OpenRCA metric_service count, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1440 values -->
![mrt](../138/signal-507-mrt.svg)

```text
          Channel mrt: OpenRCA metric_service mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1440 values -->
![rr](../198/signal-474-rr.svg)

```text
          Channel rr: OpenRCA metric_service rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1440 values -->
![sr](../138/signal-509-sr.svg)

```text
          Channel sr: OpenRCA metric_service sr, 0-86340.000001 s.
```

```text
      Source: service=shippingservice-grpc
        Source: part 00000
```

<!-- signal: count, 0-86340.000001 s, 1440 values -->
![count](../138/signal-510-count.svg)

```text
          Channel count: OpenRCA metric_service count, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1440 values -->
![mrt](../138/signal-511-mrt.svg)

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
  Source: traces
    Source: trace_span.csv
      Source: all rows
        Source: part 00000
```

<!-- signal: cmdb_id, 0.361-3825.290001 s, 199739 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 0.361-3825.290001 s.
```

<!-- signal: duration, 0.361-3825.290001 s, 199739 values -->
![duration](../138/signal-515-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 0.361-3825.290001 s.
```

<!-- signal: operation_name, 0.361-3825.290001 s, 199739 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 0.361-3825.290001 s.
```

<!-- signal: parent_span, 0.361-3825.290001 s, 199739 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 0.361-3825.290001 s.
```

<!-- signal: span_id, 0.361-3825.290001 s, 199739 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 0.361-3825.290001 s.
```

<!-- signal: status_code, 0.361-3825.290001 s, 199739 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 0.361-3825.290001 s.
```

<!-- signal: trace_id, 0.361-3825.290001 s, 199739 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 0.361-3825.290001 s.
```

<!-- signal: type, 0.361-3825.290001 s, 199739 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 0.361-3825.290001 s.
```

```text
        Source: part 00001
```

<!-- signal: cmdb_id, 3825.29-5007.289001 s, 62405 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 3825.29-5007.289001 s.
```

<!-- signal: duration, 3825.29-5007.289001 s, 62405 values -->
![duration](../138/signal-523-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 3825.29-5007.289001 s.
```

<!-- signal: operation_name, 3825.29-5007.289001 s, 62405 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 3825.29-5007.289001 s.
```

<!-- signal: parent_span, 3825.29-5007.289001 s, 62405 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 3825.29-5007.289001 s.
```

<!-- signal: span_id, 3825.29-5007.289001 s, 62405 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 3825.29-5007.289001 s.
```

<!-- signal: status_code, 3825.29-5007.289001 s, 62405 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 3825.29-5007.289001 s.
```

<!-- signal: trace_id, 3825.29-5007.289001 s, 62405 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 3825.29-5007.289001 s.
```

<!-- signal: type, 3825.29-5007.289001 s, 62405 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 3825.29-5007.289001 s.
```

```text
        Source: part 00002
```

<!-- signal: cmdb_id, 5007.291-8868.946001 s, 199729 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 5007.291-8868.946001 s.
```

<!-- signal: duration, 5007.291-8868.946001 s, 199729 values -->
![duration](../138/signal-531-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 5007.291-8868.946001 s.
```

<!-- signal: operation_name, 5007.291-8868.946001 s, 199729 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 5007.291-8868.946001 s.
```

<!-- signal: parent_span, 5007.291-8868.946001 s, 199729 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 5007.291-8868.946001 s.
```

<!-- signal: span_id, 5007.291-8868.946001 s, 199729 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 5007.291-8868.946001 s.
```

<!-- signal: status_code, 5007.291-8868.946001 s, 199729 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 5007.291-8868.946001 s.
```

<!-- signal: trace_id, 5007.291-8868.946001 s, 199729 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 5007.291-8868.946001 s.
```

<!-- signal: type, 5007.291-8868.946001 s, 199729 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 5007.291-8868.946001 s.
```

```text
        Source: part 00003
```

<!-- signal: cmdb_id, 8868.946-8868.946001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 8868.946-8868.946001 s.
```

<!-- signal: duration, 8868.946-8868.946001 s, 1 values -->
![duration](../138/signal-539-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 8868.946-8868.946001 s.
```

<!-- signal: operation_name, 8868.946-8868.946001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 8868.946-8868.946001 s.
```

<!-- signal: parent_span, 8868.946-8868.946001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 8868.946-8868.946001 s.
```

<!-- signal: span_id, 8868.946-8868.946001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 8868.946-8868.946001 s.
```

<!-- signal: status_code, 8868.946-8868.946001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 8868.946-8868.946001 s.
```

<!-- signal: trace_id, 8868.946-8868.946001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 8868.946-8868.946001 s.
```

<!-- signal: type, 8868.946-8868.946001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 8868.946-8868.946001 s.
```

```text
        Source: part 00004
```

<!-- signal: cmdb_id, 8868.947-10056.901001 s, 62414 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 8868.947-10056.901001 s.
```

<!-- signal: duration, 8868.947-10056.901001 s, 62414 values -->
![duration](../138/signal-547-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 8868.947-10056.901001 s.
```

<!-- signal: operation_name, 8868.947-10056.901001 s, 62414 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 8868.947-10056.901001 s.
```

<!-- signal: parent_span, 8868.947-10056.901001 s, 62414 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 8868.947-10056.901001 s.
```

<!-- signal: span_id, 8868.947-10056.901001 s, 62414 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 8868.947-10056.901001 s.
```

<!-- signal: status_code, 8868.947-10056.901001 s, 62414 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 8868.947-10056.901001 s.
```

<!-- signal: trace_id, 8868.947-10056.901001 s, 62414 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 8868.947-10056.901001 s.
```

<!-- signal: type, 8868.947-10056.901001 s, 62414 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 8868.947-10056.901001 s.
```

```text
        Source: part 00005
```

<!-- signal: cmdb_id, 10056.901-13890.046001 s, 199725 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 10056.901-13890.046001 s.
```

<!-- signal: duration, 10056.901-13890.046001 s, 199725 values -->
![duration](../138/signal-555-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 10056.901-13890.046001 s.
```

<!-- signal: operation_name, 10056.901-13890.046001 s, 199725 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 10056.901-13890.046001 s.
```

<!-- signal: parent_span, 10056.901-13890.046001 s, 199725 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 10056.901-13890.046001 s.
```

<!-- signal: span_id, 10056.901-13890.046001 s, 199725 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 10056.901-13890.046001 s.
```

<!-- signal: status_code, 10056.901-13890.046001 s, 199725 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 10056.901-13890.046001 s.
```

<!-- signal: trace_id, 10056.901-13890.046001 s, 199725 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 10056.901-13890.046001 s.
```

<!-- signal: type, 10056.901-13890.046001 s, 199725 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 10056.901-13890.046001 s.
```

```text
        Source: part 00006
```

<!-- signal: cmdb_id, 13890.048-13890.121001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 13890.048-13890.121001 s.
```

<!-- signal: duration, 13890.048-13890.121001 s, 4 values -->
![duration](../138/signal-563-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 13890.048-13890.121001 s.
```

<!-- signal: operation_name, 13890.048-13890.121001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 13890.048-13890.121001 s.
```

<!-- signal: parent_span, 13890.048-13890.121001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 13890.048-13890.121001 s.
```

<!-- signal: span_id, 13890.048-13890.121001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 13890.048-13890.121001 s.
```

<!-- signal: status_code, 13890.048-13890.121001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 13890.048-13890.121001 s.
```

<!-- signal: trace_id, 13890.048-13890.121001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 13890.048-13890.121001 s.
```

<!-- signal: type, 13890.048-13890.121001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 13890.048-13890.121001 s.
```

```text
        Source: part 00007
```

<!-- signal: cmdb_id, 13890.122-15090.803001 s, 62415 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 13890.122-15090.803001 s.
```

<!-- signal: duration, 13890.122-15090.803001 s, 62415 values -->
![duration](../138/signal-571-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 13890.122-15090.803001 s.
```

<!-- signal: operation_name, 13890.122-15090.803001 s, 62415 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 13890.122-15090.803001 s.
```

<!-- signal: parent_span, 13890.122-15090.803001 s, 62415 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 13890.122-15090.803001 s.
```

<!-- signal: span_id, 13890.122-15090.803001 s, 62415 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 13890.122-15090.803001 s.
```

<!-- signal: status_code, 13890.122-15090.803001 s, 62415 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 13890.122-15090.803001 s.
```

<!-- signal: trace_id, 13890.122-15090.803001 s, 62415 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 13890.122-15090.803001 s.
```

<!-- signal: type, 13890.122-15090.803001 s, 62415 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 13890.122-15090.803001 s.
```

```text
        Source: part 00008
```

<!-- signal: cmdb_id, 15090.805-18954.880001 s, 199727 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 15090.805-18954.880001 s.
```

<!-- signal: duration, 15090.805-18954.880001 s, 199727 values -->
![duration](../138/signal-579-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 15090.805-18954.880001 s.
```

<!-- signal: operation_name, 15090.805-18954.880001 s, 199727 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 15090.805-18954.880001 s.
```

<!-- signal: parent_span, 15090.805-18954.880001 s, 199727 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 15090.805-18954.880001 s.
```

<!-- signal: span_id, 15090.805-18954.880001 s, 199727 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 15090.805-18954.880001 s.
```

<!-- signal: status_code, 15090.805-18954.880001 s, 199727 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 15090.805-18954.880001 s.
```

<!-- signal: trace_id, 15090.805-18954.880001 s, 199727 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 15090.805-18954.880001 s.
```

<!-- signal: type, 15090.805-18954.880001 s, 199727 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 15090.805-18954.880001 s.
```

```text
        Source: part 00009
```

<!-- signal: cmdb_id, 18954.881-18954.882001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 18954.881-18954.882001 s.
```

<!-- signal: duration, 18954.881-18954.882001 s, 2 values -->
![duration](../138/signal-587-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 18954.881-18954.882001 s.
```

<!-- signal: operation_name, 18954.881-18954.882001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 18954.881-18954.882001 s.
```

<!-- signal: parent_span, 18954.881-18954.882001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 18954.881-18954.882001 s.
```

<!-- signal: span_id, 18954.881-18954.882001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 18954.881-18954.882001 s.
```

<!-- signal: status_code, 18954.881-18954.882001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 18954.881-18954.882001 s.
```

<!-- signal: trace_id, 18954.881-18954.882001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 18954.881-18954.882001 s.
```

<!-- signal: type, 18954.881-18954.882001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 18954.881-18954.882001 s.
```

```text
        Source: part 00010
```

<!-- signal: cmdb_id, 18954.883-20128.599001 s, 62415 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 18954.883-20128.599001 s.
```

<!-- signal: duration, 18954.883-20128.599001 s, 62415 values -->
![duration](../138/signal-595-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 18954.883-20128.599001 s.
```

<!-- signal: operation_name, 18954.883-20128.599001 s, 62415 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 18954.883-20128.599001 s.
```

<!-- signal: parent_span, 18954.883-20128.599001 s, 62415 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 18954.883-20128.599001 s.
```

<!-- signal: span_id, 18954.883-20128.599001 s, 62415 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 18954.883-20128.599001 s.
```

<!-- signal: status_code, 18954.883-20128.599001 s, 62415 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 18954.883-20128.599001 s.
```

<!-- signal: trace_id, 18954.883-20128.599001 s, 62415 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 18954.883-20128.599001 s.
```

<!-- signal: type, 18954.883-20128.599001 s, 62415 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 18954.883-20128.599001 s.
```

```text
        Source: part 00011
```

<!-- signal: cmdb_id, 20130.535-23934.458001 s, 199727 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 20130.535-23934.458001 s.
```

<!-- signal: duration, 20130.535-23934.458001 s, 199727 values -->
![duration](../138/signal-603-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 20130.535-23934.458001 s.
```

<!-- signal: operation_name, 20130.535-23934.458001 s, 199727 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 20130.535-23934.458001 s.
```

<!-- signal: parent_span, 20130.535-23934.458001 s, 199727 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 20130.535-23934.458001 s.
```

<!-- signal: span_id, 20130.535-23934.458001 s, 199727 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 20130.535-23934.458001 s.
```

<!-- signal: status_code, 20130.535-23934.458001 s, 199727 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 20130.535-23934.458001 s.
```

<!-- signal: trace_id, 20130.535-23934.458001 s, 199727 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 20130.535-23934.458001 s.
```

<!-- signal: type, 20130.535-23934.458001 s, 199727 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 20130.535-23934.458001 s.
```

```text
        Source: part 00012
```

<!-- signal: cmdb_id, 23934.458-25118.744001 s, 62417 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 23934.458-25118.744001 s.
```

<!-- signal: duration, 23934.458-25118.744001 s, 62417 values -->
![duration](../138/signal-611-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 23934.458-25118.744001 s.
```

<!-- signal: operation_name, 23934.458-25118.744001 s, 62417 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 23934.458-25118.744001 s.
```

<!-- signal: parent_span, 23934.458-25118.744001 s, 62417 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 23934.458-25118.744001 s.
```

<!-- signal: span_id, 23934.458-25118.744001 s, 62417 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 23934.458-25118.744001 s.
```

<!-- signal: status_code, 23934.458-25118.744001 s, 62417 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 23934.458-25118.744001 s.
```

<!-- signal: trace_id, 23934.458-25118.744001 s, 62417 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 23934.458-25118.744001 s.
```

<!-- signal: type, 23934.458-25118.744001 s, 62417 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 23934.458-25118.744001 s.
```

```text
        Source: part 00013
```

<!-- signal: cmdb_id, 25118.747-28942.575001 s, 199731 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 25118.747-28942.575001 s.
```

<!-- signal: duration, 25118.747-28942.575001 s, 199731 values -->
![duration](../138/signal-619-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 25118.747-28942.575001 s.
```

<!-- signal: operation_name, 25118.747-28942.575001 s, 199731 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 25118.747-28942.575001 s.
```

<!-- signal: parent_span, 25118.747-28942.575001 s, 199731 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 25118.747-28942.575001 s.
```

<!-- signal: span_id, 25118.747-28942.575001 s, 199731 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 25118.747-28942.575001 s.
```

<!-- signal: status_code, 25118.747-28942.575001 s, 199731 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 25118.747-28942.575001 s.
```

<!-- signal: trace_id, 25118.747-28942.575001 s, 199731 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 25118.747-28942.575001 s.
```

<!-- signal: type, 25118.747-28942.575001 s, 199731 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 25118.747-28942.575001 s.
```

```text
        Source: part 00014
```

<!-- signal: cmdb_id, 28942.576-30127.409001 s, 62413 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 28942.576-30127.409001 s.
```

<!-- signal: duration, 28942.576-30127.409001 s, 62413 values -->
![duration](../138/signal-627-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 28942.576-30127.409001 s.
```

<!-- signal: operation_name, 28942.576-30127.409001 s, 62413 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 28942.576-30127.409001 s.
```

<!-- signal: parent_span, 28942.576-30127.409001 s, 62413 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 28942.576-30127.409001 s.
```

<!-- signal: span_id, 28942.576-30127.409001 s, 62413 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 28942.576-30127.409001 s.
```

<!-- signal: status_code, 28942.576-30127.409001 s, 62413 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 28942.576-30127.409001 s.
```

<!-- signal: trace_id, 28942.576-30127.409001 s, 62413 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 28942.576-30127.409001 s.
```

<!-- signal: type, 28942.576-30127.409001 s, 62413 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 28942.576-30127.409001 s.
```

```text
        Source: part 00015
```

<!-- signal: cmdb_id, 30127.409-33970.224001 s, 199714 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 30127.409-33970.224001 s.
```

<!-- signal: duration, 30127.409-33970.224001 s, 199714 values -->
![duration](../138/signal-635-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 30127.409-33970.224001 s.
```

<!-- signal: operation_name, 30127.409-33970.224001 s, 199714 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 30127.409-33970.224001 s.
```

<!-- signal: parent_span, 30127.409-33970.224001 s, 199714 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 30127.409-33970.224001 s.
```

<!-- signal: span_id, 30127.409-33970.224001 s, 199714 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 30127.409-33970.224001 s.
```

<!-- signal: status_code, 30127.409-33970.224001 s, 199714 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 30127.409-33970.224001 s.
```

<!-- signal: trace_id, 30127.409-33970.224001 s, 199714 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 30127.409-33970.224001 s.
```

<!-- signal: type, 30127.409-33970.224001 s, 199714 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 30127.409-33970.224001 s.
```

```text
        Source: part 00016
```

<!-- signal: cmdb_id, 33970.225-34843.401001 s, 62430 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 33970.225-34843.401001 s.
```

<!-- signal: duration, 33970.225-34843.401001 s, 62430 values -->
![duration](../138/signal-643-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 33970.225-34843.401001 s.
```

<!-- signal: operation_name, 33970.225-34843.401001 s, 62430 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 33970.225-34843.401001 s.
```

<!-- signal: parent_span, 33970.225-34843.401001 s, 62430 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 33970.225-34843.401001 s.
```

<!-- signal: span_id, 33970.225-34843.401001 s, 62430 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 33970.225-34843.401001 s.
```

<!-- signal: status_code, 33970.225-34843.401001 s, 62430 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 33970.225-34843.401001 s.
```

<!-- signal: trace_id, 33970.225-34843.401001 s, 62430 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 33970.225-34843.401001 s.
```

<!-- signal: type, 33970.225-34843.401001 s, 62430 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 33970.225-34843.401001 s.
```

```text
        Source: part 00017
```

<!-- signal: cmdb_id, 34843.402-36834.858001 s, 199626 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 34843.402-36834.858001 s.
```

<!-- signal: duration, 34843.402-36834.858001 s, 199626 values -->
![duration](../138/signal-651-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 34843.402-36834.858001 s.
```

<!-- signal: operation_name, 34843.402-36834.858001 s, 199626 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 34843.402-36834.858001 s.
```

<!-- signal: parent_span, 34843.402-36834.858001 s, 199626 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 34843.402-36834.858001 s.
```

<!-- signal: span_id, 34843.402-36834.858001 s, 199626 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 34843.402-36834.858001 s.
```

<!-- signal: status_code, 34843.402-36834.858001 s, 199626 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 34843.402-36834.858001 s.
```

<!-- signal: trace_id, 34843.402-36834.858001 s, 199626 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 34843.402-36834.858001 s.
```

<!-- signal: type, 34843.402-36834.858001 s, 199626 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 34843.402-36834.858001 s.
```

```text
        Source: part 00018
```

<!-- signal: cmdb_id, 36834.86-37349.318001 s, 62518 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 36834.86-37349.318001 s.
```

<!-- signal: duration, 36834.86-37349.318001 s, 62518 values -->
![duration](../138/signal-659-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 36834.86-37349.318001 s.
```

<!-- signal: operation_name, 36834.86-37349.318001 s, 62518 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 36834.86-37349.318001 s.
```

<!-- signal: parent_span, 36834.86-37349.318001 s, 62518 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 36834.86-37349.318001 s.
```

<!-- signal: span_id, 36834.86-37349.318001 s, 62518 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 36834.86-37349.318001 s.
```

<!-- signal: status_code, 36834.86-37349.318001 s, 62518 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 36834.86-37349.318001 s.
```

<!-- signal: trace_id, 36834.86-37349.318001 s, 62518 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 36834.86-37349.318001 s.
```

<!-- signal: type, 36834.86-37349.318001 s, 62518 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 36834.86-37349.318001 s.
```

```text
        Source: part 00019
```

<!-- signal: cmdb_id, 37349.32-38867.862001 s, 199610 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 37349.32-38867.862001 s.
```

<!-- signal: duration, 37349.32-38867.862001 s, 199610 values -->
![duration](../138/signal-667-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 37349.32-38867.862001 s.
```

<!-- signal: operation_name, 37349.32-38867.862001 s, 199610 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 37349.32-38867.862001 s.
```

<!-- signal: parent_span, 37349.32-38867.862001 s, 199610 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 37349.32-38867.862001 s.
```

<!-- signal: span_id, 37349.32-38867.862001 s, 199610 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 37349.32-38867.862001 s.
```

<!-- signal: status_code, 37349.32-38867.862001 s, 199610 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 37349.32-38867.862001 s.
```

<!-- signal: trace_id, 37349.32-38867.862001 s, 199610 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 37349.32-38867.862001 s.
```

<!-- signal: type, 37349.32-38867.862001 s, 199610 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 37349.32-38867.862001 s.
```

```text
        Source: part 00020
```

<!-- signal: cmdb_id, 38867.864-39318.827001 s, 62534 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 38867.864-39318.827001 s.
```

<!-- signal: duration, 38867.864-39318.827001 s, 62534 values -->
![duration](../138/signal-675-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 38867.864-39318.827001 s.
```

<!-- signal: operation_name, 38867.864-39318.827001 s, 62534 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 38867.864-39318.827001 s.
```

<!-- signal: parent_span, 38867.864-39318.827001 s, 62534 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 38867.864-39318.827001 s.
```

<!-- signal: span_id, 38867.864-39318.827001 s, 62534 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 38867.864-39318.827001 s.
```

<!-- signal: status_code, 38867.864-39318.827001 s, 62534 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 38867.864-39318.827001 s.
```

<!-- signal: trace_id, 38867.864-39318.827001 s, 62534 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 38867.864-39318.827001 s.
```

<!-- signal: type, 38867.864-39318.827001 s, 62534 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 38867.864-39318.827001 s.
```

```text
        Source: part 00021
```

<!-- signal: cmdb_id, 39318.827-40648.329001 s, 199595 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 39318.827-40648.329001 s.
```

<!-- signal: duration, 39318.827-40648.329001 s, 199595 values -->
![duration](../138/signal-683-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 39318.827-40648.329001 s.
```

<!-- signal: operation_name, 39318.827-40648.329001 s, 199595 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 39318.827-40648.329001 s.
```

<!-- signal: parent_span, 39318.827-40648.329001 s, 199595 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 39318.827-40648.329001 s.
```

<!-- signal: span_id, 39318.827-40648.329001 s, 199595 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 39318.827-40648.329001 s.
```

<!-- signal: status_code, 39318.827-40648.329001 s, 199595 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 39318.827-40648.329001 s.
```

<!-- signal: trace_id, 39318.827-40648.329001 s, 199595 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 39318.827-40648.329001 s.
```

<!-- signal: type, 39318.827-40648.329001 s, 199595 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 39318.827-40648.329001 s.
```

```text
        Source: part 00022
```

<!-- signal: cmdb_id, 40648.33-41061.161001 s, 62549 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 40648.33-41061.161001 s.
```

<!-- signal: duration, 40648.33-41061.161001 s, 62549 values -->
![duration](../138/signal-691-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 40648.33-41061.161001 s.
```

<!-- signal: operation_name, 40648.33-41061.161001 s, 62549 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 40648.33-41061.161001 s.
```

<!-- signal: parent_span, 40648.33-41061.161001 s, 62549 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 40648.33-41061.161001 s.
```

<!-- signal: span_id, 40648.33-41061.161001 s, 62549 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 40648.33-41061.161001 s.
```

<!-- signal: status_code, 40648.33-41061.161001 s, 62549 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 40648.33-41061.161001 s.
```

<!-- signal: trace_id, 40648.33-41061.161001 s, 62549 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 40648.33-41061.161001 s.
```

<!-- signal: type, 40648.33-41061.161001 s, 62549 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 40648.33-41061.161001 s.
```

```text
        Source: part 00023
```

<!-- signal: cmdb_id, 41061.162-42439.655001 s, 199634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 41061.162-42439.655001 s.
```

<!-- signal: duration, 41061.162-42439.655001 s, 199634 values -->
![duration](../138/signal-699-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 41061.162-42439.655001 s.
```

<!-- signal: operation_name, 41061.162-42439.655001 s, 199634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 41061.162-42439.655001 s.
```

<!-- signal: parent_span, 41061.162-42439.655001 s, 199634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 41061.162-42439.655001 s.
```

<!-- signal: span_id, 41061.162-42439.655001 s, 199634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 41061.162-42439.655001 s.
```

<!-- signal: status_code, 41061.162-42439.655001 s, 199634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 41061.162-42439.655001 s.
```

<!-- signal: trace_id, 41061.162-42439.655001 s, 199634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 41061.162-42439.655001 s.
```

<!-- signal: type, 41061.162-42439.655001 s, 199634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 41061.162-42439.655001 s.
```

```text
        Source: part 00024
```

<!-- signal: cmdb_id, 42439.655-42840.702001 s, 62510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 42439.655-42840.702001 s.
```

<!-- signal: duration, 42439.655-42840.702001 s, 62510 values -->
![duration](../138/signal-707-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 42439.655-42840.702001 s.
```

<!-- signal: operation_name, 42439.655-42840.702001 s, 62510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 42439.655-42840.702001 s.
```

<!-- signal: parent_span, 42439.655-42840.702001 s, 62510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 42439.655-42840.702001 s.
```

<!-- signal: span_id, 42439.655-42840.702001 s, 62510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 42439.655-42840.702001 s.
```

<!-- signal: status_code, 42439.655-42840.702001 s, 62510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 42439.655-42840.702001 s.
```

<!-- signal: trace_id, 42439.655-42840.702001 s, 62510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 42439.655-42840.702001 s.
```

<!-- signal: type, 42439.655-42840.702001 s, 62510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 42439.655-42840.702001 s.
```

```text
        Source: part 00025
```

<!-- signal: cmdb_id, 42840.708-44094.450001 s, 199592 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 42840.708-44094.450001 s.
```

<!-- signal: duration, 42840.708-44094.450001 s, 199592 values -->
![duration](../138/signal-715-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 42840.708-44094.450001 s.
```

<!-- signal: operation_name, 42840.708-44094.450001 s, 199592 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 42840.708-44094.450001 s.
```

<!-- signal: parent_span, 42840.708-44094.450001 s, 199592 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 42840.708-44094.450001 s.
```

<!-- signal: span_id, 42840.708-44094.450001 s, 199592 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 42840.708-44094.450001 s.
```

<!-- signal: status_code, 42840.708-44094.450001 s, 199592 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 42840.708-44094.450001 s.
```

<!-- signal: trace_id, 42840.708-44094.450001 s, 199592 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 42840.708-44094.450001 s.
```

<!-- signal: type, 42840.708-44094.450001 s, 199592 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 42840.708-44094.450001 s.
```

```text
        Source: part 00026
```

<!-- signal: cmdb_id, 44094.456-44094.456001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 44094.456-44094.456001 s.
```

<!-- signal: duration, 44094.456-44094.456001 s, 1 values -->
![duration](../138/signal-723-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 44094.456-44094.456001 s.
```

<!-- signal: operation_name, 44094.456-44094.456001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 44094.456-44094.456001 s.
```

<!-- signal: parent_span, 44094.456-44094.456001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 44094.456-44094.456001 s.
```

<!-- signal: span_id, 44094.456-44094.456001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 44094.456-44094.456001 s.
```

<!-- signal: status_code, 44094.456-44094.456001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 44094.456-44094.456001 s.
```

<!-- signal: trace_id, 44094.456-44094.456001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 44094.456-44094.456001 s.
```

<!-- signal: type, 44094.456-44094.456001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 44094.456-44094.456001 s.
```

```text
        Source: part 00027
```

<!-- signal: cmdb_id, 44094.457-44489.311001 s, 62551 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 44094.457-44489.311001 s.
```

<!-- signal: duration, 44094.457-44489.311001 s, 62551 values -->
![duration](../138/signal-731-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 44094.457-44489.311001 s.
```

<!-- signal: operation_name, 44094.457-44489.311001 s, 62551 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 44094.457-44489.311001 s.
```

<!-- signal: parent_span, 44094.457-44489.311001 s, 62551 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 44094.457-44489.311001 s.
```

<!-- signal: span_id, 44094.457-44489.311001 s, 62551 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 44094.457-44489.311001 s.
```

<!-- signal: status_code, 44094.457-44489.311001 s, 62551 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 44094.457-44489.311001 s.
```

<!-- signal: trace_id, 44094.457-44489.311001 s, 62551 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 44094.457-44489.311001 s.
```

<!-- signal: type, 44094.457-44489.311001 s, 62551 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 44094.457-44489.311001 s.
```

```text
        Source: part 00028
```

<!-- signal: cmdb_id, 44489.312-45723.552001 s, 199587 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 44489.312-45723.552001 s.
```

<!-- signal: duration, 44489.312-45723.552001 s, 199587 values -->
![duration](../138/signal-739-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 44489.312-45723.552001 s.
```

<!-- signal: operation_name, 44489.312-45723.552001 s, 199587 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 44489.312-45723.552001 s.
```

<!-- signal: parent_span, 44489.312-45723.552001 s, 199587 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 44489.312-45723.552001 s.
```

<!-- signal: span_id, 44489.312-45723.552001 s, 199587 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 44489.312-45723.552001 s.
```

<!-- signal: status_code, 44489.312-45723.552001 s, 199587 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 44489.312-45723.552001 s.
```

<!-- signal: trace_id, 44489.312-45723.552001 s, 199587 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 44489.312-45723.552001 s.
```

<!-- signal: type, 44489.312-45723.552001 s, 199587 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 44489.312-45723.552001 s.
```

```text
        Source: part 00029
```

<!-- signal: cmdb_id, 45723.552-46113.103001 s, 62557 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 45723.552-46113.103001 s.
```

<!-- signal: duration, 45723.552-46113.103001 s, 62557 values -->
![duration](../138/signal-747-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 45723.552-46113.103001 s.
```

<!-- signal: operation_name, 45723.552-46113.103001 s, 62557 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 45723.552-46113.103001 s.
```

<!-- signal: parent_span, 45723.552-46113.103001 s, 62557 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 45723.552-46113.103001 s.
```

<!-- signal: span_id, 45723.552-46113.103001 s, 62557 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 45723.552-46113.103001 s.
```

<!-- signal: status_code, 45723.552-46113.103001 s, 62557 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 45723.552-46113.103001 s.
```

<!-- signal: trace_id, 45723.552-46113.103001 s, 62557 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 45723.552-46113.103001 s.
```

<!-- signal: type, 45723.552-46113.103001 s, 62557 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 45723.552-46113.103001 s.
```

```text
        Source: part 00030
```

<!-- signal: cmdb_id, 46113.104-47373.121001 s, 199603 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 46113.104-47373.121001 s.
```

<!-- signal: duration, 46113.104-47373.121001 s, 199603 values -->
![duration](../138/signal-755-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 46113.104-47373.121001 s.
```

<!-- signal: operation_name, 46113.104-47373.121001 s, 199603 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 46113.104-47373.121001 s.
```

<!-- signal: parent_span, 46113.104-47373.121001 s, 199603 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 46113.104-47373.121001 s.
```

<!-- signal: span_id, 46113.104-47373.121001 s, 199603 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 46113.104-47373.121001 s.
```

<!-- signal: status_code, 46113.104-47373.121001 s, 199603 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 46113.104-47373.121001 s.
```

<!-- signal: trace_id, 46113.104-47373.121001 s, 199603 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 46113.104-47373.121001 s.
```

<!-- signal: type, 46113.104-47373.121001 s, 199603 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 46113.104-47373.121001 s.
```

```text
        Source: part 00031
```

<!-- signal: cmdb_id, 47373.124-47373.128001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 47373.124-47373.128001 s.
```

<!-- signal: duration, 47373.124-47373.128001 s, 3 values -->
![duration](../138/signal-763-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 47373.124-47373.128001 s.
```

<!-- signal: operation_name, 47373.124-47373.128001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 47373.124-47373.128001 s.
```

<!-- signal: parent_span, 47373.124-47373.128001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 47373.124-47373.128001 s.
```

<!-- signal: span_id, 47373.124-47373.128001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 47373.124-47373.128001 s.
```

<!-- signal: status_code, 47373.124-47373.128001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 47373.124-47373.128001 s.
```

<!-- signal: trace_id, 47373.124-47373.128001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 47373.124-47373.128001 s.
```

<!-- signal: type, 47373.124-47373.128001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 47373.124-47373.128001 s.
```

```text
        Source: part 00032
```

<!-- signal: cmdb_id, 47373.129-47773.048001 s, 62538 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 47373.129-47773.048001 s.
```

<!-- signal: duration, 47373.129-47773.048001 s, 62538 values -->
![duration](../138/signal-771-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 47373.129-47773.048001 s.
```

<!-- signal: operation_name, 47373.129-47773.048001 s, 62538 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 47373.129-47773.048001 s.
```

<!-- signal: parent_span, 47373.129-47773.048001 s, 62538 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 47373.129-47773.048001 s.
```

<!-- signal: span_id, 47373.129-47773.048001 s, 62538 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 47373.129-47773.048001 s.
```

<!-- signal: status_code, 47373.129-47773.048001 s, 62538 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 47373.129-47773.048001 s.
```

<!-- signal: trace_id, 47373.129-47773.048001 s, 62538 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 47373.129-47773.048001 s.
```

<!-- signal: type, 47373.129-47773.048001 s, 62538 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 47373.129-47773.048001 s.
```

```text
        Source: part 00033
```

<!-- signal: cmdb_id, 47773.048-49048.518001 s, 199612 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 47773.048-49048.518001 s.
```

<!-- signal: duration, 47773.048-49048.518001 s, 199612 values -->
![duration](../138/signal-779-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 47773.048-49048.518001 s.
```

<!-- signal: operation_name, 47773.048-49048.518001 s, 199612 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 47773.048-49048.518001 s.
```

<!-- signal: parent_span, 47773.048-49048.518001 s, 199612 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 47773.048-49048.518001 s.
```

<!-- signal: span_id, 47773.048-49048.518001 s, 199612 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 47773.048-49048.518001 s.
```

<!-- signal: status_code, 47773.048-49048.518001 s, 199612 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 47773.048-49048.518001 s.
```

<!-- signal: trace_id, 47773.048-49048.518001 s, 199612 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 47773.048-49048.518001 s.
```

<!-- signal: type, 47773.048-49048.518001 s, 199612 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 47773.048-49048.518001 s.
```

```text
        Source: part 00034
```

<!-- signal: cmdb_id, 49048.52-49048.520001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 49048.52-49048.520001 s.
```

<!-- signal: duration, 49048.52-49048.520001 s, 2 values -->
![duration](../138/signal-787-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 49048.52-49048.520001 s.
```

<!-- signal: operation_name, 49048.52-49048.520001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 49048.52-49048.520001 s.
```

<!-- signal: parent_span, 49048.52-49048.520001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 49048.52-49048.520001 s.
```

<!-- signal: span_id, 49048.52-49048.520001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 49048.52-49048.520001 s.
```

<!-- signal: status_code, 49048.52-49048.520001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 49048.52-49048.520001 s.
```

<!-- signal: trace_id, 49048.52-49048.520001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 49048.52-49048.520001 s.
```

<!-- signal: type, 49048.52-49048.520001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 49048.52-49048.520001 s.
```

```text
        Source: part 00035
```

<!-- signal: cmdb_id, 49048.522-49453.942001 s, 62530 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 49048.522-49453.942001 s.
```

<!-- signal: duration, 49048.522-49453.942001 s, 62530 values -->
![duration](../138/signal-795-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 49048.522-49453.942001 s.
```

<!-- signal: operation_name, 49048.522-49453.942001 s, 62530 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 49048.522-49453.942001 s.
```

<!-- signal: parent_span, 49048.522-49453.942001 s, 62530 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 49048.522-49453.942001 s.
```

<!-- signal: span_id, 49048.522-49453.942001 s, 62530 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 49048.522-49453.942001 s.
```

<!-- signal: status_code, 49048.522-49453.942001 s, 62530 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 49048.522-49453.942001 s.
```

<!-- signal: trace_id, 49048.522-49453.942001 s, 62530 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 49048.522-49453.942001 s.
```

<!-- signal: type, 49048.522-49453.942001 s, 62530 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 49048.522-49453.942001 s.
```

```text
        Source: part 00036
```

<!-- signal: cmdb_id, 49453.943-50732.701001 s, 199615 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 49453.943-50732.701001 s.
```

<!-- signal: duration, 49453.943-50732.701001 s, 199615 values -->
![duration](../138/signal-803-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 49453.943-50732.701001 s.
```

<!-- signal: operation_name, 49453.943-50732.701001 s, 199615 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 49453.943-50732.701001 s.
```

<!-- signal: parent_span, 49453.943-50732.701001 s, 199615 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 49453.943-50732.701001 s.
```

<!-- signal: span_id, 49453.943-50732.701001 s, 199615 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 49453.943-50732.701001 s.
```

<!-- signal: status_code, 49453.943-50732.701001 s, 199615 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 49453.943-50732.701001 s.
```

<!-- signal: trace_id, 49453.943-50732.701001 s, 199615 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 49453.943-50732.701001 s.
```

<!-- signal: type, 49453.943-50732.701001 s, 199615 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 49453.943-50732.701001 s.
```

```text
        Source: part 00037
```

<!-- signal: cmdb_id, 50732.701-51135.258001 s, 62529 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 50732.701-51135.258001 s.
```

<!-- signal: duration, 50732.701-51135.258001 s, 62529 values -->
![duration](../138/signal-811-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 50732.701-51135.258001 s.
```

<!-- signal: operation_name, 50732.701-51135.258001 s, 62529 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 50732.701-51135.258001 s.
```

<!-- signal: parent_span, 50732.701-51135.258001 s, 62529 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 50732.701-51135.258001 s.
```

<!-- signal: span_id, 50732.701-51135.258001 s, 62529 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 50732.701-51135.258001 s.
```

<!-- signal: status_code, 50732.701-51135.258001 s, 62529 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 50732.701-51135.258001 s.
```

<!-- signal: trace_id, 50732.701-51135.258001 s, 62529 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 50732.701-51135.258001 s.
```

<!-- signal: type, 50732.701-51135.258001 s, 62529 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 50732.701-51135.258001 s.
```

```text
        Source: part 00038
```

<!-- signal: cmdb_id, 51135.262-52423.029001 s, 199600 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 51135.262-52423.029001 s.
```

<!-- signal: duration, 51135.262-52423.029001 s, 199600 values -->
![duration](../138/signal-819-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 51135.262-52423.029001 s.
```

<!-- signal: operation_name, 51135.262-52423.029001 s, 199600 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 51135.262-52423.029001 s.
```

<!-- signal: parent_span, 51135.262-52423.029001 s, 199600 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 51135.262-52423.029001 s.
```

<!-- signal: span_id, 51135.262-52423.029001 s, 199600 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 51135.262-52423.029001 s.
```

<!-- signal: status_code, 51135.262-52423.029001 s, 199600 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 51135.262-52423.029001 s.
```

<!-- signal: trace_id, 51135.262-52423.029001 s, 199600 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 51135.262-52423.029001 s.
```

<!-- signal: type, 51135.262-52423.029001 s, 199600 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 51135.262-52423.029001 s.
```

```text
        Source: part 00039
```

<!-- signal: cmdb_id, 52423.029-52423.034001 s, 11 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 52423.029-52423.034001 s.
```

<!-- signal: duration, 52423.029-52423.034001 s, 11 values -->
![duration](../138/signal-827-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 52423.029-52423.034001 s.
```

<!-- signal: operation_name, 52423.029-52423.034001 s, 11 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 52423.029-52423.034001 s.
```

<!-- signal: parent_span, 52423.029-52423.034001 s, 11 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 52423.029-52423.034001 s.
```

<!-- signal: span_id, 52423.029-52423.034001 s, 11 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 52423.029-52423.034001 s.
```

<!-- signal: status_code, 52423.029-52423.034001 s, 11 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 52423.029-52423.034001 s.
```

<!-- signal: trace_id, 52423.029-52423.034001 s, 11 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 52423.029-52423.034001 s.
```

<!-- signal: type, 52423.029-52423.034001 s, 11 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 52423.029-52423.034001 s.
```

```text
        Source: part 00040
```

<!-- signal: cmdb_id, 52423.034-52823.875001 s, 62533 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 52423.034-52823.875001 s.
```

<!-- signal: duration, 52423.034-52823.875001 s, 62533 values -->
![duration](../138/signal-835-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 52423.034-52823.875001 s.
```

<!-- signal: operation_name, 52423.034-52823.875001 s, 62533 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 52423.034-52823.875001 s.
```

<!-- signal: parent_span, 52423.034-52823.875001 s, 62533 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 52423.034-52823.875001 s.
```

<!-- signal: span_id, 52423.034-52823.875001 s, 62533 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 52423.034-52823.875001 s.
```

<!-- signal: status_code, 52423.034-52823.875001 s, 62533 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 52423.034-52823.875001 s.
```

<!-- signal: trace_id, 52423.034-52823.875001 s, 62533 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 52423.034-52823.875001 s.
```

<!-- signal: type, 52423.034-52823.875001 s, 62533 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 52423.034-52823.875001 s.
```

```text
        Source: part 00041
```

<!-- signal: cmdb_id, 52823.876-54095.155001 s, 199607 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 52823.876-54095.155001 s.
```

<!-- signal: duration, 52823.876-54095.155001 s, 199607 values -->
![duration](../138/signal-843-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 52823.876-54095.155001 s.
```

<!-- signal: operation_name, 52823.876-54095.155001 s, 199607 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 52823.876-54095.155001 s.
```

<!-- signal: parent_span, 52823.876-54095.155001 s, 199607 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 52823.876-54095.155001 s.
```

<!-- signal: span_id, 52823.876-54095.155001 s, 199607 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 52823.876-54095.155001 s.
```

<!-- signal: status_code, 52823.876-54095.155001 s, 199607 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 52823.876-54095.155001 s.
```

<!-- signal: trace_id, 52823.876-54095.155001 s, 199607 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 52823.876-54095.155001 s.
```

<!-- signal: type, 52823.876-54095.155001 s, 199607 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 52823.876-54095.155001 s.
```

```text
        Source: part 00042
```

<!-- signal: cmdb_id, 54095.156-54490.783001 s, 62537 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 54095.156-54490.783001 s.
```

<!-- signal: duration, 54095.156-54490.783001 s, 62537 values -->
![duration](../138/signal-851-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 54095.156-54490.783001 s.
```

<!-- signal: operation_name, 54095.156-54490.783001 s, 62537 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 54095.156-54490.783001 s.
```

<!-- signal: parent_span, 54095.156-54490.783001 s, 62537 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 54095.156-54490.783001 s.
```

<!-- signal: span_id, 54095.156-54490.783001 s, 62537 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 54095.156-54490.783001 s.
```

<!-- signal: status_code, 54095.156-54490.783001 s, 62537 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 54095.156-54490.783001 s.
```

<!-- signal: trace_id, 54095.156-54490.783001 s, 62537 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 54095.156-54490.783001 s.
```

<!-- signal: type, 54095.156-54490.783001 s, 62537 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 54095.156-54490.783001 s.
```

```text
        Source: part 00043
```

<!-- signal: cmdb_id, 54491.324-55786.291001 s, 199609 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 54491.324-55786.291001 s.
```

<!-- signal: duration, 54491.324-55786.291001 s, 199609 values -->
![duration](../138/signal-859-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 54491.324-55786.291001 s.
```

<!-- signal: operation_name, 54491.324-55786.291001 s, 199609 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 54491.324-55786.291001 s.
```

<!-- signal: parent_span, 54491.324-55786.291001 s, 199609 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 54491.324-55786.291001 s.
```

<!-- signal: span_id, 54491.324-55786.291001 s, 199609 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 54491.324-55786.291001 s.
```

<!-- signal: status_code, 54491.324-55786.291001 s, 199609 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 54491.324-55786.291001 s.
```

<!-- signal: trace_id, 54491.324-55786.291001 s, 199609 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 54491.324-55786.291001 s.
```

<!-- signal: type, 54491.324-55786.291001 s, 199609 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 54491.324-55786.291001 s.
```

```text
        Source: part 00044
```

<!-- signal: cmdb_id, 55786.292-56177.134001 s, 62535 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 55786.292-56177.134001 s.
```

<!-- signal: duration, 55786.292-56177.134001 s, 62535 values -->
![duration](../138/signal-867-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 55786.292-56177.134001 s.
```

<!-- signal: operation_name, 55786.292-56177.134001 s, 62535 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 55786.292-56177.134001 s.
```

<!-- signal: parent_span, 55786.292-56177.134001 s, 62535 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 55786.292-56177.134001 s.
```

<!-- signal: span_id, 55786.292-56177.134001 s, 62535 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 55786.292-56177.134001 s.
```

<!-- signal: status_code, 55786.292-56177.134001 s, 62535 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 55786.292-56177.134001 s.
```

<!-- signal: trace_id, 55786.292-56177.134001 s, 62535 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 55786.292-56177.134001 s.
```

<!-- signal: type, 55786.292-56177.134001 s, 62535 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 55786.292-56177.134001 s.
```

```text
        Source: part 00045
```

<!-- signal: cmdb_id, 56177.134-57455.296001 s, 199615 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 56177.134-57455.296001 s.
```

<!-- signal: duration, 56177.134-57455.296001 s, 199615 values -->
![duration](../138/signal-875-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 56177.134-57455.296001 s.
```

<!-- signal: operation_name, 56177.134-57455.296001 s, 199615 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 56177.134-57455.296001 s.
```

<!-- signal: parent_span, 56177.134-57455.296001 s, 199615 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 56177.134-57455.296001 s.
```

<!-- signal: span_id, 56177.134-57455.296001 s, 199615 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 56177.134-57455.296001 s.
```

<!-- signal: status_code, 56177.134-57455.296001 s, 199615 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 56177.134-57455.296001 s.
```

<!-- signal: trace_id, 56177.134-57455.296001 s, 199615 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 56177.134-57455.296001 s.
```

<!-- signal: type, 56177.134-57455.296001 s, 199615 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 56177.134-57455.296001 s.
```

```text
        Source: part 00046
```

<!-- signal: cmdb_id, 57455.298-57847.361001 s, 62529 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 57455.298-57847.361001 s.
```

<!-- signal: duration, 57455.298-57847.361001 s, 62529 values -->
![duration](../138/signal-883-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 57455.298-57847.361001 s.
```

<!-- signal: operation_name, 57455.298-57847.361001 s, 62529 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 57455.298-57847.361001 s.
```

<!-- signal: parent_span, 57455.298-57847.361001 s, 62529 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 57455.298-57847.361001 s.
```

<!-- signal: span_id, 57455.298-57847.361001 s, 62529 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 57455.298-57847.361001 s.
```

<!-- signal: status_code, 57455.298-57847.361001 s, 62529 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 57455.298-57847.361001 s.
```

<!-- signal: trace_id, 57455.298-57847.361001 s, 62529 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 57455.298-57847.361001 s.
```

<!-- signal: type, 57455.298-57847.361001 s, 62529 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 57455.298-57847.361001 s.
```

```text
        Source: part 00047
```

<!-- signal: cmdb_id, 57847.362-59068.744001 s, 199619 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 57847.362-59068.744001 s.
```

<!-- signal: duration, 57847.362-59068.744001 s, 199619 values -->
![duration](../138/signal-891-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 57847.362-59068.744001 s.
```

<!-- signal: operation_name, 57847.362-59068.744001 s, 199619 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 57847.362-59068.744001 s.
```

<!-- signal: parent_span, 57847.362-59068.744001 s, 199619 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 57847.362-59068.744001 s.
```

<!-- signal: span_id, 57847.362-59068.744001 s, 199619 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 57847.362-59068.744001 s.
```

<!-- signal: status_code, 57847.362-59068.744001 s, 199619 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 57847.362-59068.744001 s.
```

<!-- signal: trace_id, 57847.362-59068.744001 s, 199619 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 57847.362-59068.744001 s.
```

<!-- signal: type, 57847.362-59068.744001 s, 199619 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 57847.362-59068.744001 s.
```

```text
        Source: part 00048
```

<!-- signal: cmdb_id, 59068.749-59068.830001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 59068.749-59068.830001 s.
```

<!-- signal: duration, 59068.749-59068.830001 s, 3 values -->
![duration](../138/signal-899-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 59068.749-59068.830001 s.
```

<!-- signal: operation_name, 59068.749-59068.830001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 59068.749-59068.830001 s.
```

<!-- signal: parent_span, 59068.749-59068.830001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 59068.749-59068.830001 s.
```

<!-- signal: span_id, 59068.749-59068.830001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 59068.749-59068.830001 s.
```

<!-- signal: status_code, 59068.749-59068.830001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 59068.749-59068.830001 s.
```

<!-- signal: trace_id, 59068.749-59068.830001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 59068.749-59068.830001 s.
```

<!-- signal: type, 59068.749-59068.830001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 59068.749-59068.830001 s.
```

```text
        Source: part 00049
```

<!-- signal: cmdb_id, 59068.83-59439.675001 s, 62522 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 59068.83-59439.675001 s.
```

<!-- signal: duration, 59068.83-59439.675001 s, 62522 values -->
![duration](../138/signal-907-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 59068.83-59439.675001 s.
```

<!-- signal: operation_name, 59068.83-59439.675001 s, 62522 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 59068.83-59439.675001 s.
```

<!-- signal: parent_span, 59068.83-59439.675001 s, 62522 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 59068.83-59439.675001 s.
```

<!-- signal: span_id, 59068.83-59439.675001 s, 62522 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 59068.83-59439.675001 s.
```

<!-- signal: status_code, 59068.83-59439.675001 s, 62522 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 59068.83-59439.675001 s.
```

<!-- signal: trace_id, 59068.83-59439.675001 s, 62522 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 59068.83-59439.675001 s.
```

<!-- signal: type, 59068.83-59439.675001 s, 62522 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 59068.83-59439.675001 s.
```

```text
        Source: part 00050
```

<!-- signal: cmdb_id, 59439.675-60759.181001 s, 199132 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 59439.675-60759.181001 s.
```

<!-- signal: duration, 59439.675-60759.181001 s, 199132 values -->
![duration](../138/signal-915-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 59439.675-60759.181001 s.
```

<!-- signal: operation_name, 59439.675-60759.181001 s, 199132 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 59439.675-60759.181001 s.
```

<!-- signal: parent_span, 59439.675-60759.181001 s, 199132 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 59439.675-60759.181001 s.
```

<!-- signal: span_id, 59439.675-60759.181001 s, 199132 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 59439.675-60759.181001 s.
```

<!-- signal: status_code, 59439.675-60759.181001 s, 199132 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 59439.675-60759.181001 s.
```

<!-- signal: trace_id, 59439.675-60759.181001 s, 199132 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 59439.675-60759.181001 s.
```

<!-- signal: type, 59439.675-60759.181001 s, 199132 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 59439.675-60759.181001 s.
```

```text
        Source: part 00051
```

<!-- signal: cmdb_id, 60759.182-61129.907001 s, 63012 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 60759.182-61129.907001 s.
```

<!-- signal: duration, 60759.182-61129.907001 s, 63012 values -->
![duration](../138/signal-923-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 60759.182-61129.907001 s.
```

<!-- signal: operation_name, 60759.182-61129.907001 s, 63012 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 60759.182-61129.907001 s.
```

<!-- signal: parent_span, 60759.182-61129.907001 s, 63012 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 60759.182-61129.907001 s.
```

<!-- signal: span_id, 60759.182-61129.907001 s, 63012 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 60759.182-61129.907001 s.
```

<!-- signal: status_code, 60759.182-61129.907001 s, 63012 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 60759.182-61129.907001 s.
```

<!-- signal: trace_id, 60759.182-61129.907001 s, 63012 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 60759.182-61129.907001 s.
```

<!-- signal: type, 60759.182-61129.907001 s, 63012 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 60759.182-61129.907001 s.
```

```text
        Source: part 00052
```

<!-- signal: cmdb_id, 61129.908-62261.775001 s, 199095 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 61129.908-62261.775001 s.
```

<!-- signal: duration, 61129.908-62261.775001 s, 199095 values -->
![duration](../138/signal-931-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 61129.908-62261.775001 s.
```

<!-- signal: operation_name, 61129.908-62261.775001 s, 199095 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 61129.908-62261.775001 s.
```

<!-- signal: parent_span, 61129.908-62261.775001 s, 199095 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 61129.908-62261.775001 s.
```

<!-- signal: span_id, 61129.908-62261.775001 s, 199095 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 61129.908-62261.775001 s.
```

<!-- signal: status_code, 61129.908-62261.775001 s, 199095 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 61129.908-62261.775001 s.
```

<!-- signal: trace_id, 61129.908-62261.775001 s, 199095 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 61129.908-62261.775001 s.
```

<!-- signal: type, 61129.908-62261.775001 s, 199095 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 61129.908-62261.775001 s.
```

```text
        Source: part 00053
```

<!-- signal: cmdb_id, 62261.776-62261.781001 s, 5 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 62261.776-62261.781001 s.
```

<!-- signal: duration, 62261.776-62261.781001 s, 5 values -->
![duration](../138/signal-939-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 62261.776-62261.781001 s.
```

<!-- signal: operation_name, 62261.776-62261.781001 s, 5 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 62261.776-62261.781001 s.
```

<!-- signal: parent_span, 62261.776-62261.781001 s, 5 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 62261.776-62261.781001 s.
```

<!-- signal: span_id, 62261.776-62261.781001 s, 5 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 62261.776-62261.781001 s.
```

<!-- signal: status_code, 62261.776-62261.781001 s, 5 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 62261.776-62261.781001 s.
```

<!-- signal: trace_id, 62261.776-62261.781001 s, 5 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 62261.776-62261.781001 s.
```

<!-- signal: type, 62261.776-62261.781001 s, 5 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 62261.776-62261.781001 s.
```

```text
        Source: part 00054
```

<!-- signal: cmdb_id, 62261.785-62618.126001 s, 63044 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 62261.785-62618.126001 s.
```

<!-- signal: duration, 62261.785-62618.126001 s, 63044 values -->
![duration](../138/signal-947-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 62261.785-62618.126001 s.
```

<!-- signal: operation_name, 62261.785-62618.126001 s, 63044 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 62261.785-62618.126001 s.
```

<!-- signal: parent_span, 62261.785-62618.126001 s, 63044 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 62261.785-62618.126001 s.
```

<!-- signal: span_id, 62261.785-62618.126001 s, 63044 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 62261.785-62618.126001 s.
```

<!-- signal: status_code, 62261.785-62618.126001 s, 63044 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 62261.785-62618.126001 s.
```

<!-- signal: trace_id, 62261.785-62618.126001 s, 63044 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 62261.785-62618.126001 s.
```

<!-- signal: type, 62261.785-62618.126001 s, 63044 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 62261.785-62618.126001 s.
```

```text
        Source: part 00055
```

<!-- signal: cmdb_id, 62618.128-63702.256001 s, 199124 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 62618.128-63702.256001 s.
```

<!-- signal: duration, 62618.128-63702.256001 s, 199124 values -->
![duration](../138/signal-955-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 62618.128-63702.256001 s.
```

<!-- signal: operation_name, 62618.128-63702.256001 s, 199124 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 62618.128-63702.256001 s.
```

<!-- signal: parent_span, 62618.128-63702.256001 s, 199124 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 62618.128-63702.256001 s.
```

<!-- signal: span_id, 62618.128-63702.256001 s, 199124 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 62618.128-63702.256001 s.
```

<!-- signal: status_code, 62618.128-63702.256001 s, 199124 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 62618.128-63702.256001 s.
```

<!-- signal: trace_id, 62618.128-63702.256001 s, 199124 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 62618.128-63702.256001 s.
```

<!-- signal: type, 62618.128-63702.256001 s, 199124 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 62618.128-63702.256001 s.
```

```text
        Source: part 00056
```

<!-- signal: cmdb_id, 63702.257-64044.720001 s, 63020 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 63702.257-64044.720001 s.
```

<!-- signal: duration, 63702.257-64044.720001 s, 63020 values -->
![duration](../138/signal-963-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 63702.257-64044.720001 s.
```

<!-- signal: operation_name, 63702.257-64044.720001 s, 63020 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 63702.257-64044.720001 s.
```

<!-- signal: parent_span, 63702.257-64044.720001 s, 63020 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 63702.257-64044.720001 s.
```

<!-- signal: span_id, 63702.257-64044.720001 s, 63020 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 63702.257-64044.720001 s.
```

<!-- signal: status_code, 63702.257-64044.720001 s, 63020 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 63702.257-64044.720001 s.
```

<!-- signal: trace_id, 63702.257-64044.720001 s, 63020 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 63702.257-64044.720001 s.
```

<!-- signal: type, 63702.257-64044.720001 s, 63020 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 63702.257-64044.720001 s.
```

```text
        Source: part 00057
```

<!-- signal: cmdb_id, 64044.72-65105.069001 s, 199136 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 64044.72-65105.069001 s.
```

<!-- signal: duration, 64044.72-65105.069001 s, 199136 values -->
![duration](../138/signal-971-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 64044.72-65105.069001 s.
```

<!-- signal: operation_name, 64044.72-65105.069001 s, 199136 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 64044.72-65105.069001 s.
```

<!-- signal: parent_span, 64044.72-65105.069001 s, 199136 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 64044.72-65105.069001 s.
```

<!-- signal: span_id, 64044.72-65105.069001 s, 199136 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 64044.72-65105.069001 s.
```

<!-- signal: status_code, 64044.72-65105.069001 s, 199136 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 64044.72-65105.069001 s.
```

<!-- signal: trace_id, 64044.72-65105.069001 s, 199136 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 64044.72-65105.069001 s.
```

<!-- signal: type, 64044.72-65105.069001 s, 199136 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 64044.72-65105.069001 s.
```

```text
        Source: part 00058
```

<!-- signal: cmdb_id, 65105.071-65440.008001 s, 63008 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 65105.071-65440.008001 s.
```

<!-- signal: duration, 65105.071-65440.008001 s, 63008 values -->
![duration](../138/signal-979-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 65105.071-65440.008001 s.
```

<!-- signal: operation_name, 65105.071-65440.008001 s, 63008 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 65105.071-65440.008001 s.
```

<!-- signal: parent_span, 65105.071-65440.008001 s, 63008 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 65105.071-65440.008001 s.
```

<!-- signal: span_id, 65105.071-65440.008001 s, 63008 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 65105.071-65440.008001 s.
```

<!-- signal: status_code, 65105.071-65440.008001 s, 63008 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 65105.071-65440.008001 s.
```

<!-- signal: trace_id, 65105.071-65440.008001 s, 63008 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 65105.071-65440.008001 s.
```

<!-- signal: type, 65105.071-65440.008001 s, 63008 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 65105.071-65440.008001 s.
```

```text
        Source: part 00059
```

<!-- signal: cmdb_id, 65440.01-66465.015001 s, 199150 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 65440.01-66465.015001 s.
```

<!-- signal: duration, 65440.01-66465.015001 s, 199150 values -->
![duration](../138/signal-987-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 65440.01-66465.015001 s.
```

<!-- signal: operation_name, 65440.01-66465.015001 s, 199150 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 65440.01-66465.015001 s.
```

<!-- signal: parent_span, 65440.01-66465.015001 s, 199150 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 65440.01-66465.015001 s.
```

<!-- signal: span_id, 65440.01-66465.015001 s, 199150 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 65440.01-66465.015001 s.
```

<!-- signal: status_code, 65440.01-66465.015001 s, 199150 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 65440.01-66465.015001 s.
```

<!-- signal: trace_id, 65440.01-66465.015001 s, 199150 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 65440.01-66465.015001 s.
```

<!-- signal: type, 65440.01-66465.015001 s, 199150 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 65440.01-66465.015001 s.
```

```text
        Source: part 00060
```

<!-- signal: cmdb_id, 66465.016-66789.537001 s, 62994 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 66465.016-66789.537001 s.
```

<!-- signal: duration, 66465.016-66789.537001 s, 62994 values -->
![duration](../138/signal-995-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 66465.016-66789.537001 s.
```

<!-- signal: operation_name, 66465.016-66789.537001 s, 62994 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 66465.016-66789.537001 s.
```

<!-- signal: parent_span, 66465.016-66789.537001 s, 62994 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 66465.016-66789.537001 s.
```

<!-- signal: span_id, 66465.016-66789.537001 s, 62994 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 66465.016-66789.537001 s.
```

<!-- signal: status_code, 66465.016-66789.537001 s, 62994 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 66465.016-66789.537001 s.
```

<!-- signal: trace_id, 66465.016-66789.537001 s, 62994 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 66465.016-66789.537001 s.
```

<!-- signal: type, 66465.016-66789.537001 s, 62994 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 66465.016-66789.537001 s.
```

```text
        Source: part 00061
```

<!-- signal: cmdb_id, 66789.641-67852.332001 s, 199126 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 66789.641-67852.332001 s.
```

<!-- signal: duration, 66789.641-67852.332001 s, 199126 values -->
![duration](../138/signal-1003-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 66789.641-67852.332001 s.
```

<!-- signal: operation_name, 66789.641-67852.332001 s, 199126 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 66789.641-67852.332001 s.
```

<!-- signal: parent_span, 66789.641-67852.332001 s, 199126 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 66789.641-67852.332001 s.
```

<!-- signal: span_id, 66789.641-67852.332001 s, 199126 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 66789.641-67852.332001 s.
```

<!-- signal: status_code, 66789.641-67852.332001 s, 199126 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 66789.641-67852.332001 s.
```

<!-- signal: trace_id, 66789.641-67852.332001 s, 199126 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 66789.641-67852.332001 s.
```

<!-- signal: type, 66789.641-67852.332001 s, 199126 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 66789.641-67852.332001 s.
```

```text
        Source: part 00062
```

<!-- signal: cmdb_id, 67852.333-67852.339001 s, 7 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 67852.333-67852.339001 s.
```

<!-- signal: duration, 67852.333-67852.339001 s, 7 values -->
![duration](../138/signal-1011-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 67852.333-67852.339001 s.
```

<!-- signal: operation_name, 67852.333-67852.339001 s, 7 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 67852.333-67852.339001 s.
```

<!-- signal: parent_span, 67852.333-67852.339001 s, 7 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 67852.333-67852.339001 s.
```

<!-- signal: span_id, 67852.333-67852.339001 s, 7 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 67852.333-67852.339001 s.
```

<!-- signal: status_code, 67852.333-67852.339001 s, 7 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 67852.333-67852.339001 s.
```

<!-- signal: trace_id, 67852.333-67852.339001 s, 7 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 67852.333-67852.339001 s.
```

<!-- signal: type, 67852.333-67852.339001 s, 7 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 67852.333-67852.339001 s.
```

```text
        Source: part 00063
```

<!-- signal: cmdb_id, 67852.34-68172.551001 s, 63011 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 67852.34-68172.551001 s.
```

<!-- signal: duration, 67852.34-68172.551001 s, 63011 values -->
![duration](../138/signal-1019-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 67852.34-68172.551001 s.
```

<!-- signal: operation_name, 67852.34-68172.551001 s, 63011 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 67852.34-68172.551001 s.
```

<!-- signal: parent_span, 67852.34-68172.551001 s, 63011 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 67852.34-68172.551001 s.
```

<!-- signal: span_id, 67852.34-68172.551001 s, 63011 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 67852.34-68172.551001 s.
```

<!-- signal: status_code, 67852.34-68172.551001 s, 63011 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 67852.34-68172.551001 s.
```

<!-- signal: trace_id, 67852.34-68172.551001 s, 63011 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 67852.34-68172.551001 s.
```

<!-- signal: type, 67852.34-68172.551001 s, 63011 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 67852.34-68172.551001 s.
```

```text
        Source: part 00064
```

<!-- signal: cmdb_id, 68172.552-69183.350001 s, 199147 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 68172.552-69183.350001 s.
```

<!-- signal: duration, 68172.552-69183.350001 s, 199147 values -->
![duration](../138/signal-1027-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 68172.552-69183.350001 s.
```

<!-- signal: operation_name, 68172.552-69183.350001 s, 199147 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 68172.552-69183.350001 s.
```

<!-- signal: parent_span, 68172.552-69183.350001 s, 199147 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 68172.552-69183.350001 s.
```

<!-- signal: span_id, 68172.552-69183.350001 s, 199147 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 68172.552-69183.350001 s.
```

<!-- signal: status_code, 68172.552-69183.350001 s, 199147 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 68172.552-69183.350001 s.
```

<!-- signal: trace_id, 68172.552-69183.350001 s, 199147 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 68172.552-69183.350001 s.
```

<!-- signal: type, 68172.552-69183.350001 s, 199147 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 68172.552-69183.350001 s.
```

```text
        Source: part 00065
```

<!-- signal: cmdb_id, 69183.35-69494.852001 s, 62997 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 69183.35-69494.852001 s.
```

<!-- signal: duration, 69183.35-69494.852001 s, 62997 values -->
![duration](../138/signal-1035-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 69183.35-69494.852001 s.
```

<!-- signal: operation_name, 69183.35-69494.852001 s, 62997 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 69183.35-69494.852001 s.
```

<!-- signal: parent_span, 69183.35-69494.852001 s, 62997 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 69183.35-69494.852001 s.
```

<!-- signal: span_id, 69183.35-69494.852001 s, 62997 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 69183.35-69494.852001 s.
```

<!-- signal: status_code, 69183.35-69494.852001 s, 62997 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 69183.35-69494.852001 s.
```

<!-- signal: trace_id, 69183.35-69494.852001 s, 62997 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 69183.35-69494.852001 s.
```

<!-- signal: type, 69183.35-69494.852001 s, 62997 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 69183.35-69494.852001 s.
```

```text
        Source: part 00066
```

<!-- signal: cmdb_id, 69494.853-70526.350001 s, 199126 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 69494.853-70526.350001 s.
```

<!-- signal: duration, 69494.853-70526.350001 s, 199126 values -->
![duration](../138/signal-1043-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 69494.853-70526.350001 s.
```

<!-- signal: operation_name, 69494.853-70526.350001 s, 199126 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 69494.853-70526.350001 s.
```

<!-- signal: parent_span, 69494.853-70526.350001 s, 199126 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 69494.853-70526.350001 s.
```

<!-- signal: span_id, 69494.853-70526.350001 s, 199126 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 69494.853-70526.350001 s.
```

<!-- signal: status_code, 69494.853-70526.350001 s, 199126 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 69494.853-70526.350001 s.
```

<!-- signal: trace_id, 69494.853-70526.350001 s, 199126 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 69494.853-70526.350001 s.
```

<!-- signal: type, 69494.853-70526.350001 s, 199126 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 69494.853-70526.350001 s.
```

```text
        Source: part 00067
```

<!-- signal: cmdb_id, 70526.352-70854.204001 s, 63018 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 70526.352-70854.204001 s.
```

<!-- signal: duration, 70526.352-70854.204001 s, 63018 values -->
![duration](../138/signal-1051-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 70526.352-70854.204001 s.
```

<!-- signal: operation_name, 70526.352-70854.204001 s, 63018 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 70526.352-70854.204001 s.
```

<!-- signal: parent_span, 70526.352-70854.204001 s, 63018 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 70526.352-70854.204001 s.
```

<!-- signal: span_id, 70526.352-70854.204001 s, 63018 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 70526.352-70854.204001 s.
```

<!-- signal: status_code, 70526.352-70854.204001 s, 63018 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 70526.352-70854.204001 s.
```

<!-- signal: trace_id, 70526.352-70854.204001 s, 63018 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 70526.352-70854.204001 s.
```

<!-- signal: type, 70526.352-70854.204001 s, 63018 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 70526.352-70854.204001 s.
```

```text
        Source: part 00068
```

<!-- signal: cmdb_id, 70854.206-71909.552001 s, 199120 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 70854.206-71909.552001 s.
```

<!-- signal: duration, 70854.206-71909.552001 s, 199120 values -->
![duration](../138/signal-1059-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 70854.206-71909.552001 s.
```

<!-- signal: operation_name, 70854.206-71909.552001 s, 199120 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 70854.206-71909.552001 s.
```

<!-- signal: parent_span, 70854.206-71909.552001 s, 199120 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 70854.206-71909.552001 s.
```

<!-- signal: span_id, 70854.206-71909.552001 s, 199120 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 70854.206-71909.552001 s.
```

<!-- signal: status_code, 70854.206-71909.552001 s, 199120 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 70854.206-71909.552001 s.
```

<!-- signal: trace_id, 70854.206-71909.552001 s, 199120 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 70854.206-71909.552001 s.
```

<!-- signal: type, 70854.206-71909.552001 s, 199120 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 70854.206-71909.552001 s.
```

```text
        Source: part 00069
```

<!-- signal: cmdb_id, 71909.553-72248.671001 s, 63024 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 71909.553-72248.671001 s.
```

<!-- signal: duration, 71909.553-72248.671001 s, 63024 values -->
![duration](../138/signal-1067-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 71909.553-72248.671001 s.
```

<!-- signal: operation_name, 71909.553-72248.671001 s, 63024 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 71909.553-72248.671001 s.
```

<!-- signal: parent_span, 71909.553-72248.671001 s, 63024 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 71909.553-72248.671001 s.
```

<!-- signal: span_id, 71909.553-72248.671001 s, 63024 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 71909.553-72248.671001 s.
```

<!-- signal: status_code, 71909.553-72248.671001 s, 63024 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 71909.553-72248.671001 s.
```

<!-- signal: trace_id, 71909.553-72248.671001 s, 63024 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 71909.553-72248.671001 s.
```

<!-- signal: type, 71909.553-72248.671001 s, 63024 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 71909.553-72248.671001 s.
```

```text
        Source: part 00070
```

<!-- signal: cmdb_id, 72248.672-73357.534001 s, 199072 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 72248.672-73357.534001 s.
```

<!-- signal: duration, 72248.672-73357.534001 s, 199072 values -->
![duration](../138/signal-1075-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 72248.672-73357.534001 s.
```

<!-- signal: operation_name, 72248.672-73357.534001 s, 199072 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 72248.672-73357.534001 s.
```

<!-- signal: parent_span, 72248.672-73357.534001 s, 199072 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 72248.672-73357.534001 s.
```

<!-- signal: span_id, 72248.672-73357.534001 s, 199072 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 72248.672-73357.534001 s.
```

<!-- signal: status_code, 72248.672-73357.534001 s, 199072 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 72248.672-73357.534001 s.
```

<!-- signal: trace_id, 72248.672-73357.534001 s, 199072 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 72248.672-73357.534001 s.
```

<!-- signal: type, 72248.672-73357.534001 s, 199072 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 72248.672-73357.534001 s.
```

```text
        Source: part 00071
```

<!-- signal: cmdb_id, 73357.536-73723.405001 s, 63072 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 73357.536-73723.405001 s.
```

<!-- signal: duration, 73357.536-73723.405001 s, 63072 values -->
![duration](../138/signal-1083-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 73357.536-73723.405001 s.
```

<!-- signal: operation_name, 73357.536-73723.405001 s, 63072 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 73357.536-73723.405001 s.
```

<!-- signal: parent_span, 73357.536-73723.405001 s, 63072 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 73357.536-73723.405001 s.
```

<!-- signal: span_id, 73357.536-73723.405001 s, 63072 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 73357.536-73723.405001 s.
```

<!-- signal: status_code, 73357.536-73723.405001 s, 63072 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 73357.536-73723.405001 s.
```

<!-- signal: trace_id, 73357.536-73723.405001 s, 63072 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 73357.536-73723.405001 s.
```

<!-- signal: type, 73357.536-73723.405001 s, 63072 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 73357.536-73723.405001 s.
```

```text
        Source: part 00072
```

<!-- signal: cmdb_id, 73723.407-74951.345001 s, 199067 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 73723.407-74951.345001 s.
```

<!-- signal: duration, 73723.407-74951.345001 s, 199067 values -->
![duration](../138/signal-1091-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 73723.407-74951.345001 s.
```

<!-- signal: operation_name, 73723.407-74951.345001 s, 199067 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 73723.407-74951.345001 s.
```

<!-- signal: parent_span, 73723.407-74951.345001 s, 199067 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 73723.407-74951.345001 s.
```

<!-- signal: span_id, 73723.407-74951.345001 s, 199067 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 73723.407-74951.345001 s.
```

<!-- signal: status_code, 73723.407-74951.345001 s, 199067 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 73723.407-74951.345001 s.
```

<!-- signal: trace_id, 73723.407-74951.345001 s, 199067 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 73723.407-74951.345001 s.
```

<!-- signal: type, 73723.407-74951.345001 s, 199067 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 73723.407-74951.345001 s.
```

```text
        Source: part 00073
```

<!-- signal: cmdb_id, 74951.346-74951.347001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 74951.346-74951.347001 s.
```

<!-- signal: duration, 74951.346-74951.347001 s, 2 values -->
![duration](../138/signal-1099-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 74951.346-74951.347001 s.
```

<!-- signal: operation_name, 74951.346-74951.347001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 74951.346-74951.347001 s.
```

<!-- signal: parent_span, 74951.346-74951.347001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 74951.346-74951.347001 s.
```

<!-- signal: span_id, 74951.346-74951.347001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 74951.346-74951.347001 s.
```

<!-- signal: status_code, 74951.346-74951.347001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 74951.346-74951.347001 s.
```

<!-- signal: trace_id, 74951.346-74951.347001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 74951.346-74951.347001 s.
```

<!-- signal: type, 74951.346-74951.347001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 74951.346-74951.347001 s.
```

```text
        Source: part 00074
```

<!-- signal: cmdb_id, 74951.347-75370.747001 s, 63075 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 74951.347-75370.747001 s.
```

<!-- signal: duration, 74951.347-75370.747001 s, 63075 values -->
![duration](../138/signal-1107-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 74951.347-75370.747001 s.
```

<!-- signal: operation_name, 74951.347-75370.747001 s, 63075 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 74951.347-75370.747001 s.
```

<!-- signal: parent_span, 74951.347-75370.747001 s, 63075 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 74951.347-75370.747001 s.
```

<!-- signal: span_id, 74951.347-75370.747001 s, 63075 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 74951.347-75370.747001 s.
```

<!-- signal: status_code, 74951.347-75370.747001 s, 63075 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 74951.347-75370.747001 s.
```

<!-- signal: trace_id, 74951.347-75370.747001 s, 63075 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 74951.347-75370.747001 s.
```

<!-- signal: type, 74951.347-75370.747001 s, 63075 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 74951.347-75370.747001 s.
```

```text
        Source: part 00075
```

<!-- signal: cmdb_id, 75370.748-76945.530001 s, 199182 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 75370.748-76945.530001 s.
```

<!-- signal: duration, 75370.748-76945.530001 s, 199182 values -->
![duration](../138/signal-1115-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 75370.748-76945.530001 s.
```

<!-- signal: operation_name, 75370.748-76945.530001 s, 199182 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 75370.748-76945.530001 s.
```

<!-- signal: parent_span, 75370.748-76945.530001 s, 199182 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 75370.748-76945.530001 s.
```

<!-- signal: span_id, 75370.748-76945.530001 s, 199182 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 75370.748-76945.530001 s.
```

<!-- signal: status_code, 75370.748-76945.530001 s, 199182 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 75370.748-76945.530001 s.
```

<!-- signal: trace_id, 75370.748-76945.530001 s, 199182 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 75370.748-76945.530001 s.
```

<!-- signal: type, 75370.748-76945.530001 s, 199182 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 75370.748-76945.530001 s.
```

```text
        Source: part 00076
```

<!-- signal: cmdb_id, 76945.532-76945.532001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 76945.532-76945.532001 s.
```

<!-- signal: duration, 76945.532-76945.532001 s, 1 values -->
![duration](../138/signal-1123-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 76945.532-76945.532001 s.
```

<!-- signal: operation_name, 76945.532-76945.532001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 76945.532-76945.532001 s.
```

<!-- signal: parent_span, 76945.532-76945.532001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 76945.532-76945.532001 s.
```

<!-- signal: span_id, 76945.532-76945.532001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 76945.532-76945.532001 s.
```

<!-- signal: status_code, 76945.532-76945.532001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 76945.532-76945.532001 s.
```

<!-- signal: trace_id, 76945.532-76945.532001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 76945.532-76945.532001 s.
```

<!-- signal: type, 76945.532-76945.532001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 76945.532-76945.532001 s.
```

```text
        Source: part 00077
```

<!-- signal: cmdb_id, 76945.532-76946.423001 s, 96 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 76945.532-76946.423001 s.
```

<!-- signal: duration, 76945.532-76946.423001 s, 96 values -->
![duration](../138/signal-1131-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 76945.532-76946.423001 s.
```

<!-- signal: operation_name, 76945.532-76946.423001 s, 96 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 76945.532-76946.423001 s.
```

<!-- signal: parent_span, 76945.532-76946.423001 s, 96 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 76945.532-76946.423001 s.
```

<!-- signal: span_id, 76945.532-76946.423001 s, 96 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 76945.532-76946.423001 s.
```

<!-- signal: status_code, 76945.532-76946.423001 s, 96 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 76945.532-76946.423001 s.
```

<!-- signal: trace_id, 76945.532-76946.423001 s, 96 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 76945.532-76946.423001 s.
```

<!-- signal: type, 76945.532-76946.423001 s, 96 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 76945.532-76946.423001 s.
```

```text
        Source: part 00078
```

<!-- signal: cmdb_id, 76946.428-77532.738001 s, 62865 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 76946.428-77532.738001 s.
```

<!-- signal: duration, 76946.428-77532.738001 s, 62865 values -->
![duration](../138/signal-1139-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 76946.428-77532.738001 s.
```

<!-- signal: operation_name, 76946.428-77532.738001 s, 62865 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 76946.428-77532.738001 s.
```

<!-- signal: parent_span, 76946.428-77532.738001 s, 62865 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 76946.428-77532.738001 s.
```

<!-- signal: span_id, 76946.428-77532.738001 s, 62865 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 76946.428-77532.738001 s.
```

<!-- signal: status_code, 76946.428-77532.738001 s, 62865 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 76946.428-77532.738001 s.
```

<!-- signal: trace_id, 76946.428-77532.738001 s, 62865 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 76946.428-77532.738001 s.
```

<!-- signal: type, 76946.428-77532.738001 s, 62865 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 76946.428-77532.738001 s.
```

```text
        Source: part 00079
```

<!-- signal: cmdb_id, 77532.738-80706.540001 s, 199597 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 77532.738-80706.540001 s.
```

<!-- signal: duration, 77532.738-80706.540001 s, 199597 values -->
![duration](../138/signal-1147-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 77532.738-80706.540001 s.
```

<!-- signal: operation_name, 77532.738-80706.540001 s, 199597 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 77532.738-80706.540001 s.
```

<!-- signal: parent_span, 77532.738-80706.540001 s, 199597 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 77532.738-80706.540001 s.
```

<!-- signal: span_id, 77532.738-80706.540001 s, 199597 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 77532.738-80706.540001 s.
```

<!-- signal: status_code, 77532.738-80706.540001 s, 199597 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 77532.738-80706.540001 s.
```

<!-- signal: trace_id, 77532.738-80706.540001 s, 199597 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 77532.738-80706.540001 s.
```

<!-- signal: type, 77532.738-80706.540001 s, 199597 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 77532.738-80706.540001 s.
```

```text
        Source: part 00080
```

<!-- signal: cmdb_id, 80706.545-82029.751001 s, 62547 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 80706.545-82029.751001 s.
```

<!-- signal: duration, 80706.545-82029.751001 s, 62547 values -->
![duration](../138/signal-1155-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 80706.545-82029.751001 s.
```

<!-- signal: operation_name, 80706.545-82029.751001 s, 62547 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 80706.545-82029.751001 s.
```

<!-- signal: parent_span, 80706.545-82029.751001 s, 62547 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 80706.545-82029.751001 s.
```

<!-- signal: span_id, 80706.545-82029.751001 s, 62547 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 80706.545-82029.751001 s.
```

<!-- signal: status_code, 80706.545-82029.751001 s, 62547 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 80706.545-82029.751001 s.
```

<!-- signal: trace_id, 80706.545-82029.751001 s, 62547 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 80706.545-82029.751001 s.
```

<!-- signal: type, 80706.545-82029.751001 s, 62547 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 80706.545-82029.751001 s.
```

```text
        Source: part 00081
```

<!-- signal: cmdb_id, 82029.752-86017.664001 s, 199504 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 82029.752-86017.664001 s.
```

<!-- signal: duration, 82029.752-86017.664001 s, 199504 values -->
![duration](../138/signal-1163-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 82029.752-86017.664001 s.
```

<!-- signal: operation_name, 82029.752-86017.664001 s, 199504 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 82029.752-86017.664001 s.
```

<!-- signal: parent_span, 82029.752-86017.664001 s, 199504 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 82029.752-86017.664001 s.
```

<!-- signal: span_id, 82029.752-86017.664001 s, 199504 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 82029.752-86017.664001 s.
```

<!-- signal: status_code, 82029.752-86017.664001 s, 199504 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 82029.752-86017.664001 s.
```

<!-- signal: trace_id, 82029.752-86017.664001 s, 199504 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 82029.752-86017.664001 s.
```

<!-- signal: type, 82029.752-86017.664001 s, 199504 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 82029.752-86017.664001 s.
```

```text
        Source: part 00082
```

<!-- signal: cmdb_id, 86017.665-86399.992001 s, 20457 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 86017.665-86399.992001 s.
```

<!-- signal: duration, 86017.665-86399.992001 s, 20457 values -->
![duration](../138/signal-1171-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 86017.665-86399.992001 s.
```

<!-- signal: operation_name, 86017.665-86399.992001 s, 20457 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 86017.665-86399.992001 s.
```

<!-- signal: parent_span, 86017.665-86399.992001 s, 20457 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 86017.665-86399.992001 s.
```

<!-- signal: span_id, 86017.665-86399.992001 s, 20457 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 86017.665-86399.992001 s.
```

<!-- signal: status_code, 86017.665-86399.992001 s, 20457 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 86017.665-86399.992001 s.
```

<!-- signal: trace_id, 86017.665-86399.992001 s, 20457 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 86017.665-86399.992001 s.
```

<!-- signal: type, 86017.665-86399.992001 s, 20457 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 86017.665-86399.992001 s.
```

```text
During the time range of March 20, 2022, from 23:30 to March 21, 2022, 00:00, the cloud service system, cloudbed-1, experienced a failure. The exact component that caused the failure, the precise time of the root cause occurrence, and the underlying reason for this failure are currently unknown. Your task is to identify the root cause occurrence datetime, the root cause component, and the root cause reason.
```

## Target

```text
{"1":{"root cause component":"productcatalogservice","root cause occurrence datetime":"2022-03-20 23:30:10","root cause reason":"container CPU load"}}
```
