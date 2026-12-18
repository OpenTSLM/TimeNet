# microsoft/openrca@1.0.0 · Task 212 · AnswerTask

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
  incident_window (Thirty-minute incident interval stated in the source question.) (37800-39600 s)
  Source: logs
    Source: log_proxy.csv
      Source: cmdb_id=adservice-0, log_name=log_adservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 1-67301.000001 s, 104210 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 1-67301.000001 s.
```

<!-- signal: value, 1-67301.000001 s, 104210 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 1-67301.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 67301-86392.000001 s, 35046 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 67301-86392.000001 s.
```

<!-- signal: value, 67301-86392.000001 s, 35046 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 67301-86392.000001 s.
```

```text
      Source: cmdb_id=adservice-1, log_name=log_adservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 6-71806.000001 s, 102521 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 6-71806.000001 s.
```

<!-- signal: value, 6-71806.000001 s, 102521 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 6-71806.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 71806-86396.000001 s, 19457 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 71806-86396.000001 s.
```

<!-- signal: value, 71806-86396.000001 s, 19457 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 71806-86396.000001 s.
```

```text
      Source: cmdb_id=adservice-2, log_name=log_adservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 1-1471.000001 s, 910 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 1-1471.000001 s.
```

<!-- signal: value, 1-1471.000001 s, 910 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 1-1471.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 1471-71932.000001 s, 101897 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 1471-71932.000001 s.
```

<!-- signal: value, 1471-71932.000001 s, 101897 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 1471-71932.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 71932-71932.000001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 71932-71932.000001 s.
```

<!-- signal: value, 71932-71932.000001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 71932-71932.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 71932-86392.000001 s, 19168 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 71932-86392.000001 s.
```

<!-- signal: value, 71932-86392.000001 s, 19168 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 71932-86392.000001 s.
```

```text
      Source: cmdb_id=cartservice-0, log_name=log_cartservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 1-86392.000001 s, 97597 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 1-86392.000001 s.
```

<!-- signal: value, 1-86392.000001 s, 97597 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 1-86392.000001 s.
```

```text
      Source: cmdb_id=cartservice-1, log_name=log_cartservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 6-51517.000001 s, 43481 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 6-51517.000001 s.
```

<!-- signal: value, 6-51517.000001 s, 43481 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 6-51517.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 51517-86397.000001 s, 54117 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 51517-86397.000001 s.
```

<!-- signal: value, 51517-86397.000001 s, 54117 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 51517-86397.000001 s.
```

```text
      Source: cmdb_id=cartservice-2, log_name=log_cartservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 1-86392.000001 s, 97597 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 1-86392.000001 s.
```

<!-- signal: value, 1-86392.000001 s, 97597 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 1-86392.000001 s.
```

```text
      Source: cmdb_id=checkoutservice-0, log_name=log_checkoutservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 13-86343.000001 s, 55359 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 13-86343.000001 s.
```

<!-- signal: value, 13-86343.000001 s, 55359 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 13-86343.000001 s.
```

```text
      Source: cmdb_id=checkoutservice-1, log_name=log_checkoutservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 116-85637.000001 s, 55071 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 116-85637.000001 s.
```

<!-- signal: value, 116-85637.000001 s, 55071 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 116-85637.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 85637-86367.000001 s, 270 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 85637-86367.000001 s.
```

<!-- signal: value, 85637-86367.000001 s, 270 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 85637-86367.000001 s.
```

```text
      Source: cmdb_id=checkoutservice-2, log_name=log_checkoutservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 101-86372.000001 s, 55460 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 101-86372.000001 s.
```

<!-- signal: value, 101-86372.000001 s, 55460 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 101-86372.000001 s.
```

```text
      Source: cmdb_id=currencyservice-0, log_name=log_currencyservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 2-43352.000001 s, 93457 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 2-43352.000001 s.
```

<!-- signal: value, 2-43352.000001 s, 93457 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 2-43352.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 43352-60252.000001 s, 93441 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 43352-60252.000001 s.
```

<!-- signal: value, 43352-60252.000001 s, 93441 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 43352-60252.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 60252-60252.000001 s, 16 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 60252-60252.000001 s.
```

<!-- signal: value, 60252-60252.000001 s, 16 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 60252-60252.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 60252-63462.000001 s, 19500 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 60252-63462.000001 s.
```

<!-- signal: value, 60252-63462.000001 s, 19500 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 60252-63462.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: log_id, 63462-80882.000001 s, 93445 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 63462-80882.000001 s.
```

<!-- signal: value, 63462-80882.000001 s, 93445 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 63462-80882.000001 s.
```

```text
        Source: part 00005
```

<!-- signal: log_id, 80882-86392.000001 s, 10786 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 80882-86392.000001 s.
```

<!-- signal: value, 80882-86392.000001 s, 10786 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 80882-86392.000001 s.
```

```text
      Source: cmdb_id=currencyservice-1, log_name=log_currencyservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 5-43445.000001 s, 93984 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 5-43445.000001 s.
```

<!-- signal: value, 5-43445.000001 s, 93984 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 5-43445.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 43445-55115.000001 s, 63929 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 43445-55115.000001 s.
```

<!-- signal: value, 43445-55115.000001 s, 63929 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 43445-55115.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 55115-70396.000001 s, 93963 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 55115-70396.000001 s.
```

<!-- signal: value, 55115-70396.000001 s, 93963 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 55115-70396.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 70396-70396.000001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 70396-70396.000001 s.
```

<!-- signal: value, 70396-70396.000001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 70396-70396.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: log_id, 70396-86396.000001 s, 58724 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 70396-86396.000001 s.
```

<!-- signal: value, 70396-86396.000001 s, 58724 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 70396-86396.000001 s.
```

```text
      Source: cmdb_id=currencyservice-2, log_name=log_currencyservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 2-43442.000001 s, 93999 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 2-43442.000001 s.
```

<!-- signal: value, 2-43442.000001 s, 93999 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 2-43442.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 43442-46152.000001 s, 15456 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 43442-46152.000001 s.
```

<!-- signal: value, 43442-46152.000001 s, 15456 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 43442-46152.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 46152-63002.000001 s, 93967 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 46152-63002.000001 s.
```

<!-- signal: value, 46152-63002.000001 s, 93967 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 46152-63002.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 63002-79603.000001 s, 93967 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 63002-79603.000001 s.
```

<!-- signal: value, 63002-79603.000001 s, 93967 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 63002-79603.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: log_id, 79603-86393.000001 s, 13257 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 79603-86393.000001 s.
```

<!-- signal: value, 79603-86393.000001 s, 13257 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 79603-86393.000001 s.
```

```text
      Source: cmdb_id=emailservice-0, log_name=log_emailservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 111-86372.000001 s, 7747 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 111-86372.000001 s.
```

<!-- signal: value, 111-86372.000001 s, 7747 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 111-86372.000001 s.
```

```text
      Source: cmdb_id=emailservice-1, log_name=log_emailservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 105-86316.000001 s, 7749 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 105-86316.000001 s.
```

<!-- signal: value, 105-86316.000001 s, 7749 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 105-86316.000001 s.
```

```text
      Source: cmdb_id=emailservice-2, log_name=log_emailservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 11-86312.000001 s, 7741 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 11-86312.000001 s.
```

<!-- signal: value, 11-86312.000001 s, 7741 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 11-86312.000001 s.
```

```text
      Source: cmdb_id=frontend-0, log_name=log_frontend-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 4-4674.000001 s, 37716 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 4-4674.000001 s.
```

<!-- signal: value, 4-4674.000001 s, 37716 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 4-4674.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 4674-17044.000001 s, 97662 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 4674-17044.000001 s.
```

<!-- signal: value, 4674-17044.000001 s, 97662 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 4674-17044.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 17044-29255.000001 s, 97662 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 17044-29255.000001 s.
```

<!-- signal: value, 17044-29255.000001 s, 97662 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 17044-29255.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 29255-36565.000001 s, 66820 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 29255-36565.000001 s.
```

<!-- signal: value, 29255-36565.000001 s, 66820 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 29255-36565.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: log_id, 36565-41444.000001 s, 97577 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 36565-41444.000001 s.
```

<!-- signal: value, 36565-41444.000001 s, 97577 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 36565-41444.000001 s.
```

```text
        Source: part 00005
```

<!-- signal: log_id, 41444-45565.000001 s, 97572 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 41444-45565.000001 s.
```

<!-- signal: value, 41444-45565.000001 s, 97572 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 41444-45565.000001 s.
```

```text
        Source: part 00006
```

<!-- signal: log_id, 45565-45565.000001 s, 5 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 45565-45565.000001 s.
```

<!-- signal: value, 45565-45565.000001 s, 5 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 45565-45565.000001 s.
```

```text
        Source: part 00007
```

<!-- signal: log_id, 45565-48413.000001 s, 66990 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 45565-48413.000001 s.
```

<!-- signal: value, 45565-48413.000001 s, 66990 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 45565-48413.000001 s.
```

```text
        Source: part 00008
```

<!-- signal: log_id, 48413-52625.000001 s, 97561 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 48413-52625.000001 s.
```

<!-- signal: value, 48413-52625.000001 s, 97561 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 48413-52625.000001 s.
```

```text
        Source: part 00009
```

<!-- signal: log_id, 52625-52625.000001 s, 8 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 52625-52625.000001 s.
```

<!-- signal: value, 52625-52625.000001 s, 8 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 52625-52625.000001 s.
```

```text
        Source: part 00010
```

<!-- signal: log_id, 52625-56791.000001 s, 97569 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 52625-56791.000001 s.
```

<!-- signal: value, 52625-56791.000001 s, 97569 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 52625-56791.000001 s.
```

```text
        Source: part 00011
```

<!-- signal: log_id, 56791-59622.000001 s, 67006 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 56791-59622.000001 s.
```

<!-- signal: value, 56791-59622.000001 s, 67006 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 56791-59622.000001 s.
```

```text
        Source: part 00012
```

<!-- signal: log_id, 59622-63423.000001 s, 97565 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 59622-63423.000001 s.
```

<!-- signal: value, 59622-63423.000001 s, 97565 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 59622-63423.000001 s.
```

```text
        Source: part 00013
```

<!-- signal: log_id, 63423-67003.000001 s, 97565 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 63423-67003.000001 s.
```

<!-- signal: value, 63423-67003.000001 s, 97565 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 63423-67003.000001 s.
```

```text
        Source: part 00014
```

<!-- signal: log_id, 67003-69314.000001 s, 67014 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 67003-69314.000001 s.
```

<!-- signal: value, 67003-69314.000001 s, 67014 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 67003-69314.000001 s.
```

```text
        Source: part 00015
```

<!-- signal: log_id, 69314-72832.000001 s, 97563 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 69314-72832.000001 s.
```

<!-- signal: value, 69314-72832.000001 s, 97563 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 69314-72832.000001 s.
```

```text
        Source: part 00016
```

<!-- signal: log_id, 72832-72832.000001 s, 34 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 72832-72832.000001 s.
```

<!-- signal: value, 72832-72832.000001 s, 34 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 72832-72832.000001 s.
```

```text
        Source: part 00017
```

<!-- signal: log_id, 72832-77326.000001 s, 97582 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 72832-77326.000001 s.
```

<!-- signal: value, 72832-77326.000001 s, 97582 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 72832-77326.000001 s.
```

```text
        Source: part 00018
```

<!-- signal: log_id, 77326-77326.000001 s, 15 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 77326-77326.000001 s.
```

<!-- signal: value, 77326-77326.000001 s, 15 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 77326-77326.000001 s.
```

```text
        Source: part 00019
```

<!-- signal: log_id, 77326-86396.000001 s, 59115 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 77326-86396.000001 s.
```

<!-- signal: value, 77326-86396.000001 s, 59115 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 77326-86396.000001 s.
```

```text
      Source: cmdb_id=frontend-1, log_name=log_frontend-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 6-2856.000001 s, 7835 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 6-2856.000001 s.
```

<!-- signal: value, 6-2856.000001 s, 7835 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 6-2856.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 2856-35737.000001 s, 97091 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 2856-35737.000001 s.
```

<!-- signal: value, 2856-35737.000001 s, 97091 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 2856-35737.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 35737-41747.000001 s, 97039 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 35737-41747.000001 s.
```

<!-- signal: value, 35737-41747.000001 s, 97039 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 35737-41747.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 41747-41747.000001 s, 52 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 41747-41747.000001 s.
```

<!-- signal: value, 41747-41747.000001 s, 52 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 41747-41747.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: log_id, 41747-45477.000001 s, 67962 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 41747-45477.000001 s.
```

<!-- signal: value, 41747-45477.000001 s, 67962 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 41747-45477.000001 s.
```

```text
        Source: part 00005
```

<!-- signal: log_id, 45477-50867.000001 s, 97016 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 45477-50867.000001 s.
```

<!-- signal: value, 45477-50867.000001 s, 97016 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 45477-50867.000001 s.
```

```text
        Source: part 00006
```

<!-- signal: log_id, 50867-50867.000001 s, 6 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 50867-50867.000001 s.
```

<!-- signal: value, 50867-50867.000001 s, 6 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 50867-50867.000001 s.
```

```text
        Source: part 00007
```

<!-- signal: log_id, 50867-56096.000001 s, 97022 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 50867-56096.000001 s.
```

<!-- signal: value, 50867-56096.000001 s, 97022 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 50867-56096.000001 s.
```

```text
        Source: part 00008
```

<!-- signal: log_id, 56096-59437.000001 s, 68100 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 56096-59437.000001 s.
```

<!-- signal: value, 56096-59437.000001 s, 68100 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 56096-59437.000001 s.
```

```text
        Source: part 00009
```

<!-- signal: log_id, 59437-63997.000001 s, 97011 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 59437-63997.000001 s.
```

<!-- signal: value, 59437-63997.000001 s, 97011 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 59437-63997.000001 s.
```

```text
        Source: part 00010
```

<!-- signal: log_id, 63997-68113.000001 s, 97007 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 63997-68113.000001 s.
```

<!-- signal: value, 63997-68113.000001 s, 97007 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 63997-68113.000001 s.
```

```text
        Source: part 00011
```

<!-- signal: log_id, 68113-68113.000001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 68113-68113.000001 s.
```

<!-- signal: value, 68113-68113.000001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 68113-68113.000001 s.
```

```text
        Source: part 00012
```

<!-- signal: log_id, 68113-71036.000001 s, 68122 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 68113-71036.000001 s.
```

<!-- signal: value, 68113-71036.000001 s, 68122 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 68113-71036.000001 s.
```

```text
        Source: part 00013
```

<!-- signal: log_id, 71036-75607.000001 s, 97015 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 71036-75607.000001 s.
```

<!-- signal: value, 71036-75607.000001 s, 97015 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 71036-75607.000001 s.
```

```text
        Source: part 00014
```

<!-- signal: log_id, 75607-75607.000001 s, 34 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 75607-75607.000001 s.
```

<!-- signal: value, 75607-75607.000001 s, 34 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 75607-75607.000001 s.
```

```text
        Source: part 00015
```

<!-- signal: log_id, 75607-86397.000001 s, 62191 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 75607-86397.000001 s.
```

<!-- signal: value, 75607-86397.000001 s, 62191 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 75607-86397.000001 s.
```

```text
      Source: cmdb_id=frontend-2, log_name=log_frontend-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 1-12071.000001 s, 97100 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 1-12071.000001 s.
```

<!-- signal: value, 1-12071.000001 s, 97100 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 1-12071.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 12071-12801.000001 s, 5804 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 12071-12801.000001 s.
```

<!-- signal: value, 12071-12801.000001 s, 5804 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 12071-12801.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 12801-24892.000001 s, 97076 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 12801-24892.000001 s.
```

<!-- signal: value, 12801-24892.000001 s, 97076 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 12801-24892.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 24892-36160.000001 s, 97076 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 24892-36160.000001 s.
```

<!-- signal: value, 24892-36160.000001 s, 97076 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 24892-36160.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: log_id, 36160-39408.000001 s, 67992 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 36160-39408.000001 s.
```

<!-- signal: value, 36160-39408.000001 s, 67992 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 36160-39408.000001 s.
```

```text
        Source: part 00005
```

<!-- signal: log_id, 39408-43510.000001 s, 97008 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 39408-43510.000001 s.
```

<!-- signal: value, 39408-43510.000001 s, 97008 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 39408-43510.000001 s.
```

```text
        Source: part 00006
```

<!-- signal: log_id, 43510-47340.000001 s, 97005 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 43510-47340.000001 s.
```

<!-- signal: value, 43510-47340.000001 s, 97005 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 43510-47340.000001 s.
```

```text
        Source: part 00007
```

<!-- signal: log_id, 47340-47340.000001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 47340-47340.000001 s.
```

<!-- signal: value, 47340-47340.000001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 47340-47340.000001 s.
```

```text
        Source: part 00008
```

<!-- signal: log_id, 47340-50242.000001 s, 68128 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 47340-50242.000001 s.
```

<!-- signal: value, 47340-50242.000001 s, 68128 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 47340-50242.000001 s.
```

```text
        Source: part 00009
```

<!-- signal: log_id, 50242-54427.000001 s, 96997 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 50242-54427.000001 s.
```

<!-- signal: value, 50242-54427.000001 s, 96997 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 50242-54427.000001 s.
```

```text
        Source: part 00010
```

<!-- signal: log_id, 54427-54427.000001 s, 7 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 54427-54427.000001 s.
```

<!-- signal: value, 54427-54427.000001 s, 7 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 54427-54427.000001 s.
```

```text
        Source: part 00011
```

<!-- signal: log_id, 54427-58548.000001 s, 97004 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 54427-58548.000001 s.
```

<!-- signal: value, 54427-58548.000001 s, 97004 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 54427-58548.000001 s.
```

```text
        Source: part 00012
```

<!-- signal: log_id, 58548-61461.000001 s, 68136 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 58548-61461.000001 s.
```

<!-- signal: value, 58548-61461.000001 s, 68136 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 58548-61461.000001 s.
```

```text
        Source: part 00013
```

<!-- signal: log_id, 61461-65149.000001 s, 97003 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 61461-65149.000001 s.
```

<!-- signal: value, 61461-65149.000001 s, 97003 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 61461-65149.000001 s.
```

```text
        Source: part 00014
```

<!-- signal: log_id, 65149-68779.000001 s, 97000 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 65149-68779.000001 s.
```

<!-- signal: value, 65149-68779.000001 s, 97000 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 65149-68779.000001 s.
```

```text
        Source: part 00015
```

<!-- signal: log_id, 68779-68779.000001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 68779-68779.000001 s.
```

<!-- signal: value, 68779-68779.000001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 68779-68779.000001 s.
```

```text
        Source: part 00016
```

<!-- signal: log_id, 68779-71292.000001 s, 68138 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 68779-71292.000001 s.
```

<!-- signal: value, 68779-71292.000001 s, 68138 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 68779-71292.000001 s.
```

```text
        Source: part 00017
```

<!-- signal: log_id, 71292-75201.000001 s, 97002 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 71292-75201.000001 s.
```

<!-- signal: value, 71292-75201.000001 s, 97002 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 71292-75201.000001 s.
```

```text
        Source: part 00018
```

<!-- signal: log_id, 75201-75201.000001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 75201-75201.000001 s.
```

<!-- signal: value, 75201-75201.000001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 75201-75201.000001 s.
```

```text
        Source: part 00019
```

<!-- signal: log_id, 75201-75201.000001 s, 18 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 75201-75201.000001 s.
```

<!-- signal: value, 75201-75201.000001 s, 18 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 75201-75201.000001 s.
```

```text
        Source: part 00020
```

<!-- signal: log_id, 75201-80562.000001 s, 97021 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 75201-80562.000001 s.
```

<!-- signal: value, 75201-80562.000001 s, 97021 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 75201-80562.000001 s.
```

```text
        Source: part 00021
```

<!-- signal: log_id, 80562-84903.000001 s, 68102 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 80562-84903.000001 s.
```

<!-- signal: value, 80562-84903.000001 s, 68102 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 80562-84903.000001 s.
```

```text
        Source: part 00022
```

<!-- signal: log_id, 84903-86393.000001 s, 22754 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 84903-86393.000001 s.
```

<!-- signal: value, 84903-86393.000001 s, 22754 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 84903-86393.000001 s.
```

```text
      Source: cmdb_id=paymentservice-0, log_name=log_paymentservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 11-86362.000001 s, 4159 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 11-86362.000001 s.
```

<!-- signal: value, 11-86362.000001 s, 4159 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 11-86362.000001 s.
```

```text
      Source: cmdb_id=paymentservice-1, log_name=log_paymentservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 105-86366.000001 s, 4159 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 105-86366.000001 s.
```

<!-- signal: value, 105-86366.000001 s, 4159 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 105-86366.000001 s.
```

```text
      Source: cmdb_id=paymentservice-2, log_name=log_paymentservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 121-86342.000001 s, 4157 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 121-86342.000001 s.
```

<!-- signal: value, 121-86342.000001 s, 4157 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 121-86342.000001 s.
```

```text
      Source: cmdb_id=productcatalogservice-0, log_name=log_productcatalogservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 1-18411.000001 s, 106273 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 1-18411.000001 s.
```

<!-- signal: value, 1-18411.000001 s, 106273 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 1-18411.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 18411-18421.000001 s, 82 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 18411-18421.000001 s.
```

<!-- signal: value, 18411-18421.000001 s, 82 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 18411-18421.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 18421-36011.000001 s, 106337 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 18421-36011.000001 s.
```

<!-- signal: value, 18421-36011.000001 s, 106337 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 18421-36011.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 36011-36011.000001 s, 18 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 36011-36011.000001 s.
```

<!-- signal: value, 36011-36011.000001 s, 18 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 36011-36011.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: log_id, 36011-37001.000001 s, 14205 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 36011-37001.000001 s.
```

<!-- signal: value, 36011-37001.000001 s, 14205 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 36011-37001.000001 s.
```

```text
        Source: part 00005
```

<!-- signal: log_id, 37001-42961.000001 s, 107012 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 37001-42961.000001 s.
```

<!-- signal: value, 37001-42961.000001 s, 107012 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 37001-42961.000001 s.
```

```text
        Source: part 00006
```

<!-- signal: log_id, 42961-48411.000001 s, 107002 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 42961-48411.000001 s.
```

<!-- signal: value, 42961-48411.000001 s, 107002 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 42961-48411.000001 s.
```

```text
        Source: part 00007
```

<!-- signal: log_id, 48411-48411.000001 s, 10 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 48411-48411.000001 s.
```

<!-- signal: value, 48411-48411.000001 s, 10 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 48411-48411.000001 s.
```

```text
        Source: part 00008
```

<!-- signal: log_id, 48411-50971.000001 s, 48120 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 48411-50971.000001 s.
```

<!-- signal: value, 48411-50971.000001 s, 48120 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 48411-50971.000001 s.
```

```text
        Source: part 00009
```

<!-- signal: log_id, 50971-56531.000001 s, 106983 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 50971-56531.000001 s.
```

<!-- signal: value, 50971-56531.000001 s, 106983 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 50971-56531.000001 s.
```

```text
        Source: part 00010
```

<!-- signal: log_id, 56531-61821.000001 s, 106968 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 56531-61821.000001 s.
```

<!-- signal: value, 56531-61821.000001 s, 106968 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 56531-61821.000001 s.
```

```text
        Source: part 00011
```

<!-- signal: log_id, 61821-61821.000001 s, 15 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 61821-61821.000001 s.
```

<!-- signal: value, 61821-61821.000001 s, 15 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 61821-61821.000001 s.
```

```text
        Source: part 00012
```

<!-- signal: log_id, 61821-64020.000001 s, 48178 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 61821-64020.000001 s.
```

<!-- signal: value, 61821-64020.000001 s, 48178 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 61821-64020.000001 s.
```

```text
        Source: part 00013
```

<!-- signal: log_id, 64020-68661.000001 s, 106944 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 64020-68661.000001 s.
```

<!-- signal: value, 64020-68661.000001 s, 106944 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 64020-68661.000001 s.
```

```text
        Source: part 00014
```

<!-- signal: log_id, 68661-68661.000001 s, 13 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 68661-68661.000001 s.
```

<!-- signal: value, 68661-68661.000001 s, 13 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 68661-68661.000001 s.
```

```text
        Source: part 00015
```

<!-- signal: log_id, 68661-73361.000001 s, 106944 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 68661-73361.000001 s.
```

<!-- signal: value, 68661-73361.000001 s, 106944 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 68661-73361.000001 s.
```

```text
        Source: part 00016
```

<!-- signal: log_id, 73361-73361.000001 s, 13 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 73361-73361.000001 s.
```

<!-- signal: value, 73361-73361.000001 s, 13 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 73361-73361.000001 s.
```

```text
        Source: part 00017
```

<!-- signal: log_id, 73361-75841.000001 s, 48230 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 73361-75841.000001 s.
```

<!-- signal: value, 73361-75841.000001 s, 48230 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 73361-75841.000001 s.
```

```text
        Source: part 00018
```

<!-- signal: log_id, 75841-86392.000001 s, 94215 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 75841-86392.000001 s.
```

<!-- signal: value, 75841-86392.000001 s, 94215 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 75841-86392.000001 s.
```

```text
      Source: cmdb_id=productcatalogservice-1, log_name=log_productcatalogservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 8-18418.000001 s, 106262 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 8-18418.000001 s.
```

<!-- signal: value, 8-18418.000001 s, 106262 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 8-18418.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 18418-29068.000001 s, 61667 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 18418-29068.000001 s.
```

<!-- signal: value, 18418-29068.000001 s, 61667 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 18418-29068.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 29068-39809.000001 s, 106799 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 29068-39809.000001 s.
```

<!-- signal: value, 29068-39809.000001 s, 106799 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 29068-39809.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 39809-39809.000001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 39809-39809.000001 s.
```

<!-- signal: value, 39809-39809.000001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 39809-39809.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: log_id, 39809-39819.000001 s, 111 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 39809-39819.000001 s.
```

<!-- signal: value, 39809-39819.000001 s, 111 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 39809-39819.000001 s.
```

```text
        Source: part 00005
```

<!-- signal: log_id, 39819-45369.000001 s, 106912 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 39819-45369.000001 s.
```

<!-- signal: value, 39819-45369.000001 s, 106912 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 39819-45369.000001 s.
```

```text
        Source: part 00006
```

<!-- signal: log_id, 45369-47859.000001 s, 48320 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 45369-47859.000001 s.
```

<!-- signal: value, 45369-47859.000001 s, 48320 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 45369-47859.000001 s.
```

```text
        Source: part 00007
```

<!-- signal: log_id, 47859-53479.000001 s, 106982 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 47859-53479.000001 s.
```

<!-- signal: value, 47859-53479.000001 s, 106982 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 47859-53479.000001 s.
```

```text
        Source: part 00008
```

<!-- signal: log_id, 53479-58939.000001 s, 106982 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 53479-58939.000001 s.
```

<!-- signal: value, 53479-58939.000001 s, 106982 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 53479-58939.000001 s.
```

```text
        Source: part 00009
```

<!-- signal: log_id, 58939-61329.000001 s, 48180 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 58939-61329.000001 s.
```

<!-- signal: value, 58939-61329.000001 s, 48180 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 58939-61329.000001 s.
```

```text
        Source: part 00010
```

<!-- signal: log_id, 61329-66149.000001 s, 106942 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 61329-66149.000001 s.
```

<!-- signal: value, 61329-66149.000001 s, 106942 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 61329-66149.000001 s.
```

```text
        Source: part 00011
```

<!-- signal: log_id, 66149-70707.000001 s, 106934 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 66149-70707.000001 s.
```

<!-- signal: value, 66149-70707.000001 s, 106934 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 66149-70707.000001 s.
```

```text
        Source: part 00012
```

<!-- signal: log_id, 70707-70707.000001 s, 8 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 70707-70707.000001 s.
```

<!-- signal: value, 70707-70707.000001 s, 8 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 70707-70707.000001 s.
```

```text
        Source: part 00013
```

<!-- signal: log_id, 70707-72869.000001 s, 48260 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 70707-72869.000001 s.
```

<!-- signal: value, 70707-72869.000001 s, 48260 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 70707-72869.000001 s.
```

```text
        Source: part 00014
```

<!-- signal: log_id, 72869-79919.000001 s, 107017 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 72869-79919.000001 s.
```

<!-- signal: value, 72869-79919.000001 s, 107017 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 72869-79919.000001 s.
```

```text
        Source: part 00015
```

<!-- signal: log_id, 79919-86399.000001 s, 45939 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 79919-86399.000001 s.
```

<!-- signal: value, 79919-86399.000001 s, 45939 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 79919-86399.000001 s.
```

```text
      Source: cmdb_id=productcatalogservice-2, log_name=log_productcatalogservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 3-18294.000001 s, 105588 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 3-18294.000001 s.
```

<!-- signal: value, 3-18294.000001 s, 105588 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 3-18294.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 18294-18304.000001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 18294-18304.000001 s.
```

<!-- signal: value, 18294-18304.000001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 18294-18304.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 18304-18914.000001 s, 3597 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 18304-18914.000001 s.
```

<!-- signal: value, 18304-18914.000001 s, 3597 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 18304-18914.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 18914-36164.000001 s, 105701 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 18914-36164.000001 s.
```

<!-- signal: value, 18914-36164.000001 s, 105701 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 18914-36164.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: log_id, 36164-36164.000001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 36164-36164.000001 s.
```

<!-- signal: value, 36164-36164.000001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 36164-36164.000001 s.
```

```text
        Source: part 00005
```

<!-- signal: log_id, 36164-36194.000001 s, 383 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 36164-36194.000001 s.
```

<!-- signal: value, 36164-36194.000001 s, 383 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 36164-36194.000001 s.
```

```text
        Source: part 00006
```

<!-- signal: log_id, 36194-42313.000001 s, 106085 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 36194-42313.000001 s.
```

<!-- signal: value, 36194-42313.000001 s, 106085 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 36194-42313.000001 s.
```

```text
        Source: part 00007
```

<!-- signal: log_id, 42313-44843.000001 s, 49974 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 42313-44843.000001 s.
```

<!-- signal: value, 42313-44843.000001 s, 49974 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 42313-44843.000001 s.
```

```text
        Source: part 00008
```

<!-- signal: log_id, 44843-50314.000001 s, 106323 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 44843-50314.000001 s.
```

<!-- signal: value, 44843-50314.000001 s, 106323 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 44843-50314.000001 s.
```

```text
        Source: part 00009
```

<!-- signal: log_id, 50314-55904.000001 s, 106323 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 50314-55904.000001 s.
```

<!-- signal: value, 50314-55904.000001 s, 106323 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 50314-55904.000001 s.
```

```text
        Source: part 00010
```

<!-- signal: log_id, 55904-58394.000001 s, 49498 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 55904-58394.000001 s.
```

<!-- signal: value, 55904-58394.000001 s, 49498 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 55904-58394.000001 s.
```

```text
        Source: part 00011
```

<!-- signal: log_id, 58394-63494.000001 s, 106278 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 58394-63494.000001 s.
```

<!-- signal: value, 58394-63494.000001 s, 106278 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 58394-63494.000001 s.
```

```text
        Source: part 00012
```

<!-- signal: log_id, 63494-63494.000001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 63494-63494.000001 s.
```

<!-- signal: value, 63494-63494.000001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 63494-63494.000001 s.
```

```text
        Source: part 00013
```

<!-- signal: log_id, 63494-68153.000001 s, 106277 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 63494-68153.000001 s.
```

<!-- signal: value, 63494-68153.000001 s, 106277 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 63494-68153.000001 s.
```

```text
        Source: part 00014
```

<!-- signal: log_id, 68153-68153.000001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 68153-68153.000001 s.
```

<!-- signal: value, 68153-68153.000001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 68153-68153.000001 s.
```

```text
        Source: part 00015
```

<!-- signal: log_id, 68153-70244.000001 s, 49584 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 68153-70244.000001 s.
```

<!-- signal: value, 68153-70244.000001 s, 49584 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 68153-70244.000001 s.
```

```text
        Source: part 00016
```

<!-- signal: log_id, 70244-75213.000001 s, 106271 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 70244-75213.000001 s.
```

<!-- signal: value, 70244-75213.000001 s, 106271 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 70244-75213.000001 s.
```

```text
        Source: part 00017
```

<!-- signal: log_id, 75213-75213.000001 s, 55 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 75213-75213.000001 s.
```

<!-- signal: value, 75213-75213.000001 s, 55 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 75213-75213.000001 s.
```

```text
        Source: part 00018
```

<!-- signal: log_id, 75213-86394.000001 s, 105766 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 75213-86394.000001 s.
```

<!-- signal: value, 75213-86394.000001 s, 105766 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 75213-86394.000001 s.
```

```text
      Source: cmdb_id=recommendationservice-0, log_name=log_recommendationservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 2-42612.000001 s, 50052 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 2-42612.000001 s.
```

<!-- signal: value, 2-42612.000001 s, 50052 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 2-42612.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 42612-71492.000001 s, 85765 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 42612-71492.000001 s.
```

<!-- signal: value, 42612-71492.000001 s, 85765 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 42612-71492.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 71492-71502.000001 s, 42 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 71492-71502.000001 s.
```

<!-- signal: value, 71492-71502.000001 s, 42 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 71492-71502.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 71502-86393.000001 s, 27194 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 71502-86393.000001 s.
```

<!-- signal: value, 71502-86393.000001 s, 27194 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 71502-86393.000001 s.
```

```text
      Source: cmdb_id=recommendationservice-1, log_name=log_recommendationservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 6-55306.000001 s, 85460 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 6-55306.000001 s.
```

<!-- signal: value, 6-55306.000001 s, 85460 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 6-55306.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 55306-76057.000001 s, 63683 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 55306-76057.000001 s.
```

<!-- signal: value, 55306-76057.000001 s, 63683 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 55306-76057.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 76057-86397.000001 s, 13952 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 76057-86397.000001 s.
```

<!-- signal: value, 76057-86397.000001 s, 13952 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 76057-86397.000001 s.
```

```text
      Source: cmdb_id=recommendationservice-2, log_name=log_recommendationservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 0-55480.000001 s, 85913 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 0-55480.000001 s.
```

<!-- signal: value, 0-55480.000001 s, 85913 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 0-55480.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 55480-86391.000001 s, 77154 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 55480-86391.000001 s.
```

<!-- signal: value, 55480-86391.000001 s, 77154 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 55480-86391.000001 s.
```

```text
      Source: cmdb_id=redis-cart-0, log_name=log_redis-cart-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 946-84466.000001 s, 117 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 946-84466.000001 s.
```

<!-- signal: value, 946-84466.000001 s, 117 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 946-84466.000001 s.
```

```text
      Source: cmdb_id=shippingservice-0, log_name=log_shippingservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 3-86394.000001 s, 49402 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 3-86394.000001 s.
```

<!-- signal: value, 3-86394.000001 s, 49402 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 3-86394.000001 s.
```

```text
      Source: cmdb_id=shippingservice-1, log_name=log_shippingservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 6-66087.000001 s, 35606 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 6-66087.000001 s.
```

<!-- signal: value, 6-66087.000001 s, 35606 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 6-66087.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 66087-86397.000001 s, 13744 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 66087-86397.000001 s.
```

<!-- signal: value, 66087-86397.000001 s, 13744 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 66087-86397.000001 s.
```

```text
      Source: cmdb_id=shippingservice-2, log_name=log_shippingservice-envoy_gateway
        Source: part 00000
```

<!-- signal: log_id, 2-86393.000001 s, 49429 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_proxy log_id, 2-86393.000001 s.
```

<!-- signal: value, 2-86393.000001 s, 49429 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_proxy value, 2-86393.000001 s.
```

```text
    Source: log_service.csv
      Source: cmdb_id=adservice-0, log_name=log_adservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 0-38310.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 0-38310.000001 s.
```

<!-- signal: value, 0-38310.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 0-38310.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 38310-50644.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 38310-50644.000001 s.
```

<!-- signal: value, 38310-50644.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 38310-50644.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 50644-62517.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 50644-62517.000001 s.
```

<!-- signal: value, 50644-62517.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 50644-62517.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 62517-72795.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 62517-72795.000001 s.
```

<!-- signal: value, 62517-72795.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 62517-72795.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: log_id, 72795-86398.000001 s, 170164 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 72795-86398.000001 s.
```

<!-- signal: value, 72795-86398.000001 s, 170164 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 72795-86398.000001 s.
```

```text
      Source: cmdb_id=cartservice-0, log_name=log_cartservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 0-21207.000001 s, 91980 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 0-21207.000001 s.
```

<!-- signal: value, 0-21207.000001 s, 91980 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 0-21207.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 21207-49085.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 21207-49085.000001 s.
```

<!-- signal: value, 21207-49085.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 21207-49085.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 49087-65317.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 49087-65317.000001 s.
```

<!-- signal: value, 49087-65317.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 49087-65317.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 65317-86399.000001 s, 261154 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 65317-86399.000001 s.
```

<!-- signal: value, 65317-86399.000001 s, 261154 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 65317-86399.000001 s.
```

```text
      Source: cmdb_id=cartservice-1, log_name=log_cartservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 1-218.000001 s, 990 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 1-218.000001 s.
```

<!-- signal: value, 1-218.000001 s, 990 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 1-218.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 218-43314.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 218-43314.000001 s.
```

<!-- signal: value, 218-43314.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 218-43314.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 43315-60090.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 43315-60090.000001 s.
```

<!-- signal: value, 43315-60090.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 43315-60090.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 60090-74777.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 60090-74777.000001 s.
```

<!-- signal: value, 60090-74777.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 60090-74777.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: log_id, 74777-86399.000001 s, 90017 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 74777-86399.000001 s.
```

<!-- signal: value, 74777-86399.000001 s, 90017 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 74777-86399.000001 s.
```

```text
      Source: cmdb_id=cartservice-2, log_name=log_cartservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 1-37024.000001 s, 172127 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 1-37024.000001 s.
```

<!-- signal: value, 1-37024.000001 s, 172127 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 1-37024.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 37024-54339.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 37024-54339.000001 s.
```

<!-- signal: value, 37024-54339.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 37024-54339.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 54339-69583.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 54339-69583.000001 s.
```

<!-- signal: value, 54339-69583.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 54339-69583.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: log_id, 69583-86399.000001 s, 181042 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 69583-86399.000001 s.
```

<!-- signal: value, 69583-86399.000001 s, 181042 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 69583-86399.000001 s.
```

```text
      Source: cmdb_id=checkoutservice-0, log_name=log_checkoutservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 10-86335.000001 s, 12168 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 10-86335.000001 s.
```

<!-- signal: value, 10-86335.000001 s, 12168 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 10-86335.000001 s.
```

```text
      Source: cmdb_id=checkoutservice-1, log_name=log_checkoutservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 108-86362.000001 s, 12171 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 108-86362.000001 s.
```

<!-- signal: value, 108-86362.000001 s, 12171 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 108-86362.000001 s.
```

```text
      Source: cmdb_id=checkoutservice-2, log_name=log_checkoutservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 96-86361.000001 s, 12172 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 96-86361.000001 s.
```

<!-- signal: value, 96-86361.000001 s, 12172 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 96-86361.000001 s.
```

```text
      Source: cmdb_id=currencyservice-0, log_name=log_currencyservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 0-16845.000001 s, 44591 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 0-16845.000001 s.
```

<!-- signal: value, 0-16845.000001 s, 44591 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 0-16845.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 16845-58660.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 16845-58660.000001 s.
```

<!-- signal: value, 16845-58660.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 16845-58660.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 58660-86399.000001 s, 229069 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 58660-86399.000001 s.
```

<!-- signal: value, 58660-86399.000001 s, 229069 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 58660-86399.000001 s.
```

```text
      Source: cmdb_id=currencyservice-1, log_name=log_currencyservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 0-12493.000001 s, 33075 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 0-12493.000001 s.
```

<!-- signal: value, 0-12493.000001 s, 33075 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 0-12493.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 12494-57492.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 12494-57492.000001 s.
```

<!-- signal: value, 12494-57492.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 12494-57492.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 57492-86399.000001 s, 240401 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 57492-86399.000001 s.
```

<!-- signal: value, 57492-86399.000001 s, 240401 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 57492-86399.000001 s.
```

```text
      Source: cmdb_id=currencyservice-2, log_name=log_currencyservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 0-8166.000001 s, 21743 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 0-8166.000001 s.
```

<!-- signal: value, 0-8166.000001 s, 21743 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 0-8166.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 8166-56305.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 8166-56305.000001 s.
```

<!-- signal: value, 8166-56305.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 8166-56305.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: log_id, 56305-86399.000001 s, 252061 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 56305-86399.000001 s.
```

<!-- signal: value, 56305-86399.000001 s, 252061 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 56305-86399.000001 s.
```

```text
      Source: cmdb_id=emailservice-0, log_name=log_emailservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 108-86362.000001 s, 4057 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 108-86362.000001 s.
```

<!-- signal: value, 108-86362.000001 s, 4057 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 108-86362.000001 s.
```

```text
      Source: cmdb_id=emailservice-1, log_name=log_emailservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 98-86314.000001 s, 4056 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 98-86314.000001 s.
```

<!-- signal: value, 98-86314.000001 s, 4056 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 98-86314.000001 s.
```

```text
      Source: cmdb_id=emailservice-2, log_name=log_emailservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 10-53823.000001 s, 1970 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 10-53823.000001 s.
```

<!-- signal: value, 10-53823.000001 s, 1970 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 10-53823.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 53833-86302.000001 s, 2086 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 53833-86302.000001 s.
```

<!-- signal: value, 53833-86302.000001 s, 2086 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 53833-86302.000001 s.
```

```text
      Source: cmdb_id=frontend-0, log_name=log_frontend-service_application
        Source: part 00000
```

<!-- signal: log_id, 0-65733.000001 s, 260058 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 0-65733.000001 s.
```

<!-- signal: value, 0-65733.000001 s, 260058 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 0-65733.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 65733-86399.000001 s, 94894 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 65733-86399.000001 s.
```

<!-- signal: value, 65733-86399.000001 s, 94894 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 65733-86399.000001 s.
```

```text
      Source: cmdb_id=frontend-1, log_name=log_frontend-service_application
        Source: part 00000
```

<!-- signal: log_id, 2-64192.000001 s, 167250 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 2-64192.000001 s.
```

<!-- signal: value, 2-64192.000001 s, 167250 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 2-64192.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 64192-86396.000001 s, 84688 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 64192-86396.000001 s.
```

<!-- signal: value, 64192-86396.000001 s, 84688 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 64192-86396.000001 s.
```

```text
      Source: cmdb_id=frontend-2, log_name=log_frontend-service_application
        Source: part 00000
```

<!-- signal: log_id, 0-52213.000001 s, 177456 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 0-52213.000001 s.
```

<!-- signal: value, 0-52213.000001 s, 177456 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 0-52213.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 52213-86399.000001 s, 203089 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 52213-86399.000001 s.
```

<!-- signal: value, 52213-86399.000001 s, 203089 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 52213-86399.000001 s.
```

```text
      Source: cmdb_id=paymentservice-0, log_name=log_paymentservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 10-86361.000001 s, 8114 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 10-86361.000001 s.
```

<!-- signal: value, 10-86361.000001 s, 8114 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 10-86361.000001 s.
```

```text
      Source: cmdb_id=paymentservice-1, log_name=log_paymentservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 96-86362.000001 s, 8114 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 96-86362.000001 s.
```

<!-- signal: value, 96-86362.000001 s, 8114 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 96-86362.000001 s.
```

```text
      Source: cmdb_id=paymentservice-2, log_name=log_paymentservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 121-86335.000001 s, 8110 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 121-86335.000001 s.
```

<!-- signal: value, 121-86335.000001 s, 8110 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 121-86335.000001 s.
```

```text
      Source: cmdb_id=productcatalogservice-0, log_name=log_productcatalogservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 34724-35150.000001 s, 37 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 34724-35150.000001 s.
```

<!-- signal: value, 34724-35150.000001 s, 37 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 34724-35150.000001 s.
```

```text
      Source: cmdb_id=productcatalogservice-1, log_name=log_productcatalogservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 34698-38687.000001 s, 37 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 34698-38687.000001 s.
```

<!-- signal: value, 34698-38687.000001 s, 37 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 34698-38687.000001 s.
```

```text
      Source: cmdb_id=productcatalogservice-2, log_name=log_productcatalogservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 34706-38283.000001 s, 42 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 34706-38283.000001 s.
```

<!-- signal: value, 34706-38283.000001 s, 42 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 34706-38283.000001 s.
```

```text
      Source: cmdb_id=recommendationservice-0, log_name=log_recommendationservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 1-53114.000001 s, 34601 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 1-53114.000001 s.
```

<!-- signal: value, 1-53114.000001 s, 34601 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 1-53114.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 53114-86399.000001 s, 38509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 53114-86399.000001 s.
```

<!-- signal: value, 53114-86399.000001 s, 38509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 53114-86399.000001 s.
```

```text
      Source: cmdb_id=recommendationservice-1, log_name=log_recommendationservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 0-86399.000001 s, 73111 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 0-86399.000001 s.
```

<!-- signal: value, 0-86399.000001 s, 73111 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 0-86399.000001 s.
```

```text
      Source: cmdb_id=recommendationservice-2, log_name=log_recommendationservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 1-86398.000001 s, 73110 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 1-86398.000001 s.
```

<!-- signal: value, 1-86398.000001 s, 73110 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 1-86398.000001 s.
```

```text
      Source: cmdb_id=redis-cart-0, log_name=log_redis-cart-service_application
        Source: part 00000
```

<!-- signal: log_id, 427-86007.000001 s, 1125 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 427-86007.000001 s.
```

<!-- signal: value, 427-86007.000001 s, 1125 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 427-86007.000001 s.
```

```text
      Source: cmdb_id=shippingservice-0, log_name=log_shippingservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 1-86396.000001 s, 56808 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 1-86396.000001 s.
```

<!-- signal: value, 1-86396.000001 s, 56808 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 1-86396.000001 s.
```

```text
      Source: cmdb_id=shippingservice-1, log_name=log_shippingservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 7-45690.000001 s, 19481 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 7-45690.000001 s.
```

<!-- signal: value, 7-45690.000001 s, 19481 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 7-45690.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: log_id, 45690-86394.000001 s, 37323 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 45690-86394.000001 s.
```

<!-- signal: value, 45690-86394.000001 s, 37323 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 45690-86394.000001 s.
```

```text
      Source: cmdb_id=shippingservice-2, log_name=log_shippingservice-service_application
        Source: part 00000
```

<!-- signal: log_id, 1-86399.000001 s, 56812 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel log_id: OpenRCA log_service log_id, 1-86399.000001 s.
```

<!-- signal: value, 1-86399.000001 s, 56812 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel value: OpenRCA log_service value, 1-86399.000001 s.
```

```text
  Source: metrics
    Source: metric_container.csv
      Source: all rows
        Source: part 00000
```

<!-- signal: cmdb_id, 0-6120.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 0-6120.000001 s.
```

<!-- signal: kpi_name, 0-6120.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 0-6120.000001 s.
```

<!-- signal: value, 0-6120.000001 s, 262144 values -->
![value](../229/signal-443-value.svg)

```text
          Channel value: OpenRCA metric_container value, 0-6120.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: cmdb_id, 6120-12300.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 6120-12300.000001 s.
```

<!-- signal: kpi_name, 6120-12300.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 6120-12300.000001 s.
```

<!-- signal: value, 6120-12300.000001 s, 262144 values -->
![value](../229/signal-446-value.svg)

```text
          Channel value: OpenRCA metric_container value, 6120-12300.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: cmdb_id, 12300-18480.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 12300-18480.000001 s.
```

<!-- signal: kpi_name, 12300-18480.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 12300-18480.000001 s.
```

<!-- signal: value, 12300-18480.000001 s, 262144 values -->
![value](../229/signal-449-value.svg)

```text
          Channel value: OpenRCA metric_container value, 12300-18480.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: cmdb_id, 18480-24660.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 18480-24660.000001 s.
```

<!-- signal: kpi_name, 18480-24660.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 18480-24660.000001 s.
```

<!-- signal: value, 18480-24660.000001 s, 262144 values -->
![value](../229/signal-452-value.svg)

```text
          Channel value: OpenRCA metric_container value, 18480-24660.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: cmdb_id, 24660-30840.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 24660-30840.000001 s.
```

<!-- signal: kpi_name, 24660-30840.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 24660-30840.000001 s.
```

<!-- signal: value, 24660-30840.000001 s, 262144 values -->
![value](../229/signal-455-value.svg)

```text
          Channel value: OpenRCA metric_container value, 24660-30840.000001 s.
```

```text
        Source: part 00005
```

<!-- signal: cmdb_id, 30840-37020.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 30840-37020.000001 s.
```

<!-- signal: kpi_name, 30840-37020.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 30840-37020.000001 s.
```

<!-- signal: value, 30840-37020.000001 s, 262144 values -->
![value](../229/signal-458-value.svg)

```text
          Channel value: OpenRCA metric_container value, 30840-37020.000001 s.
```

```text
        Source: part 00006
```

<!-- signal: cmdb_id, 37020-43140.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 37020-43140.000001 s.
```

<!-- signal: kpi_name, 37020-43140.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 37020-43140.000001 s.
```

<!-- signal: value, 37020-43140.000001 s, 262144 values -->
![value](../229/signal-461-value.svg)

```text
          Channel value: OpenRCA metric_container value, 37020-43140.000001 s.
```

```text
        Source: part 00007
```

<!-- signal: cmdb_id, 43140-49320.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 43140-49320.000001 s.
```

<!-- signal: kpi_name, 43140-49320.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 43140-49320.000001 s.
```

<!-- signal: value, 43140-49320.000001 s, 262144 values -->
![value](../229/signal-464-value.svg)

```text
          Channel value: OpenRCA metric_container value, 43140-49320.000001 s.
```

```text
        Source: part 00008
```

<!-- signal: cmdb_id, 49320-55440.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 49320-55440.000001 s.
```

<!-- signal: kpi_name, 49320-55440.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 49320-55440.000001 s.
```

<!-- signal: value, 49320-55440.000001 s, 262144 values -->
![value](../229/signal-467-value.svg)

```text
          Channel value: OpenRCA metric_container value, 49320-55440.000001 s.
```

```text
        Source: part 00009
```

<!-- signal: cmdb_id, 55440-61620.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 55440-61620.000001 s.
```

<!-- signal: kpi_name, 55440-61620.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 55440-61620.000001 s.
```

<!-- signal: value, 55440-61620.000001 s, 262144 values -->
![value](../229/signal-470-value.svg)

```text
          Channel value: OpenRCA metric_container value, 55440-61620.000001 s.
```

```text
        Source: part 00010
```

<!-- signal: cmdb_id, 61620-67800.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 61620-67800.000001 s.
```

<!-- signal: kpi_name, 61620-67800.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 61620-67800.000001 s.
```

<!-- signal: value, 61620-67800.000001 s, 262144 values -->
![value](../229/signal-473-value.svg)

```text
          Channel value: OpenRCA metric_container value, 61620-67800.000001 s.
```

```text
        Source: part 00011
```

<!-- signal: cmdb_id, 67800-73920.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 67800-73920.000001 s.
```

<!-- signal: kpi_name, 67800-73920.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 67800-73920.000001 s.
```

<!-- signal: value, 67800-73920.000001 s, 262144 values -->
![value](../229/signal-476-value.svg)

```text
          Channel value: OpenRCA metric_container value, 67800-73920.000001 s.
```

```text
        Source: part 00012
```

<!-- signal: cmdb_id, 73920-80040.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 73920-80040.000001 s.
```

<!-- signal: kpi_name, 73920-80040.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 73920-80040.000001 s.
```

<!-- signal: value, 73920-80040.000001 s, 262144 values -->
![value](../229/signal-479-value.svg)

```text
          Channel value: OpenRCA metric_container value, 73920-80040.000001 s.
```

```text
        Source: part 00013
```

<!-- signal: cmdb_id, 80040-86160.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 80040-86160.000001 s.
```

<!-- signal: kpi_name, 80040-86160.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 80040-86160.000001 s.
```

<!-- signal: value, 80040-86160.000001 s, 262144 values -->
![value](../229/signal-482-value.svg)

```text
          Channel value: OpenRCA metric_container value, 80040-86160.000001 s.
```

```text
        Source: part 00014
```

<!-- signal: cmdb_id, 86160-86340.000001 s, 8871 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 86160-86340.000001 s.
```

<!-- signal: kpi_name, 86160-86340.000001 s, 8871 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_container kpi_name, 86160-86340.000001 s.
```

<!-- signal: value, 86160-86340.000001 s, 8871 values -->
![value](../229/signal-485-value.svg)

```text
          Channel value: OpenRCA metric_container value, 86160-86340.000001 s.
```

```text
    Source: metric_mesh.csv
      Source: all rows
        Source: part 00000
```

<!-- signal: cmdb_id, 0-12720.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_mesh cmdb_id, 0-12720.000001 s.
```

<!-- signal: kpi_name, 0-12720.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_mesh kpi_name, 0-12720.000001 s.
```

<!-- signal: value, 0-12720.000001 s, 262144 values -->
![value](../229/signal-488-value.svg)

```text
          Channel value: OpenRCA metric_mesh value, 0-12720.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: cmdb_id, 12720-25380.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_mesh cmdb_id, 12720-25380.000001 s.
```

<!-- signal: kpi_name, 12720-25380.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_mesh kpi_name, 12720-25380.000001 s.
```

<!-- signal: value, 12720-25380.000001 s, 262144 values -->
![value](../229/signal-491-value.svg)

```text
          Channel value: OpenRCA metric_mesh value, 12720-25380.000001 s.
```

```text
        Source: part 00002
```

<!-- signal: cmdb_id, 25380-37920.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_mesh cmdb_id, 25380-37920.000001 s.
```

<!-- signal: kpi_name, 25380-37920.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_mesh kpi_name, 25380-37920.000001 s.
```

<!-- signal: value, 25380-37920.000001 s, 262144 values -->
![value](../229/signal-494-value.svg)

```text
          Channel value: OpenRCA metric_mesh value, 25380-37920.000001 s.
```

```text
        Source: part 00003
```

<!-- signal: cmdb_id, 37920-49800.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_mesh cmdb_id, 37920-49800.000001 s.
```

<!-- signal: kpi_name, 37920-49800.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_mesh kpi_name, 37920-49800.000001 s.
```

<!-- signal: value, 37920-49800.000001 s, 262144 values -->
![value](../229/signal-497-value.svg)

```text
          Channel value: OpenRCA metric_mesh value, 37920-49800.000001 s.
```

```text
        Source: part 00004
```

<!-- signal: cmdb_id, 49800-61740.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_mesh cmdb_id, 49800-61740.000001 s.
```

<!-- signal: kpi_name, 49800-61740.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_mesh kpi_name, 49800-61740.000001 s.
```

<!-- signal: value, 49800-61740.000001 s, 262144 values -->
![value](../229/signal-500-value.svg)

```text
          Channel value: OpenRCA metric_mesh value, 49800-61740.000001 s.
```

```text
        Source: part 00005
```

<!-- signal: cmdb_id, 61740-73440.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_mesh cmdb_id, 61740-73440.000001 s.
```

<!-- signal: kpi_name, 61740-73440.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_mesh kpi_name, 61740-73440.000001 s.
```

<!-- signal: value, 61740-73440.000001 s, 262144 values -->
![value](../229/signal-503-value.svg)

```text
          Channel value: OpenRCA metric_mesh value, 61740-73440.000001 s.
```

```text
        Source: part 00006
```

<!-- signal: cmdb_id, 73440-85080.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_mesh cmdb_id, 73440-85080.000001 s.
```

<!-- signal: kpi_name, 73440-85080.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_mesh kpi_name, 73440-85080.000001 s.
```

<!-- signal: value, 73440-85080.000001 s, 262144 values -->
![value](../229/signal-506-value.svg)

```text
          Channel value: OpenRCA metric_mesh value, 73440-85080.000001 s.
```

```text
        Source: part 00007
```

<!-- signal: cmdb_id, 85080-86340.000001 s, 29312 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_mesh cmdb_id, 85080-86340.000001 s.
```

<!-- signal: kpi_name, 85080-86340.000001 s, 29312 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel kpi_name: OpenRCA metric_mesh kpi_name, 85080-86340.000001 s.
```

<!-- signal: value, 85080-86340.000001 s, 29312 values -->
![value](../229/signal-509-value.svg)

```text
          Channel value: OpenRCA metric_mesh value, 85080-86340.000001 s.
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
![value](../229/signal-512-value.svg)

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
![value](../229/signal-515-value.svg)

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
![value](../229/signal-518-value.svg)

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
![value](../229/signal-521-value.svg)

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
![value](../229/signal-524-value.svg)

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
![value](../229/signal-527-value.svg)

```text
          Channel value: OpenRCA metric_runtime value, 70800-86340.000001 s.
```

```text
    Source: metric_service.csv
      Source: service=adservice-grpc
        Source: part 00000
```

<!-- signal: count, 0-86340.000001 s, 1440 values -->
![count](../229/signal-528-count.svg)

```text
          Channel count: OpenRCA metric_service count, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1440 values -->
![mrt](../229/signal-529-mrt.svg)

```text
          Channel mrt: OpenRCA metric_service mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1440 values -->
![rr](../229/signal-530-rr.svg)

```text
          Channel rr: OpenRCA metric_service rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1440 values -->
![sr](../229/signal-531-sr.svg)

```text
          Channel sr: OpenRCA metric_service sr, 0-86340.000001 s.
```

```text
      Source: service=adservice-http
        Source: part 00000
```

<!-- signal: count, 0-86340.000001 s, 1440 values -->
![count](../229/signal-532-count.svg)

```text
          Channel count: OpenRCA metric_service count, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1440 values -->
![mrt](../229/signal-533-mrt.svg)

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
![count](../229/signal-536-count.svg)

```text
          Channel count: OpenRCA metric_service count, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1440 values -->
![mrt](../229/signal-537-mrt.svg)

```text
          Channel mrt: OpenRCA metric_service mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1440 values -->
![rr](../229/signal-538-rr.svg)

```text
          Channel rr: OpenRCA metric_service rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1440 values -->
![sr](../229/signal-539-sr.svg)

```text
          Channel sr: OpenRCA metric_service sr, 0-86340.000001 s.
```

```text
      Source: service=checkoutservice-grpc
        Source: part 00000
```

<!-- signal: count, 0-86340.000001 s, 1440 values -->
![count](../229/signal-540-count.svg)

```text
          Channel count: OpenRCA metric_service count, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1440 values -->
![mrt](../229/signal-541-mrt.svg)

```text
          Channel mrt: OpenRCA metric_service mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1440 values -->
![rr](../229/signal-542-rr.svg)

```text
          Channel rr: OpenRCA metric_service rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1440 values -->
![sr](../229/signal-543-sr.svg)

```text
          Channel sr: OpenRCA metric_service sr, 0-86340.000001 s.
```

```text
      Source: service=currencyservice-grpc
        Source: part 00000
```

<!-- signal: count, 0-86340.000001 s, 1440 values -->
![count](../229/signal-544-count.svg)

```text
          Channel count: OpenRCA metric_service count, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1440 values -->
![mrt](../229/signal-545-mrt.svg)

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
![count](../229/signal-548-count.svg)

```text
          Channel count: OpenRCA metric_service count, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1440 values -->
![mrt](../229/signal-549-mrt.svg)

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
![count](../229/signal-552-count.svg)

```text
          Channel count: OpenRCA metric_service count, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1440 values -->
![mrt](../229/signal-553-mrt.svg)

```text
          Channel mrt: OpenRCA metric_service mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1440 values -->
![rr](../229/signal-554-rr.svg)

```text
          Channel rr: OpenRCA metric_service rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1440 values -->
![sr](../229/signal-555-sr.svg)

```text
          Channel sr: OpenRCA metric_service sr, 0-86340.000001 s.
```

```text
      Source: service=paymentservice-grpc
        Source: part 00000
```

<!-- signal: count, 0-86340.000001 s, 1440 values -->
![count](../229/signal-556-count.svg)

```text
          Channel count: OpenRCA metric_service count, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1440 values -->
![mrt](../229/signal-557-mrt.svg)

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

<!-- signal: count, 0-86340.000001 s, 1434 values -->
![count](../229/signal-560-count.svg)

```text
          Channel count: OpenRCA metric_service count, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1434 values -->
![mrt](../229/signal-561-mrt.svg)

```text
          Channel mrt: OpenRCA metric_service mrt, 0-86340.000001 s.
```

<!-- signal: rr, 0-86340.000001 s, 1434 values -->
![rr](../229/signal-562-rr.svg)

```text
          Channel rr: OpenRCA metric_service rr, 0-86340.000001 s.
```

<!-- signal: sr, 0-86340.000001 s, 1434 values -->
![sr](../229/signal-563-sr.svg)

```text
          Channel sr: OpenRCA metric_service sr, 0-86340.000001 s.
```

```text
      Source: service=recommendationservice-grpc
        Source: part 00000
```

<!-- signal: count, 0-86340.000001 s, 1440 values -->
![count](../229/signal-564-count.svg)

```text
          Channel count: OpenRCA metric_service count, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1440 values -->
![mrt](../229/signal-565-mrt.svg)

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
      Source: service=shippingservice-grpc
        Source: part 00000
```

<!-- signal: count, 0-86340.000001 s, 1440 values -->
![count](../229/signal-568-count.svg)

```text
          Channel count: OpenRCA metric_service count, 0-86340.000001 s.
```

<!-- signal: mrt, 0-86340.000001 s, 1440 values -->
![mrt](../229/signal-569-mrt.svg)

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

<!-- signal: cmdb_id, 0.217-3800.961001 s, 199506 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 0.217-3800.961001 s.
```

<!-- signal: duration, 0.217-3800.961001 s, 199506 values -->
![duration](../229/signal-573-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 0.217-3800.961001 s.
```

<!-- signal: operation_name, 0.217-3800.961001 s, 199506 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 0.217-3800.961001 s.
```

<!-- signal: parent_span, 0.217-3800.961001 s, 199506 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 0.217-3800.961001 s.
```

<!-- signal: span_id, 0.217-3800.961001 s, 199506 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 0.217-3800.961001 s.
```

<!-- signal: status_code, 0.217-3800.961001 s, 199506 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 0.217-3800.961001 s.
```

<!-- signal: trace_id, 0.217-3800.961001 s, 199506 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 0.217-3800.961001 s.
```

<!-- signal: type, 0.217-3800.961001 s, 199506 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 0.217-3800.961001 s.
```

```text
        Source: part 00001
```

<!-- signal: cmdb_id, 3800.962-5001.637001 s, 62638 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 3800.962-5001.637001 s.
```

<!-- signal: duration, 3800.962-5001.637001 s, 62638 values -->
![duration](../229/signal-581-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 3800.962-5001.637001 s.
```

<!-- signal: operation_name, 3800.962-5001.637001 s, 62638 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 3800.962-5001.637001 s.
```

<!-- signal: parent_span, 3800.962-5001.637001 s, 62638 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 3800.962-5001.637001 s.
```

<!-- signal: span_id, 3800.962-5001.637001 s, 62638 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 3800.962-5001.637001 s.
```

<!-- signal: status_code, 3800.962-5001.637001 s, 62638 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 3800.962-5001.637001 s.
```

<!-- signal: trace_id, 3800.962-5001.637001 s, 62638 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 3800.962-5001.637001 s.
```

<!-- signal: type, 3800.962-5001.637001 s, 62638 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 3800.962-5001.637001 s.
```

```text
        Source: part 00002
```

<!-- signal: cmdb_id, 5001.638-8826.831001 s, 199502 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 5001.638-8826.831001 s.
```

<!-- signal: duration, 5001.638-8826.831001 s, 199502 values -->
![duration](../229/signal-589-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 5001.638-8826.831001 s.
```

<!-- signal: operation_name, 5001.638-8826.831001 s, 199502 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 5001.638-8826.831001 s.
```

<!-- signal: parent_span, 5001.638-8826.831001 s, 199502 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 5001.638-8826.831001 s.
```

<!-- signal: span_id, 5001.638-8826.831001 s, 199502 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 5001.638-8826.831001 s.
```

<!-- signal: status_code, 5001.638-8826.831001 s, 199502 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 5001.638-8826.831001 s.
```

<!-- signal: trace_id, 5001.638-8826.831001 s, 199502 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 5001.638-8826.831001 s.
```

<!-- signal: type, 5001.638-8826.831001 s, 199502 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 5001.638-8826.831001 s.
```

```text
        Source: part 00003
```

<!-- signal: cmdb_id, 8826.836-8826.841001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 8826.836-8826.841001 s.
```

<!-- signal: duration, 8826.836-8826.841001 s, 4 values -->
![duration](../229/signal-597-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 8826.836-8826.841001 s.
```

<!-- signal: operation_name, 8826.836-8826.841001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 8826.836-8826.841001 s.
```

<!-- signal: parent_span, 8826.836-8826.841001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 8826.836-8826.841001 s.
```

<!-- signal: span_id, 8826.836-8826.841001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 8826.836-8826.841001 s.
```

<!-- signal: status_code, 8826.836-8826.841001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 8826.836-8826.841001 s.
```

<!-- signal: trace_id, 8826.836-8826.841001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 8826.836-8826.841001 s.
```

<!-- signal: type, 8826.836-8826.841001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 8826.836-8826.841001 s.
```

```text
        Source: part 00004
```

<!-- signal: cmdb_id, 8826.848-10032.257001 s, 62638 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 8826.848-10032.257001 s.
```

<!-- signal: duration, 8826.848-10032.257001 s, 62638 values -->
![duration](../229/signal-605-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 8826.848-10032.257001 s.
```

<!-- signal: operation_name, 8826.848-10032.257001 s, 62638 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 8826.848-10032.257001 s.
```

<!-- signal: parent_span, 8826.848-10032.257001 s, 62638 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 8826.848-10032.257001 s.
```

<!-- signal: span_id, 8826.848-10032.257001 s, 62638 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 8826.848-10032.257001 s.
```

<!-- signal: status_code, 8826.848-10032.257001 s, 62638 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 8826.848-10032.257001 s.
```

<!-- signal: trace_id, 8826.848-10032.257001 s, 62638 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 8826.848-10032.257001 s.
```

<!-- signal: type, 8826.848-10032.257001 s, 62638 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 8826.848-10032.257001 s.
```

```text
        Source: part 00005
```

<!-- signal: cmdb_id, 10032.258-13836.192001 s, 199500 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 10032.258-13836.192001 s.
```

<!-- signal: duration, 10032.258-13836.192001 s, 199500 values -->
![duration](../229/signal-613-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 10032.258-13836.192001 s.
```

<!-- signal: operation_name, 10032.258-13836.192001 s, 199500 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 10032.258-13836.192001 s.
```

<!-- signal: parent_span, 10032.258-13836.192001 s, 199500 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 10032.258-13836.192001 s.
```

<!-- signal: span_id, 10032.258-13836.192001 s, 199500 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 10032.258-13836.192001 s.
```

<!-- signal: status_code, 10032.258-13836.192001 s, 199500 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 10032.258-13836.192001 s.
```

<!-- signal: trace_id, 10032.258-13836.192001 s, 199500 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 10032.258-13836.192001 s.
```

<!-- signal: type, 10032.258-13836.192001 s, 199500 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 10032.258-13836.192001 s.
```

```text
        Source: part 00006
```

<!-- signal: cmdb_id, 13836.196-15044.849001 s, 62644 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 13836.196-15044.849001 s.
```

<!-- signal: duration, 13836.196-15044.849001 s, 62644 values -->
![duration](../229/signal-621-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 13836.196-15044.849001 s.
```

<!-- signal: operation_name, 13836.196-15044.849001 s, 62644 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 13836.196-15044.849001 s.
```

<!-- signal: parent_span, 13836.196-15044.849001 s, 62644 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 13836.196-15044.849001 s.
```

<!-- signal: span_id, 13836.196-15044.849001 s, 62644 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 13836.196-15044.849001 s.
```

<!-- signal: status_code, 13836.196-15044.849001 s, 62644 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 13836.196-15044.849001 s.
```

<!-- signal: trace_id, 13836.196-15044.849001 s, 62644 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 13836.196-15044.849001 s.
```

<!-- signal: type, 13836.196-15044.849001 s, 62644 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 13836.196-15044.849001 s.
```

```text
        Source: part 00007
```

<!-- signal: cmdb_id, 15044.85-18881.180001 s, 199496 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 15044.85-18881.180001 s.
```

<!-- signal: duration, 15044.85-18881.180001 s, 199496 values -->
![duration](../229/signal-629-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 15044.85-18881.180001 s.
```

<!-- signal: operation_name, 15044.85-18881.180001 s, 199496 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 15044.85-18881.180001 s.
```

<!-- signal: parent_span, 15044.85-18881.180001 s, 199496 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 15044.85-18881.180001 s.
```

<!-- signal: span_id, 15044.85-18881.180001 s, 199496 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 15044.85-18881.180001 s.
```

<!-- signal: status_code, 15044.85-18881.180001 s, 199496 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 15044.85-18881.180001 s.
```

<!-- signal: trace_id, 15044.85-18881.180001 s, 199496 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 15044.85-18881.180001 s.
```

<!-- signal: type, 15044.85-18881.180001 s, 199496 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 15044.85-18881.180001 s.
```

```text
        Source: part 00008
```

<!-- signal: cmdb_id, 18881.651-20076.531001 s, 62648 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 18881.651-20076.531001 s.
```

<!-- signal: duration, 18881.651-20076.531001 s, 62648 values -->
![duration](../229/signal-637-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 18881.651-20076.531001 s.
```

<!-- signal: operation_name, 18881.651-20076.531001 s, 62648 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 18881.651-20076.531001 s.
```

<!-- signal: parent_span, 18881.651-20076.531001 s, 62648 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 18881.651-20076.531001 s.
```

<!-- signal: span_id, 18881.651-20076.531001 s, 62648 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 18881.651-20076.531001 s.
```

<!-- signal: status_code, 18881.651-20076.531001 s, 62648 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 18881.651-20076.531001 s.
```

<!-- signal: trace_id, 18881.651-20076.531001 s, 62648 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 18881.651-20076.531001 s.
```

<!-- signal: type, 18881.651-20076.531001 s, 62648 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 18881.651-20076.531001 s.
```

```text
        Source: part 00009
```

<!-- signal: cmdb_id, 20076.532-23876.756001 s, 199502 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 20076.532-23876.756001 s.
```

<!-- signal: duration, 20076.532-23876.756001 s, 199502 values -->
![duration](../229/signal-645-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 20076.532-23876.756001 s.
```

<!-- signal: operation_name, 20076.532-23876.756001 s, 199502 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 20076.532-23876.756001 s.
```

<!-- signal: parent_span, 20076.532-23876.756001 s, 199502 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 20076.532-23876.756001 s.
```

<!-- signal: span_id, 20076.532-23876.756001 s, 199502 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 20076.532-23876.756001 s.
```

<!-- signal: status_code, 20076.532-23876.756001 s, 199502 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 20076.532-23876.756001 s.
```

<!-- signal: trace_id, 20076.532-23876.756001 s, 199502 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 20076.532-23876.756001 s.
```

<!-- signal: type, 20076.532-23876.756001 s, 199502 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 20076.532-23876.756001 s.
```

```text
        Source: part 00010
```

<!-- signal: cmdb_id, 23876.756-25090.886001 s, 62642 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 23876.756-25090.886001 s.
```

<!-- signal: duration, 23876.756-25090.886001 s, 62642 values -->
![duration](../229/signal-653-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 23876.756-25090.886001 s.
```

<!-- signal: operation_name, 23876.756-25090.886001 s, 62642 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 23876.756-25090.886001 s.
```

<!-- signal: parent_span, 23876.756-25090.886001 s, 62642 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 23876.756-25090.886001 s.
```

<!-- signal: span_id, 23876.756-25090.886001 s, 62642 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 23876.756-25090.886001 s.
```

<!-- signal: status_code, 23876.756-25090.886001 s, 62642 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 23876.756-25090.886001 s.
```

<!-- signal: trace_id, 23876.756-25090.886001 s, 62642 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 23876.756-25090.886001 s.
```

<!-- signal: type, 23876.756-25090.886001 s, 62642 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 23876.756-25090.886001 s.
```

```text
        Source: part 00011
```

<!-- signal: cmdb_id, 25090.886-28904.956001 s, 199498 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 25090.886-28904.956001 s.
```

<!-- signal: duration, 25090.886-28904.956001 s, 199498 values -->
![duration](../229/signal-661-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 25090.886-28904.956001 s.
```

<!-- signal: operation_name, 25090.886-28904.956001 s, 199498 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 25090.886-28904.956001 s.
```

<!-- signal: parent_span, 25090.886-28904.956001 s, 199498 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 25090.886-28904.956001 s.
```

<!-- signal: span_id, 25090.886-28904.956001 s, 199498 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 25090.886-28904.956001 s.
```

<!-- signal: status_code, 25090.886-28904.956001 s, 199498 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 25090.886-28904.956001 s.
```

<!-- signal: trace_id, 25090.886-28904.956001 s, 199498 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 25090.886-28904.956001 s.
```

<!-- signal: type, 25090.886-28904.956001 s, 199498 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 25090.886-28904.956001 s.
```

```text
        Source: part 00012
```

<!-- signal: cmdb_id, 28904.956-30080.833001 s, 62646 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 28904.956-30080.833001 s.
```

<!-- signal: duration, 28904.956-30080.833001 s, 62646 values -->
![duration](../229/signal-669-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 28904.956-30080.833001 s.
```

<!-- signal: operation_name, 28904.956-30080.833001 s, 62646 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 28904.956-30080.833001 s.
```

<!-- signal: parent_span, 28904.956-30080.833001 s, 62646 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 28904.956-30080.833001 s.
```

<!-- signal: span_id, 28904.956-30080.833001 s, 62646 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 28904.956-30080.833001 s.
```

<!-- signal: status_code, 28904.956-30080.833001 s, 62646 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 28904.956-30080.833001 s.
```

<!-- signal: trace_id, 28904.956-30080.833001 s, 62646 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 28904.956-30080.833001 s.
```

<!-- signal: type, 28904.956-30080.833001 s, 62646 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 28904.956-30080.833001 s.
```

```text
        Source: part 00013
```

<!-- signal: cmdb_id, 30080.834-33910.662001 s, 199502 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 30080.834-33910.662001 s.
```

<!-- signal: duration, 30080.834-33910.662001 s, 199502 values -->
![duration](../229/signal-677-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 30080.834-33910.662001 s.
```

<!-- signal: operation_name, 30080.834-33910.662001 s, 199502 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 30080.834-33910.662001 s.
```

<!-- signal: parent_span, 30080.834-33910.662001 s, 199502 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 30080.834-33910.662001 s.
```

<!-- signal: span_id, 30080.834-33910.662001 s, 199502 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 30080.834-33910.662001 s.
```

<!-- signal: status_code, 30080.834-33910.662001 s, 199502 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 30080.834-33910.662001 s.
```

<!-- signal: trace_id, 30080.834-33910.662001 s, 199502 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 30080.834-33910.662001 s.
```

<!-- signal: type, 30080.834-33910.662001 s, 199502 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 30080.834-33910.662001 s.
```

```text
        Source: part 00014
```

<!-- signal: cmdb_id, 33910.663-33911.220001 s, 27 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 33910.663-33911.220001 s.
```

<!-- signal: duration, 33910.663-33911.220001 s, 27 values -->
![duration](../229/signal-685-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 33910.663-33911.220001 s.
```

<!-- signal: operation_name, 33910.663-33911.220001 s, 27 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 33910.663-33911.220001 s.
```

<!-- signal: parent_span, 33910.663-33911.220001 s, 27 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 33910.663-33911.220001 s.
```

<!-- signal: span_id, 33910.663-33911.220001 s, 27 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 33910.663-33911.220001 s.
```

<!-- signal: status_code, 33910.663-33911.220001 s, 27 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 33910.663-33911.220001 s.
```

<!-- signal: trace_id, 33910.663-33911.220001 s, 27 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 33910.663-33911.220001 s.
```

<!-- signal: type, 33910.663-33911.220001 s, 27 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 33910.663-33911.220001 s.
```

```text
        Source: part 00015
```

<!-- signal: cmdb_id, 33911.224-35230.943001 s, 62615 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 33911.224-35230.943001 s.
```

<!-- signal: duration, 33911.224-35230.943001 s, 62615 values -->
![duration](../229/signal-693-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 33911.224-35230.943001 s.
```

<!-- signal: operation_name, 33911.224-35230.943001 s, 62615 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 33911.224-35230.943001 s.
```

<!-- signal: parent_span, 33911.224-35230.943001 s, 62615 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 33911.224-35230.943001 s.
```

<!-- signal: span_id, 33911.224-35230.943001 s, 62615 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 33911.224-35230.943001 s.
```

<!-- signal: status_code, 33911.224-35230.943001 s, 62615 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 33911.224-35230.943001 s.
```

<!-- signal: trace_id, 33911.224-35230.943001 s, 62615 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 33911.224-35230.943001 s.
```

<!-- signal: type, 33911.224-35230.943001 s, 62615 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 33911.224-35230.943001 s.
```

```text
        Source: part 00016
```

<!-- signal: cmdb_id, 35230.944-37120.734001 s, 199706 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 35230.944-37120.734001 s.
```

<!-- signal: duration, 35230.944-37120.734001 s, 199706 values -->
![duration](../229/signal-701-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 35230.944-37120.734001 s.
```

<!-- signal: operation_name, 35230.944-37120.734001 s, 199706 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 35230.944-37120.734001 s.
```

<!-- signal: parent_span, 35230.944-37120.734001 s, 199706 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 35230.944-37120.734001 s.
```

<!-- signal: span_id, 35230.944-37120.734001 s, 199706 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 35230.944-37120.734001 s.
```

<!-- signal: status_code, 35230.944-37120.734001 s, 199706 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 35230.944-37120.734001 s.
```

<!-- signal: trace_id, 35230.944-37120.734001 s, 199706 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 35230.944-37120.734001 s.
```

<!-- signal: type, 35230.944-37120.734001 s, 199706 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 35230.944-37120.734001 s.
```

```text
        Source: part 00017
```

<!-- signal: cmdb_id, 37120.734-37630.110001 s, 62438 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 37120.734-37630.110001 s.
```

<!-- signal: duration, 37120.734-37630.110001 s, 62438 values -->
![duration](../229/signal-709-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 37120.734-37630.110001 s.
```

<!-- signal: operation_name, 37120.734-37630.110001 s, 62438 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 37120.734-37630.110001 s.
```

<!-- signal: parent_span, 37120.734-37630.110001 s, 62438 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 37120.734-37630.110001 s.
```

<!-- signal: span_id, 37120.734-37630.110001 s, 62438 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 37120.734-37630.110001 s.
```

<!-- signal: status_code, 37120.734-37630.110001 s, 62438 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 37120.734-37630.110001 s.
```

<!-- signal: trace_id, 37120.734-37630.110001 s, 62438 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 37120.734-37630.110001 s.
```

<!-- signal: type, 37120.734-37630.110001 s, 62438 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 37120.734-37630.110001 s.
```

```text
        Source: part 00018
```

<!-- signal: cmdb_id, 37630.111-39106.027001 s, 199666 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 37630.111-39106.027001 s.
```

<!-- signal: duration, 37630.111-39106.027001 s, 199666 values -->
![duration](../229/signal-717-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 37630.111-39106.027001 s.
```

<!-- signal: operation_name, 37630.111-39106.027001 s, 199666 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 37630.111-39106.027001 s.
```

<!-- signal: parent_span, 37630.111-39106.027001 s, 199666 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 37630.111-39106.027001 s.
```

<!-- signal: span_id, 37630.111-39106.027001 s, 199666 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 37630.111-39106.027001 s.
```

<!-- signal: status_code, 37630.111-39106.027001 s, 199666 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 37630.111-39106.027001 s.
```

<!-- signal: trace_id, 37630.111-39106.027001 s, 199666 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 37630.111-39106.027001 s.
```

<!-- signal: type, 37630.111-39106.027001 s, 199666 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 37630.111-39106.027001 s.
```

```text
        Source: part 00019
```

<!-- signal: cmdb_id, 39106.027-39106.035001 s, 11 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 39106.027-39106.035001 s.
```

<!-- signal: duration, 39106.027-39106.035001 s, 11 values -->
![duration](../229/signal-725-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 39106.027-39106.035001 s.
```

<!-- signal: operation_name, 39106.027-39106.035001 s, 11 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 39106.027-39106.035001 s.
```

<!-- signal: parent_span, 39106.027-39106.035001 s, 11 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 39106.027-39106.035001 s.
```

<!-- signal: span_id, 39106.027-39106.035001 s, 11 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 39106.027-39106.035001 s.
```

<!-- signal: status_code, 39106.027-39106.035001 s, 11 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 39106.027-39106.035001 s.
```

<!-- signal: trace_id, 39106.027-39106.035001 s, 11 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 39106.027-39106.035001 s.
```

<!-- signal: type, 39106.027-39106.035001 s, 11 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 39106.027-39106.035001 s.
```

```text
        Source: part 00020
```

<!-- signal: cmdb_id, 39106.042-39535.162001 s, 62467 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 39106.042-39535.162001 s.
```

<!-- signal: duration, 39106.042-39535.162001 s, 62467 values -->
![duration](../229/signal-733-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 39106.042-39535.162001 s.
```

<!-- signal: operation_name, 39106.042-39535.162001 s, 62467 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 39106.042-39535.162001 s.
```

<!-- signal: parent_span, 39106.042-39535.162001 s, 62467 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 39106.042-39535.162001 s.
```

<!-- signal: span_id, 39106.042-39535.162001 s, 62467 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 39106.042-39535.162001 s.
```

<!-- signal: status_code, 39106.042-39535.162001 s, 62467 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 39106.042-39535.162001 s.
```

<!-- signal: trace_id, 39106.042-39535.162001 s, 62467 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 39106.042-39535.162001 s.
```

<!-- signal: type, 39106.042-39535.162001 s, 62467 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 39106.042-39535.162001 s.
```

```text
        Source: part 00021
```

<!-- signal: cmdb_id, 39535.166-40872.828001 s, 199650 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 39535.166-40872.828001 s.
```

<!-- signal: duration, 39535.166-40872.828001 s, 199650 values -->
![duration](../229/signal-741-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 39535.166-40872.828001 s.
```

<!-- signal: operation_name, 39535.166-40872.828001 s, 199650 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 39535.166-40872.828001 s.
```

<!-- signal: parent_span, 39535.166-40872.828001 s, 199650 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 39535.166-40872.828001 s.
```

<!-- signal: span_id, 39535.166-40872.828001 s, 199650 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 39535.166-40872.828001 s.
```

<!-- signal: status_code, 39535.166-40872.828001 s, 199650 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 39535.166-40872.828001 s.
```

<!-- signal: trace_id, 39535.166-40872.828001 s, 199650 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 39535.166-40872.828001 s.
```

<!-- signal: type, 39535.166-40872.828001 s, 199650 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 39535.166-40872.828001 s.
```

```text
        Source: part 00022
```

<!-- signal: cmdb_id, 40872.829-41287.096001 s, 62494 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 40872.829-41287.096001 s.
```

<!-- signal: duration, 40872.829-41287.096001 s, 62494 values -->
![duration](../229/signal-749-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 40872.829-41287.096001 s.
```

<!-- signal: operation_name, 40872.829-41287.096001 s, 62494 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 40872.829-41287.096001 s.
```

<!-- signal: parent_span, 40872.829-41287.096001 s, 62494 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 40872.829-41287.096001 s.
```

<!-- signal: span_id, 40872.829-41287.096001 s, 62494 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 40872.829-41287.096001 s.
```

<!-- signal: status_code, 40872.829-41287.096001 s, 62494 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 40872.829-41287.096001 s.
```

<!-- signal: trace_id, 40872.829-41287.096001 s, 62494 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 40872.829-41287.096001 s.
```

<!-- signal: type, 40872.829-41287.096001 s, 62494 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 40872.829-41287.096001 s.
```

```text
        Source: part 00023
```

<!-- signal: cmdb_id, 41287.096-42581.035001 s, 199652 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 41287.096-42581.035001 s.
```

<!-- signal: duration, 41287.096-42581.035001 s, 199652 values -->
![duration](../229/signal-757-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 41287.096-42581.035001 s.
```

<!-- signal: operation_name, 41287.096-42581.035001 s, 199652 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 41287.096-42581.035001 s.
```

<!-- signal: parent_span, 41287.096-42581.035001 s, 199652 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 41287.096-42581.035001 s.
```

<!-- signal: span_id, 41287.096-42581.035001 s, 199652 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 41287.096-42581.035001 s.
```

<!-- signal: status_code, 41287.096-42581.035001 s, 199652 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 41287.096-42581.035001 s.
```

<!-- signal: trace_id, 41287.096-42581.035001 s, 199652 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 41287.096-42581.035001 s.
```

<!-- signal: type, 41287.096-42581.035001 s, 199652 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 41287.096-42581.035001 s.
```

```text
        Source: part 00024
```

<!-- signal: cmdb_id, 42581.038-42975.664001 s, 62492 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 42581.038-42975.664001 s.
```

<!-- signal: duration, 42581.038-42975.664001 s, 62492 values -->
![duration](../229/signal-765-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 42581.038-42975.664001 s.
```

<!-- signal: operation_name, 42581.038-42975.664001 s, 62492 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 42581.038-42975.664001 s.
```

<!-- signal: parent_span, 42581.038-42975.664001 s, 62492 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 42581.038-42975.664001 s.
```

<!-- signal: span_id, 42581.038-42975.664001 s, 62492 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 42581.038-42975.664001 s.
```

<!-- signal: status_code, 42581.038-42975.664001 s, 62492 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 42581.038-42975.664001 s.
```

<!-- signal: trace_id, 42581.038-42975.664001 s, 62492 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 42581.038-42975.664001 s.
```

<!-- signal: type, 42581.038-42975.664001 s, 62492 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 42581.038-42975.664001 s.
```

```text
        Source: part 00025
```

<!-- signal: cmdb_id, 42975.664-44223.722001 s, 199657 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 42975.664-44223.722001 s.
```

<!-- signal: duration, 42975.664-44223.722001 s, 199657 values -->
![duration](../229/signal-773-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 42975.664-44223.722001 s.
```

<!-- signal: operation_name, 42975.664-44223.722001 s, 199657 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 42975.664-44223.722001 s.
```

<!-- signal: parent_span, 42975.664-44223.722001 s, 199657 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 42975.664-44223.722001 s.
```

<!-- signal: span_id, 42975.664-44223.722001 s, 199657 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 42975.664-44223.722001 s.
```

<!-- signal: status_code, 42975.664-44223.722001 s, 199657 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 42975.664-44223.722001 s.
```

<!-- signal: trace_id, 42975.664-44223.722001 s, 199657 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 42975.664-44223.722001 s.
```

<!-- signal: type, 42975.664-44223.722001 s, 199657 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 42975.664-44223.722001 s.
```

```text
        Source: part 00026
```

<!-- signal: cmdb_id, 44223.722-44606.637001 s, 62487 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 44223.722-44606.637001 s.
```

<!-- signal: duration, 44223.722-44606.637001 s, 62487 values -->
![duration](../229/signal-781-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 44223.722-44606.637001 s.
```

<!-- signal: operation_name, 44223.722-44606.637001 s, 62487 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 44223.722-44606.637001 s.
```

<!-- signal: parent_span, 44223.722-44606.637001 s, 62487 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 44223.722-44606.637001 s.
```

<!-- signal: span_id, 44223.722-44606.637001 s, 62487 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 44223.722-44606.637001 s.
```

<!-- signal: status_code, 44223.722-44606.637001 s, 62487 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 44223.722-44606.637001 s.
```

<!-- signal: trace_id, 44223.722-44606.637001 s, 62487 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 44223.722-44606.637001 s.
```

<!-- signal: type, 44223.722-44606.637001 s, 62487 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 44223.722-44606.637001 s.
```

```text
        Source: part 00027
```

<!-- signal: cmdb_id, 44606.638-45827.679001 s, 199658 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 44606.638-45827.679001 s.
```

<!-- signal: duration, 44606.638-45827.679001 s, 199658 values -->
![duration](../229/signal-789-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 44606.638-45827.679001 s.
```

<!-- signal: operation_name, 44606.638-45827.679001 s, 199658 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 44606.638-45827.679001 s.
```

<!-- signal: parent_span, 44606.638-45827.679001 s, 199658 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 44606.638-45827.679001 s.
```

<!-- signal: span_id, 44606.638-45827.679001 s, 199658 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 44606.638-45827.679001 s.
```

<!-- signal: status_code, 44606.638-45827.679001 s, 199658 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 44606.638-45827.679001 s.
```

<!-- signal: trace_id, 44606.638-45827.679001 s, 199658 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 44606.638-45827.679001 s.
```

<!-- signal: type, 44606.638-45827.679001 s, 199658 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 44606.638-45827.679001 s.
```

```text
        Source: part 00028
```

<!-- signal: cmdb_id, 45827.68-46209.169001 s, 62486 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 45827.68-46209.169001 s.
```

<!-- signal: duration, 45827.68-46209.169001 s, 62486 values -->
![duration](../229/signal-797-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 45827.68-46209.169001 s.
```

<!-- signal: operation_name, 45827.68-46209.169001 s, 62486 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 45827.68-46209.169001 s.
```

<!-- signal: parent_span, 45827.68-46209.169001 s, 62486 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 45827.68-46209.169001 s.
```

<!-- signal: span_id, 45827.68-46209.169001 s, 62486 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 45827.68-46209.169001 s.
```

<!-- signal: status_code, 45827.68-46209.169001 s, 62486 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 45827.68-46209.169001 s.
```

<!-- signal: trace_id, 45827.68-46209.169001 s, 62486 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 45827.68-46209.169001 s.
```

<!-- signal: type, 45827.68-46209.169001 s, 62486 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 45827.68-46209.169001 s.
```

```text
        Source: part 00029
```

<!-- signal: cmdb_id, 46209.392-47500.284001 s, 199653 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 46209.392-47500.284001 s.
```

<!-- signal: duration, 46209.392-47500.284001 s, 199653 values -->
![duration](../229/signal-805-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 46209.392-47500.284001 s.
```

<!-- signal: operation_name, 46209.392-47500.284001 s, 199653 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 46209.392-47500.284001 s.
```

<!-- signal: parent_span, 46209.392-47500.284001 s, 199653 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 46209.392-47500.284001 s.
```

<!-- signal: span_id, 46209.392-47500.284001 s, 199653 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 46209.392-47500.284001 s.
```

<!-- signal: status_code, 46209.392-47500.284001 s, 199653 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 46209.392-47500.284001 s.
```

<!-- signal: trace_id, 46209.392-47500.284001 s, 199653 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 46209.392-47500.284001 s.
```

<!-- signal: type, 46209.392-47500.284001 s, 199653 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 46209.392-47500.284001 s.
```

```text
        Source: part 00030
```

<!-- signal: cmdb_id, 47500.285-47899.058001 s, 62491 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 47500.285-47899.058001 s.
```

<!-- signal: duration, 47500.285-47899.058001 s, 62491 values -->
![duration](../229/signal-813-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 47500.285-47899.058001 s.
```

<!-- signal: operation_name, 47500.285-47899.058001 s, 62491 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 47500.285-47899.058001 s.
```

<!-- signal: parent_span, 47500.285-47899.058001 s, 62491 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 47500.285-47899.058001 s.
```

<!-- signal: span_id, 47500.285-47899.058001 s, 62491 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 47500.285-47899.058001 s.
```

<!-- signal: status_code, 47500.285-47899.058001 s, 62491 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 47500.285-47899.058001 s.
```

<!-- signal: trace_id, 47500.285-47899.058001 s, 62491 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 47500.285-47899.058001 s.
```

<!-- signal: type, 47500.285-47899.058001 s, 62491 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 47500.285-47899.058001 s.
```

```text
        Source: part 00031
```

<!-- signal: cmdb_id, 47899.058-49166.634001 s, 199660 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 47899.058-49166.634001 s.
```

<!-- signal: duration, 47899.058-49166.634001 s, 199660 values -->
![duration](../229/signal-821-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 47899.058-49166.634001 s.
```

<!-- signal: operation_name, 47899.058-49166.634001 s, 199660 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 47899.058-49166.634001 s.
```

<!-- signal: parent_span, 47899.058-49166.634001 s, 199660 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 47899.058-49166.634001 s.
```

<!-- signal: span_id, 47899.058-49166.634001 s, 199660 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 47899.058-49166.634001 s.
```

<!-- signal: status_code, 47899.058-49166.634001 s, 199660 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 47899.058-49166.634001 s.
```

<!-- signal: trace_id, 47899.058-49166.634001 s, 199660 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 47899.058-49166.634001 s.
```

<!-- signal: type, 47899.058-49166.634001 s, 199660 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 47899.058-49166.634001 s.
```

```text
        Source: part 00032
```

<!-- signal: cmdb_id, 49166.635-49562.521001 s, 62484 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 49166.635-49562.521001 s.
```

<!-- signal: duration, 49166.635-49562.521001 s, 62484 values -->
![duration](../229/signal-829-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 49166.635-49562.521001 s.
```

<!-- signal: operation_name, 49166.635-49562.521001 s, 62484 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 49166.635-49562.521001 s.
```

<!-- signal: parent_span, 49166.635-49562.521001 s, 62484 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 49166.635-49562.521001 s.
```

<!-- signal: span_id, 49166.635-49562.521001 s, 62484 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 49166.635-49562.521001 s.
```

<!-- signal: status_code, 49166.635-49562.521001 s, 62484 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 49166.635-49562.521001 s.
```

<!-- signal: trace_id, 49166.635-49562.521001 s, 62484 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 49166.635-49562.521001 s.
```

<!-- signal: type, 49166.635-49562.521001 s, 62484 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 49166.635-49562.521001 s.
```

```text
        Source: part 00033
```

<!-- signal: cmdb_id, 49562.522-50902.929001 s, 199653 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 49562.522-50902.929001 s.
```

<!-- signal: duration, 49562.522-50902.929001 s, 199653 values -->
![duration](../229/signal-837-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 49562.522-50902.929001 s.
```

<!-- signal: operation_name, 49562.522-50902.929001 s, 199653 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 49562.522-50902.929001 s.
```

<!-- signal: parent_span, 49562.522-50902.929001 s, 199653 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 49562.522-50902.929001 s.
```

<!-- signal: span_id, 49562.522-50902.929001 s, 199653 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 49562.522-50902.929001 s.
```

<!-- signal: status_code, 49562.522-50902.929001 s, 199653 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 49562.522-50902.929001 s.
```

<!-- signal: trace_id, 49562.522-50902.929001 s, 199653 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 49562.522-50902.929001 s.
```

<!-- signal: type, 49562.522-50902.929001 s, 199653 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 49562.522-50902.929001 s.
```

```text
        Source: part 00034
```

<!-- signal: cmdb_id, 50902.934-51307.376001 s, 62491 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 50902.934-51307.376001 s.
```

<!-- signal: duration, 50902.934-51307.376001 s, 62491 values -->
![duration](../229/signal-845-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 50902.934-51307.376001 s.
```

<!-- signal: operation_name, 50902.934-51307.376001 s, 62491 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 50902.934-51307.376001 s.
```

<!-- signal: parent_span, 50902.934-51307.376001 s, 62491 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 50902.934-51307.376001 s.
```

<!-- signal: span_id, 50902.934-51307.376001 s, 62491 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 50902.934-51307.376001 s.
```

<!-- signal: status_code, 50902.934-51307.376001 s, 62491 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 50902.934-51307.376001 s.
```

<!-- signal: trace_id, 50902.934-51307.376001 s, 62491 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 50902.934-51307.376001 s.
```

<!-- signal: type, 50902.934-51307.376001 s, 62491 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 50902.934-51307.376001 s.
```

```text
        Source: part 00035
```

<!-- signal: cmdb_id, 51307.377-52574.780001 s, 199653 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 51307.377-52574.780001 s.
```

<!-- signal: duration, 51307.377-52574.780001 s, 199653 values -->
![duration](../229/signal-853-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 51307.377-52574.780001 s.
```

<!-- signal: operation_name, 51307.377-52574.780001 s, 199653 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 51307.377-52574.780001 s.
```

<!-- signal: parent_span, 51307.377-52574.780001 s, 199653 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 51307.377-52574.780001 s.
```

<!-- signal: span_id, 51307.377-52574.780001 s, 199653 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 51307.377-52574.780001 s.
```

<!-- signal: status_code, 51307.377-52574.780001 s, 199653 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 51307.377-52574.780001 s.
```

<!-- signal: trace_id, 51307.377-52574.780001 s, 199653 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 51307.377-52574.780001 s.
```

<!-- signal: type, 51307.377-52574.780001 s, 199653 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 51307.377-52574.780001 s.
```

```text
        Source: part 00036
```

<!-- signal: cmdb_id, 52574.78-52574.783001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 52574.78-52574.783001 s.
```

<!-- signal: duration, 52574.78-52574.783001 s, 4 values -->
![duration](../229/signal-861-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 52574.78-52574.783001 s.
```

<!-- signal: operation_name, 52574.78-52574.783001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 52574.78-52574.783001 s.
```

<!-- signal: parent_span, 52574.78-52574.783001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 52574.78-52574.783001 s.
```

<!-- signal: span_id, 52574.78-52574.783001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 52574.78-52574.783001 s.
```

<!-- signal: status_code, 52574.78-52574.783001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 52574.78-52574.783001 s.
```

<!-- signal: trace_id, 52574.78-52574.783001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 52574.78-52574.783001 s.
```

<!-- signal: type, 52574.78-52574.783001 s, 4 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 52574.78-52574.783001 s.
```

```text
        Source: part 00037
```

<!-- signal: cmdb_id, 52574.783-52980.041001 s, 62487 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 52574.783-52980.041001 s.
```

<!-- signal: duration, 52574.783-52980.041001 s, 62487 values -->
![duration](../229/signal-869-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 52574.783-52980.041001 s.
```

<!-- signal: operation_name, 52574.783-52980.041001 s, 62487 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 52574.783-52980.041001 s.
```

<!-- signal: parent_span, 52574.783-52980.041001 s, 62487 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 52574.783-52980.041001 s.
```

<!-- signal: span_id, 52574.783-52980.041001 s, 62487 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 52574.783-52980.041001 s.
```

<!-- signal: status_code, 52574.783-52980.041001 s, 62487 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 52574.783-52980.041001 s.
```

<!-- signal: trace_id, 52574.783-52980.041001 s, 62487 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 52574.783-52980.041001 s.
```

<!-- signal: type, 52574.783-52980.041001 s, 62487 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 52574.783-52980.041001 s.
```

```text
        Source: part 00038
```

<!-- signal: cmdb_id, 52980.042-54255.566001 s, 199650 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 52980.042-54255.566001 s.
```

<!-- signal: duration, 52980.042-54255.566001 s, 199650 values -->
![duration](../229/signal-877-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 52980.042-54255.566001 s.
```

<!-- signal: operation_name, 52980.042-54255.566001 s, 199650 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 52980.042-54255.566001 s.
```

<!-- signal: parent_span, 52980.042-54255.566001 s, 199650 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 52980.042-54255.566001 s.
```

<!-- signal: span_id, 52980.042-54255.566001 s, 199650 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 52980.042-54255.566001 s.
```

<!-- signal: status_code, 52980.042-54255.566001 s, 199650 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 52980.042-54255.566001 s.
```

<!-- signal: trace_id, 52980.042-54255.566001 s, 199650 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 52980.042-54255.566001 s.
```

<!-- signal: type, 52980.042-54255.566001 s, 199650 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 52980.042-54255.566001 s.
```

```text
        Source: part 00039
```

<!-- signal: cmdb_id, 54255.57-54255.720001 s, 9 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 54255.57-54255.720001 s.
```

<!-- signal: duration, 54255.57-54255.720001 s, 9 values -->
![duration](../229/signal-885-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 54255.57-54255.720001 s.
```

<!-- signal: operation_name, 54255.57-54255.720001 s, 9 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 54255.57-54255.720001 s.
```

<!-- signal: parent_span, 54255.57-54255.720001 s, 9 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 54255.57-54255.720001 s.
```

<!-- signal: span_id, 54255.57-54255.720001 s, 9 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 54255.57-54255.720001 s.
```

<!-- signal: status_code, 54255.57-54255.720001 s, 9 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 54255.57-54255.720001 s.
```

<!-- signal: trace_id, 54255.57-54255.720001 s, 9 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 54255.57-54255.720001 s.
```

<!-- signal: type, 54255.57-54255.720001 s, 9 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 54255.57-54255.720001 s.
```

```text
        Source: part 00040
```

<!-- signal: cmdb_id, 54255.729-54652.709001 s, 62485 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 54255.729-54652.709001 s.
```

<!-- signal: duration, 54255.729-54652.709001 s, 62485 values -->
![duration](../229/signal-893-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 54255.729-54652.709001 s.
```

<!-- signal: operation_name, 54255.729-54652.709001 s, 62485 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 54255.729-54652.709001 s.
```

<!-- signal: parent_span, 54255.729-54652.709001 s, 62485 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 54255.729-54652.709001 s.
```

<!-- signal: span_id, 54255.729-54652.709001 s, 62485 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 54255.729-54652.709001 s.
```

<!-- signal: status_code, 54255.729-54652.709001 s, 62485 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 54255.729-54652.709001 s.
```

<!-- signal: trace_id, 54255.729-54652.709001 s, 62485 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 54255.729-54652.709001 s.
```

<!-- signal: type, 54255.729-54652.709001 s, 62485 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 54255.729-54652.709001 s.
```

```text
        Source: part 00041
```

<!-- signal: cmdb_id, 54652.71-55938.326001 s, 199647 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 54652.71-55938.326001 s.
```

<!-- signal: duration, 54652.71-55938.326001 s, 199647 values -->
![duration](../229/signal-901-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 54652.71-55938.326001 s.
```

<!-- signal: operation_name, 54652.71-55938.326001 s, 199647 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 54652.71-55938.326001 s.
```

<!-- signal: parent_span, 54652.71-55938.326001 s, 199647 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 54652.71-55938.326001 s.
```

<!-- signal: span_id, 54652.71-55938.326001 s, 199647 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 54652.71-55938.326001 s.
```

<!-- signal: status_code, 54652.71-55938.326001 s, 199647 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 54652.71-55938.326001 s.
```

<!-- signal: trace_id, 54652.71-55938.326001 s, 199647 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 54652.71-55938.326001 s.
```

<!-- signal: type, 54652.71-55938.326001 s, 199647 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 54652.71-55938.326001 s.
```

```text
        Source: part 00042
```

<!-- signal: cmdb_id, 55938.327-56330.632001 s, 62497 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 55938.327-56330.632001 s.
```

<!-- signal: duration, 55938.327-56330.632001 s, 62497 values -->
![duration](../229/signal-909-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 55938.327-56330.632001 s.
```

<!-- signal: operation_name, 55938.327-56330.632001 s, 62497 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 55938.327-56330.632001 s.
```

<!-- signal: parent_span, 55938.327-56330.632001 s, 62497 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 55938.327-56330.632001 s.
```

<!-- signal: span_id, 55938.327-56330.632001 s, 62497 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 55938.327-56330.632001 s.
```

<!-- signal: status_code, 55938.327-56330.632001 s, 62497 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 55938.327-56330.632001 s.
```

<!-- signal: trace_id, 55938.327-56330.632001 s, 62497 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 55938.327-56330.632001 s.
```

<!-- signal: type, 55938.327-56330.632001 s, 62497 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 55938.327-56330.632001 s.
```

```text
        Source: part 00043
```

<!-- signal: cmdb_id, 56330.634-57558.047001 s, 199659 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 56330.634-57558.047001 s.
```

<!-- signal: duration, 56330.634-57558.047001 s, 199659 values -->
![duration](../229/signal-917-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 56330.634-57558.047001 s.
```

<!-- signal: operation_name, 56330.634-57558.047001 s, 199659 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 56330.634-57558.047001 s.
```

<!-- signal: parent_span, 56330.634-57558.047001 s, 199659 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 56330.634-57558.047001 s.
```

<!-- signal: span_id, 56330.634-57558.047001 s, 199659 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 56330.634-57558.047001 s.
```

<!-- signal: status_code, 56330.634-57558.047001 s, 199659 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 56330.634-57558.047001 s.
```

<!-- signal: trace_id, 56330.634-57558.047001 s, 199659 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 56330.634-57558.047001 s.
```

<!-- signal: type, 56330.634-57558.047001 s, 199659 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 56330.634-57558.047001 s.
```

```text
        Source: part 00044
```

<!-- signal: cmdb_id, 57558.052-57558.052001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 57558.052-57558.052001 s.
```

<!-- signal: duration, 57558.052-57558.052001 s, 1 values -->
![duration](../229/signal-925-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 57558.052-57558.052001 s.
```

<!-- signal: operation_name, 57558.052-57558.052001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 57558.052-57558.052001 s.
```

<!-- signal: parent_span, 57558.052-57558.052001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 57558.052-57558.052001 s.
```

<!-- signal: span_id, 57558.052-57558.052001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 57558.052-57558.052001 s.
```

<!-- signal: status_code, 57558.052-57558.052001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 57558.052-57558.052001 s.
```

<!-- signal: trace_id, 57558.052-57558.052001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 57558.052-57558.052001 s.
```

<!-- signal: type, 57558.052-57558.052001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 57558.052-57558.052001 s.
```

```text
        Source: part 00045
```

<!-- signal: cmdb_id, 57558.052-57941.162001 s, 62484 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 57558.052-57941.162001 s.
```

<!-- signal: duration, 57558.052-57941.162001 s, 62484 values -->
![duration](../229/signal-933-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 57558.052-57941.162001 s.
```

<!-- signal: operation_name, 57558.052-57941.162001 s, 62484 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 57558.052-57941.162001 s.
```

<!-- signal: parent_span, 57558.052-57941.162001 s, 62484 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 57558.052-57941.162001 s.
```

<!-- signal: span_id, 57558.052-57941.162001 s, 62484 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 57558.052-57941.162001 s.
```

<!-- signal: status_code, 57558.052-57941.162001 s, 62484 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 57558.052-57941.162001 s.
```

<!-- signal: trace_id, 57558.052-57941.162001 s, 62484 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 57558.052-57941.162001 s.
```

<!-- signal: type, 57558.052-57941.162001 s, 62484 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 57558.052-57941.162001 s.
```

```text
        Source: part 00046
```

<!-- signal: cmdb_id, 57941.163-59160.176001 s, 199641 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 57941.163-59160.176001 s.
```

<!-- signal: duration, 57941.163-59160.176001 s, 199641 values -->
![duration](../229/signal-941-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 57941.163-59160.176001 s.
```

<!-- signal: operation_name, 57941.163-59160.176001 s, 199641 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 57941.163-59160.176001 s.
```

<!-- signal: parent_span, 57941.163-59160.176001 s, 199641 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 57941.163-59160.176001 s.
```

<!-- signal: span_id, 57941.163-59160.176001 s, 199641 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 57941.163-59160.176001 s.
```

<!-- signal: status_code, 57941.163-59160.176001 s, 199641 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 57941.163-59160.176001 s.
```

<!-- signal: trace_id, 57941.163-59160.176001 s, 199641 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 57941.163-59160.176001 s.
```

<!-- signal: type, 57941.163-59160.176001 s, 199641 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 57941.163-59160.176001 s.
```

```text
        Source: part 00047
```

<!-- signal: cmdb_id, 59160.178-59535.995001 s, 62503 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 59160.178-59535.995001 s.
```

<!-- signal: duration, 59160.178-59535.995001 s, 62503 values -->
![duration](../229/signal-949-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 59160.178-59535.995001 s.
```

<!-- signal: operation_name, 59160.178-59535.995001 s, 62503 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 59160.178-59535.995001 s.
```

<!-- signal: parent_span, 59160.178-59535.995001 s, 62503 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 59160.178-59535.995001 s.
```

<!-- signal: span_id, 59160.178-59535.995001 s, 62503 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 59160.178-59535.995001 s.
```

<!-- signal: status_code, 59160.178-59535.995001 s, 62503 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 59160.178-59535.995001 s.
```

<!-- signal: trace_id, 59160.178-59535.995001 s, 62503 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 59160.178-59535.995001 s.
```

<!-- signal: type, 59160.178-59535.995001 s, 62503 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 59160.178-59535.995001 s.
```

```text
        Source: part 00048
```

<!-- signal: cmdb_id, 59535.996-60727.703001 s, 199627 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 59535.996-60727.703001 s.
```

<!-- signal: duration, 59535.996-60727.703001 s, 199627 values -->
![duration](../229/signal-957-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 59535.996-60727.703001 s.
```

<!-- signal: operation_name, 59535.996-60727.703001 s, 199627 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 59535.996-60727.703001 s.
```

<!-- signal: parent_span, 59535.996-60727.703001 s, 199627 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 59535.996-60727.703001 s.
```

<!-- signal: span_id, 59535.996-60727.703001 s, 199627 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 59535.996-60727.703001 s.
```

<!-- signal: status_code, 59535.996-60727.703001 s, 199627 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 59535.996-60727.703001 s.
```

<!-- signal: trace_id, 59535.996-60727.703001 s, 199627 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 59535.996-60727.703001 s.
```

<!-- signal: type, 59535.996-60727.703001 s, 199627 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 59535.996-60727.703001 s.
```

```text
        Source: part 00049
```

<!-- signal: cmdb_id, 60727.704-61102.903001 s, 62517 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 60727.704-61102.903001 s.
```

<!-- signal: duration, 60727.704-61102.903001 s, 62517 values -->
![duration](../229/signal-965-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 60727.704-61102.903001 s.
```

<!-- signal: operation_name, 60727.704-61102.903001 s, 62517 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 60727.704-61102.903001 s.
```

<!-- signal: parent_span, 60727.704-61102.903001 s, 62517 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 60727.704-61102.903001 s.
```

<!-- signal: span_id, 60727.704-61102.903001 s, 62517 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 60727.704-61102.903001 s.
```

<!-- signal: status_code, 60727.704-61102.903001 s, 62517 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 60727.704-61102.903001 s.
```

<!-- signal: trace_id, 60727.704-61102.903001 s, 62517 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 60727.704-61102.903001 s.
```

<!-- signal: type, 60727.704-61102.903001 s, 62517 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 60727.704-61102.903001 s.
```

```text
        Source: part 00050
```

<!-- signal: cmdb_id, 61102.904-62235.823001 s, 199651 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 61102.904-62235.823001 s.
```

<!-- signal: duration, 61102.904-62235.823001 s, 199651 values -->
![duration](../229/signal-973-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 61102.904-62235.823001 s.
```

<!-- signal: operation_name, 61102.904-62235.823001 s, 199651 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 61102.904-62235.823001 s.
```

<!-- signal: parent_span, 61102.904-62235.823001 s, 199651 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 61102.904-62235.823001 s.
```

<!-- signal: span_id, 61102.904-62235.823001 s, 199651 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 61102.904-62235.823001 s.
```

<!-- signal: status_code, 61102.904-62235.823001 s, 199651 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 61102.904-62235.823001 s.
```

<!-- signal: trace_id, 61102.904-62235.823001 s, 199651 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 61102.904-62235.823001 s.
```

<!-- signal: type, 61102.904-62235.823001 s, 199651 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 61102.904-62235.823001 s.
```

```text
        Source: part 00051
```

<!-- signal: cmdb_id, 62235.824-62587.833001 s, 62493 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 62235.824-62587.833001 s.
```

<!-- signal: duration, 62235.824-62587.833001 s, 62493 values -->
![duration](../229/signal-981-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 62235.824-62587.833001 s.
```

<!-- signal: operation_name, 62235.824-62587.833001 s, 62493 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 62235.824-62587.833001 s.
```

<!-- signal: parent_span, 62235.824-62587.833001 s, 62493 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 62235.824-62587.833001 s.
```

<!-- signal: span_id, 62235.824-62587.833001 s, 62493 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 62235.824-62587.833001 s.
```

<!-- signal: status_code, 62235.824-62587.833001 s, 62493 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 62235.824-62587.833001 s.
```

<!-- signal: trace_id, 62235.824-62587.833001 s, 62493 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 62235.824-62587.833001 s.
```

<!-- signal: type, 62235.824-62587.833001 s, 62493 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 62235.824-62587.833001 s.
```

```text
        Source: part 00052
```

<!-- signal: cmdb_id, 62587.836-63686.538001 s, 199642 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 62587.836-63686.538001 s.
```

<!-- signal: duration, 62587.836-63686.538001 s, 199642 values -->
![duration](../229/signal-989-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 62587.836-63686.538001 s.
```

<!-- signal: operation_name, 62587.836-63686.538001 s, 199642 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 62587.836-63686.538001 s.
```

<!-- signal: parent_span, 62587.836-63686.538001 s, 199642 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 62587.836-63686.538001 s.
```

<!-- signal: span_id, 62587.836-63686.538001 s, 199642 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 62587.836-63686.538001 s.
```

<!-- signal: status_code, 62587.836-63686.538001 s, 199642 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 62587.836-63686.538001 s.
```

<!-- signal: trace_id, 62587.836-63686.538001 s, 199642 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 62587.836-63686.538001 s.
```

<!-- signal: type, 62587.836-63686.538001 s, 199642 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 62587.836-63686.538001 s.
```

```text
        Source: part 00053
```

<!-- signal: cmdb_id, 63686.538-63686.543001 s, 6 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 63686.538-63686.543001 s.
```

<!-- signal: duration, 63686.538-63686.543001 s, 6 values -->
![duration](../229/signal-997-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 63686.538-63686.543001 s.
```

<!-- signal: operation_name, 63686.538-63686.543001 s, 6 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 63686.538-63686.543001 s.
```

<!-- signal: parent_span, 63686.538-63686.543001 s, 6 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 63686.538-63686.543001 s.
```

<!-- signal: span_id, 63686.538-63686.543001 s, 6 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 63686.538-63686.543001 s.
```

<!-- signal: status_code, 63686.538-63686.543001 s, 6 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 63686.538-63686.543001 s.
```

<!-- signal: trace_id, 63686.538-63686.543001 s, 6 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 63686.538-63686.543001 s.
```

<!-- signal: type, 63686.538-63686.543001 s, 6 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 63686.538-63686.543001 s.
```

```text
        Source: part 00054
```

<!-- signal: cmdb_id, 63686.544-64028.505001 s, 62496 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 63686.544-64028.505001 s.
```

<!-- signal: duration, 63686.544-64028.505001 s, 62496 values -->
![duration](../229/signal-1005-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 63686.544-64028.505001 s.
```

<!-- signal: operation_name, 63686.544-64028.505001 s, 62496 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 63686.544-64028.505001 s.
```

<!-- signal: parent_span, 63686.544-64028.505001 s, 62496 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 63686.544-64028.505001 s.
```

<!-- signal: span_id, 63686.544-64028.505001 s, 62496 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 63686.544-64028.505001 s.
```

<!-- signal: status_code, 63686.544-64028.505001 s, 62496 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 63686.544-64028.505001 s.
```

<!-- signal: trace_id, 63686.544-64028.505001 s, 62496 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 63686.544-64028.505001 s.
```

<!-- signal: type, 63686.544-64028.505001 s, 62496 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 63686.544-64028.505001 s.
```

```text
        Source: part 00055
```

<!-- signal: cmdb_id, 64028.505-65090.328001 s, 199622 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 64028.505-65090.328001 s.
```

<!-- signal: duration, 64028.505-65090.328001 s, 199622 values -->
![duration](../229/signal-1013-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 64028.505-65090.328001 s.
```

<!-- signal: operation_name, 64028.505-65090.328001 s, 199622 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 64028.505-65090.328001 s.
```

<!-- signal: parent_span, 64028.505-65090.328001 s, 199622 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 64028.505-65090.328001 s.
```

<!-- signal: span_id, 64028.505-65090.328001 s, 199622 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 64028.505-65090.328001 s.
```

<!-- signal: status_code, 64028.505-65090.328001 s, 199622 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 64028.505-65090.328001 s.
```

<!-- signal: trace_id, 64028.505-65090.328001 s, 199622 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 64028.505-65090.328001 s.
```

<!-- signal: type, 64028.505-65090.328001 s, 199622 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 64028.505-65090.328001 s.
```

```text
        Source: part 00056
```

<!-- signal: cmdb_id, 65090.333-65090.338001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 65090.333-65090.338001 s.
```

<!-- signal: duration, 65090.333-65090.338001 s, 3 values -->
![duration](../229/signal-1021-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 65090.333-65090.338001 s.
```

<!-- signal: operation_name, 65090.333-65090.338001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 65090.333-65090.338001 s.
```

<!-- signal: parent_span, 65090.333-65090.338001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 65090.333-65090.338001 s.
```

<!-- signal: span_id, 65090.333-65090.338001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 65090.333-65090.338001 s.
```

<!-- signal: status_code, 65090.333-65090.338001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 65090.333-65090.338001 s.
```

<!-- signal: trace_id, 65090.333-65090.338001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 65090.333-65090.338001 s.
```

<!-- signal: type, 65090.333-65090.338001 s, 3 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 65090.333-65090.338001 s.
```

```text
        Source: part 00057
```

<!-- signal: cmdb_id, 65090.338-65425.215001 s, 62519 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 65090.338-65425.215001 s.
```

<!-- signal: duration, 65090.338-65425.215001 s, 62519 values -->
![duration](../229/signal-1029-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 65090.338-65425.215001 s.
```

<!-- signal: operation_name, 65090.338-65425.215001 s, 62519 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 65090.338-65425.215001 s.
```

<!-- signal: parent_span, 65090.338-65425.215001 s, 62519 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 65090.338-65425.215001 s.
```

<!-- signal: span_id, 65090.338-65425.215001 s, 62519 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 65090.338-65425.215001 s.
```

<!-- signal: status_code, 65090.338-65425.215001 s, 62519 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 65090.338-65425.215001 s.
```

<!-- signal: trace_id, 65090.338-65425.215001 s, 62519 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 65090.338-65425.215001 s.
```

<!-- signal: type, 65090.338-65425.215001 s, 62519 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 65090.338-65425.215001 s.
```

```text
        Source: part 00058
```

<!-- signal: cmdb_id, 65425.217-66474.277001 s, 199633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 65425.217-66474.277001 s.
```

<!-- signal: duration, 65425.217-66474.277001 s, 199633 values -->
![duration](../229/signal-1037-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 65425.217-66474.277001 s.
```

<!-- signal: operation_name, 65425.217-66474.277001 s, 199633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 65425.217-66474.277001 s.
```

<!-- signal: parent_span, 65425.217-66474.277001 s, 199633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 65425.217-66474.277001 s.
```

<!-- signal: span_id, 65425.217-66474.277001 s, 199633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 65425.217-66474.277001 s.
```

<!-- signal: status_code, 65425.217-66474.277001 s, 199633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 65425.217-66474.277001 s.
```

<!-- signal: trace_id, 65425.217-66474.277001 s, 199633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 65425.217-66474.277001 s.
```

<!-- signal: type, 65425.217-66474.277001 s, 199633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 65425.217-66474.277001 s.
```

```text
        Source: part 00059
```

<!-- signal: cmdb_id, 66474.278-66474.278001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 66474.278-66474.278001 s.
```

<!-- signal: duration, 66474.278-66474.278001 s, 1 values -->
![duration](../229/signal-1045-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 66474.278-66474.278001 s.
```

<!-- signal: operation_name, 66474.278-66474.278001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 66474.278-66474.278001 s.
```

<!-- signal: parent_span, 66474.278-66474.278001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 66474.278-66474.278001 s.
```

<!-- signal: span_id, 66474.278-66474.278001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 66474.278-66474.278001 s.
```

<!-- signal: status_code, 66474.278-66474.278001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 66474.278-66474.278001 s.
```

<!-- signal: trace_id, 66474.278-66474.278001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 66474.278-66474.278001 s.
```

<!-- signal: type, 66474.278-66474.278001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 66474.278-66474.278001 s.
```

```text
        Source: part 00060
```

<!-- signal: cmdb_id, 66474.278-66800.254001 s, 62510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 66474.278-66800.254001 s.
```

<!-- signal: duration, 66474.278-66800.254001 s, 62510 values -->
![duration](../229/signal-1053-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 66474.278-66800.254001 s.
```

<!-- signal: operation_name, 66474.278-66800.254001 s, 62510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 66474.278-66800.254001 s.
```

<!-- signal: parent_span, 66474.278-66800.254001 s, 62510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 66474.278-66800.254001 s.
```

<!-- signal: span_id, 66474.278-66800.254001 s, 62510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 66474.278-66800.254001 s.
```

<!-- signal: status_code, 66474.278-66800.254001 s, 62510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 66474.278-66800.254001 s.
```

<!-- signal: trace_id, 66474.278-66800.254001 s, 62510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 66474.278-66800.254001 s.
```

<!-- signal: type, 66474.278-66800.254001 s, 62510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 66474.278-66800.254001 s.
```

```text
        Source: part 00061
```

<!-- signal: cmdb_id, 66800.255-67822.775001 s, 199631 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 66800.255-67822.775001 s.
```

<!-- signal: duration, 66800.255-67822.775001 s, 199631 values -->
![duration](../229/signal-1061-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 66800.255-67822.775001 s.
```

<!-- signal: operation_name, 66800.255-67822.775001 s, 199631 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 66800.255-67822.775001 s.
```

<!-- signal: parent_span, 66800.255-67822.775001 s, 199631 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 66800.255-67822.775001 s.
```

<!-- signal: span_id, 66800.255-67822.775001 s, 199631 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 66800.255-67822.775001 s.
```

<!-- signal: status_code, 66800.255-67822.775001 s, 199631 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 66800.255-67822.775001 s.
```

<!-- signal: trace_id, 66800.255-67822.775001 s, 199631 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 66800.255-67822.775001 s.
```

<!-- signal: type, 66800.255-67822.775001 s, 199631 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 66800.255-67822.775001 s.
```

```text
        Source: part 00062
```

<!-- signal: cmdb_id, 67822.775-67822.775001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 67822.775-67822.775001 s.
```

<!-- signal: duration, 67822.775-67822.775001 s, 1 values -->
![duration](../229/signal-1069-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 67822.775-67822.775001 s.
```

<!-- signal: operation_name, 67822.775-67822.775001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 67822.775-67822.775001 s.
```

<!-- signal: parent_span, 67822.775-67822.775001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 67822.775-67822.775001 s.
```

<!-- signal: span_id, 67822.775-67822.775001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 67822.775-67822.775001 s.
```

<!-- signal: status_code, 67822.775-67822.775001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 67822.775-67822.775001 s.
```

<!-- signal: trace_id, 67822.775-67822.775001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 67822.775-67822.775001 s.
```

<!-- signal: type, 67822.775-67822.775001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 67822.775-67822.775001 s.
```

```text
        Source: part 00063
```

<!-- signal: cmdb_id, 67822.776-68136.803001 s, 62512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 67822.776-68136.803001 s.
```

<!-- signal: duration, 67822.776-68136.803001 s, 62512 values -->
![duration](../229/signal-1077-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 67822.776-68136.803001 s.
```

<!-- signal: operation_name, 67822.776-68136.803001 s, 62512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 67822.776-68136.803001 s.
```

<!-- signal: parent_span, 67822.776-68136.803001 s, 62512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 67822.776-68136.803001 s.
```

<!-- signal: span_id, 67822.776-68136.803001 s, 62512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 67822.776-68136.803001 s.
```

<!-- signal: status_code, 67822.776-68136.803001 s, 62512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 67822.776-68136.803001 s.
```

<!-- signal: trace_id, 67822.776-68136.803001 s, 62512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 67822.776-68136.803001 s.
```

<!-- signal: type, 67822.776-68136.803001 s, 62512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 67822.776-68136.803001 s.
```

```text
        Source: part 00064
```

<!-- signal: cmdb_id, 68136.804-69139.939001 s, 199623 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 68136.804-69139.939001 s.
```

<!-- signal: duration, 68136.804-69139.939001 s, 199623 values -->
![duration](../229/signal-1085-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 68136.804-69139.939001 s.
```

<!-- signal: operation_name, 68136.804-69139.939001 s, 199623 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 68136.804-69139.939001 s.
```

<!-- signal: parent_span, 68136.804-69139.939001 s, 199623 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 68136.804-69139.939001 s.
```

<!-- signal: span_id, 68136.804-69139.939001 s, 199623 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 68136.804-69139.939001 s.
```

<!-- signal: status_code, 68136.804-69139.939001 s, 199623 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 68136.804-69139.939001 s.
```

<!-- signal: trace_id, 68136.804-69139.939001 s, 199623 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 68136.804-69139.939001 s.
```

<!-- signal: type, 68136.804-69139.939001 s, 199623 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 68136.804-69139.939001 s.
```

```text
        Source: part 00065
```

<!-- signal: cmdb_id, 69139.94-69139.942001 s, 7 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 69139.94-69139.942001 s.
```

<!-- signal: duration, 69139.94-69139.942001 s, 7 values -->
![duration](../229/signal-1093-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 69139.94-69139.942001 s.
```

<!-- signal: operation_name, 69139.94-69139.942001 s, 7 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 69139.94-69139.942001 s.
```

<!-- signal: parent_span, 69139.94-69139.942001 s, 7 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 69139.94-69139.942001 s.
```

<!-- signal: span_id, 69139.94-69139.942001 s, 7 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 69139.94-69139.942001 s.
```

<!-- signal: status_code, 69139.94-69139.942001 s, 7 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 69139.94-69139.942001 s.
```

<!-- signal: trace_id, 69139.94-69139.942001 s, 7 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 69139.94-69139.942001 s.
```

<!-- signal: type, 69139.94-69139.942001 s, 7 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 69139.94-69139.942001 s.
```

```text
        Source: part 00066
```

<!-- signal: cmdb_id, 69139.943-69456.324001 s, 62514 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 69139.943-69456.324001 s.
```

<!-- signal: duration, 69139.943-69456.324001 s, 62514 values -->
![duration](../229/signal-1101-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 69139.943-69456.324001 s.
```

<!-- signal: operation_name, 69139.943-69456.324001 s, 62514 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 69139.943-69456.324001 s.
```

<!-- signal: parent_span, 69139.943-69456.324001 s, 62514 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 69139.943-69456.324001 s.
```

<!-- signal: span_id, 69139.943-69456.324001 s, 62514 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 69139.943-69456.324001 s.
```

<!-- signal: status_code, 69139.943-69456.324001 s, 62514 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 69139.943-69456.324001 s.
```

<!-- signal: trace_id, 69139.943-69456.324001 s, 62514 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 69139.943-69456.324001 s.
```

<!-- signal: type, 69139.943-69456.324001 s, 62514 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 69139.943-69456.324001 s.
```

```text
        Source: part 00067
```

<!-- signal: cmdb_id, 69456.325-70473.102001 s, 199635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 69456.325-70473.102001 s.
```

<!-- signal: duration, 69456.325-70473.102001 s, 199635 values -->
![duration](../229/signal-1109-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 69456.325-70473.102001 s.
```

<!-- signal: operation_name, 69456.325-70473.102001 s, 199635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 69456.325-70473.102001 s.
```

<!-- signal: parent_span, 69456.325-70473.102001 s, 199635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 69456.325-70473.102001 s.
```

<!-- signal: span_id, 69456.325-70473.102001 s, 199635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 69456.325-70473.102001 s.
```

<!-- signal: status_code, 69456.325-70473.102001 s, 199635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 69456.325-70473.102001 s.
```

<!-- signal: trace_id, 69456.325-70473.102001 s, 199635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 69456.325-70473.102001 s.
```

<!-- signal: type, 69456.325-70473.102001 s, 199635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 69456.325-70473.102001 s.
```

```text
        Source: part 00068
```

<!-- signal: cmdb_id, 70473.103-70797.048001 s, 62509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 70473.103-70797.048001 s.
```

<!-- signal: duration, 70473.103-70797.048001 s, 62509 values -->
![duration](../229/signal-1117-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 70473.103-70797.048001 s.
```

<!-- signal: operation_name, 70473.103-70797.048001 s, 62509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 70473.103-70797.048001 s.
```

<!-- signal: parent_span, 70473.103-70797.048001 s, 62509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 70473.103-70797.048001 s.
```

<!-- signal: span_id, 70473.103-70797.048001 s, 62509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 70473.103-70797.048001 s.
```

<!-- signal: status_code, 70473.103-70797.048001 s, 62509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 70473.103-70797.048001 s.
```

<!-- signal: trace_id, 70473.103-70797.048001 s, 62509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 70473.103-70797.048001 s.
```

<!-- signal: type, 70473.103-70797.048001 s, 62509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 70473.103-70797.048001 s.
```

```text
        Source: part 00069
```

<!-- signal: cmdb_id, 70797.049-71850.492001 s, 199616 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 70797.049-71850.492001 s.
```

<!-- signal: duration, 70797.049-71850.492001 s, 199616 values -->
![duration](../229/signal-1125-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 70797.049-71850.492001 s.
```

<!-- signal: operation_name, 70797.049-71850.492001 s, 199616 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 70797.049-71850.492001 s.
```

<!-- signal: parent_span, 70797.049-71850.492001 s, 199616 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 70797.049-71850.492001 s.
```

<!-- signal: span_id, 70797.049-71850.492001 s, 199616 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 70797.049-71850.492001 s.
```

<!-- signal: status_code, 70797.049-71850.492001 s, 199616 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 70797.049-71850.492001 s.
```

<!-- signal: trace_id, 70797.049-71850.492001 s, 199616 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 70797.049-71850.492001 s.
```

<!-- signal: type, 70797.049-71850.492001 s, 199616 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 70797.049-71850.492001 s.
```

```text
        Source: part 00070
```

<!-- signal: cmdb_id, 71850.496-72190.513001 s, 62528 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 71850.496-72190.513001 s.
```

<!-- signal: duration, 71850.496-72190.513001 s, 62528 values -->
![duration](../229/signal-1133-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 71850.496-72190.513001 s.
```

<!-- signal: operation_name, 71850.496-72190.513001 s, 62528 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 71850.496-72190.513001 s.
```

<!-- signal: parent_span, 71850.496-72190.513001 s, 62528 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 71850.496-72190.513001 s.
```

<!-- signal: span_id, 71850.496-72190.513001 s, 62528 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 71850.496-72190.513001 s.
```

<!-- signal: status_code, 71850.496-72190.513001 s, 62528 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 71850.496-72190.513001 s.
```

<!-- signal: trace_id, 71850.496-72190.513001 s, 62528 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 71850.496-72190.513001 s.
```

<!-- signal: type, 71850.496-72190.513001 s, 62528 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 71850.496-72190.513001 s.
```

```text
        Source: part 00071
```

<!-- signal: cmdb_id, 72190.514-73314.893001 s, 199625 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 72190.514-73314.893001 s.
```

<!-- signal: duration, 72190.514-73314.893001 s, 199625 values -->
![duration](../229/signal-1141-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 72190.514-73314.893001 s.
```

<!-- signal: operation_name, 72190.514-73314.893001 s, 199625 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 72190.514-73314.893001 s.
```

<!-- signal: parent_span, 72190.514-73314.893001 s, 199625 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 72190.514-73314.893001 s.
```

<!-- signal: span_id, 72190.514-73314.893001 s, 199625 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 72190.514-73314.893001 s.
```

<!-- signal: status_code, 72190.514-73314.893001 s, 199625 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 72190.514-73314.893001 s.
```

<!-- signal: trace_id, 72190.514-73314.893001 s, 199625 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 72190.514-73314.893001 s.
```

<!-- signal: type, 72190.514-73314.893001 s, 199625 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 72190.514-73314.893001 s.
```

```text
        Source: part 00072
```

<!-- signal: cmdb_id, 73314.893-73678.550001 s, 62519 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 73314.893-73678.550001 s.
```

<!-- signal: duration, 73314.893-73678.550001 s, 62519 values -->
![duration](../229/signal-1149-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 73314.893-73678.550001 s.
```

<!-- signal: operation_name, 73314.893-73678.550001 s, 62519 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 73314.893-73678.550001 s.
```

<!-- signal: parent_span, 73314.893-73678.550001 s, 62519 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 73314.893-73678.550001 s.
```

<!-- signal: span_id, 73314.893-73678.550001 s, 62519 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 73314.893-73678.550001 s.
```

<!-- signal: status_code, 73314.893-73678.550001 s, 62519 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 73314.893-73678.550001 s.
```

<!-- signal: trace_id, 73314.893-73678.550001 s, 62519 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 73314.893-73678.550001 s.
```

<!-- signal: type, 73314.893-73678.550001 s, 62519 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 73314.893-73678.550001 s.
```

```text
        Source: part 00073
```

<!-- signal: cmdb_id, 73678.551-74902.195001 s, 199654 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 73678.551-74902.195001 s.
```

<!-- signal: duration, 73678.551-74902.195001 s, 199654 values -->
![duration](../229/signal-1157-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 73678.551-74902.195001 s.
```

<!-- signal: operation_name, 73678.551-74902.195001 s, 199654 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 73678.551-74902.195001 s.
```

<!-- signal: parent_span, 73678.551-74902.195001 s, 199654 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 73678.551-74902.195001 s.
```

<!-- signal: span_id, 73678.551-74902.195001 s, 199654 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 73678.551-74902.195001 s.
```

<!-- signal: status_code, 73678.551-74902.195001 s, 199654 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 73678.551-74902.195001 s.
```

<!-- signal: trace_id, 73678.551-74902.195001 s, 199654 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 73678.551-74902.195001 s.
```

<!-- signal: type, 73678.551-74902.195001 s, 199654 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 73678.551-74902.195001 s.
```

```text
        Source: part 00074
```

<!-- signal: cmdb_id, 74902.197-75317.657001 s, 62490 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 74902.197-75317.657001 s.
```

<!-- signal: duration, 74902.197-75317.657001 s, 62490 values -->
![duration](../229/signal-1165-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 74902.197-75317.657001 s.
```

<!-- signal: operation_name, 74902.197-75317.657001 s, 62490 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 74902.197-75317.657001 s.
```

<!-- signal: parent_span, 74902.197-75317.657001 s, 62490 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 74902.197-75317.657001 s.
```

<!-- signal: span_id, 74902.197-75317.657001 s, 62490 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 74902.197-75317.657001 s.
```

<!-- signal: status_code, 74902.197-75317.657001 s, 62490 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 74902.197-75317.657001 s.
```

<!-- signal: trace_id, 74902.197-75317.657001 s, 62490 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 74902.197-75317.657001 s.
```

<!-- signal: type, 74902.197-75317.657001 s, 62490 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 74902.197-75317.657001 s.
```

```text
        Source: part 00075
```

<!-- signal: cmdb_id, 75317.658-76792.921001 s, 199664 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 75317.658-76792.921001 s.
```

<!-- signal: duration, 75317.658-76792.921001 s, 199664 values -->
![duration](../229/signal-1173-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 75317.658-76792.921001 s.
```

<!-- signal: operation_name, 75317.658-76792.921001 s, 199664 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 75317.658-76792.921001 s.
```

<!-- signal: parent_span, 75317.658-76792.921001 s, 199664 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 75317.658-76792.921001 s.
```

<!-- signal: span_id, 75317.658-76792.921001 s, 199664 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 75317.658-76792.921001 s.
```

<!-- signal: status_code, 75317.658-76792.921001 s, 199664 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 75317.658-76792.921001 s.
```

<!-- signal: trace_id, 75317.658-76792.921001 s, 199664 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 75317.658-76792.921001 s.
```

<!-- signal: type, 75317.658-76792.921001 s, 199664 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 75317.658-76792.921001 s.
```

```text
        Source: part 00076
```

<!-- signal: cmdb_id, 76792.922-76792.953001 s, 13 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 76792.922-76792.953001 s.
```

<!-- signal: duration, 76792.922-76792.953001 s, 13 values -->
![duration](../229/signal-1181-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 76792.922-76792.953001 s.
```

<!-- signal: operation_name, 76792.922-76792.953001 s, 13 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 76792.922-76792.953001 s.
```

<!-- signal: parent_span, 76792.922-76792.953001 s, 13 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 76792.922-76792.953001 s.
```

<!-- signal: span_id, 76792.922-76792.953001 s, 13 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 76792.922-76792.953001 s.
```

<!-- signal: status_code, 76792.922-76792.953001 s, 13 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 76792.922-76792.953001 s.
```

<!-- signal: trace_id, 76792.922-76792.953001 s, 13 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 76792.922-76792.953001 s.
```

<!-- signal: type, 76792.922-76792.953001 s, 13 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 76792.922-76792.953001 s.
```

```text
        Source: part 00077
```

<!-- signal: cmdb_id, 76792.954-77356.257001 s, 62467 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 76792.954-77356.257001 s.
```

<!-- signal: duration, 76792.954-77356.257001 s, 62467 values -->
![duration](../229/signal-1189-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 76792.954-77356.257001 s.
```

<!-- signal: operation_name, 76792.954-77356.257001 s, 62467 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 76792.954-77356.257001 s.
```

<!-- signal: parent_span, 76792.954-77356.257001 s, 62467 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 76792.954-77356.257001 s.
```

<!-- signal: span_id, 76792.954-77356.257001 s, 62467 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 76792.954-77356.257001 s.
```

<!-- signal: status_code, 76792.954-77356.257001 s, 62467 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 76792.954-77356.257001 s.
```

<!-- signal: trace_id, 76792.954-77356.257001 s, 62467 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 76792.954-77356.257001 s.
```

<!-- signal: type, 76792.954-77356.257001 s, 62467 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 76792.954-77356.257001 s.
```

```text
        Source: part 00078
```

<!-- signal: cmdb_id, 77356.259-80274.689001 s, 199735 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 77356.259-80274.689001 s.
```

<!-- signal: duration, 77356.259-80274.689001 s, 199735 values -->
![duration](../229/signal-1197-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 77356.259-80274.689001 s.
```

<!-- signal: operation_name, 77356.259-80274.689001 s, 199735 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 77356.259-80274.689001 s.
```

<!-- signal: parent_span, 77356.259-80274.689001 s, 199735 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 77356.259-80274.689001 s.
```

<!-- signal: span_id, 77356.259-80274.689001 s, 199735 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 77356.259-80274.689001 s.
```

<!-- signal: status_code, 77356.259-80274.689001 s, 199735 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 77356.259-80274.689001 s.
```

<!-- signal: trace_id, 77356.259-80274.689001 s, 199735 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 77356.259-80274.689001 s.
```

<!-- signal: type, 77356.259-80274.689001 s, 199735 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 77356.259-80274.689001 s.
```

```text
        Source: part 00079
```

<!-- signal: cmdb_id, 80274.689-81483.633001 s, 62409 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 80274.689-81483.633001 s.
```

<!-- signal: duration, 80274.689-81483.633001 s, 62409 values -->
![duration](../229/signal-1205-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 80274.689-81483.633001 s.
```

<!-- signal: operation_name, 80274.689-81483.633001 s, 62409 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 80274.689-81483.633001 s.
```

<!-- signal: parent_span, 80274.689-81483.633001 s, 62409 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 80274.689-81483.633001 s.
```

<!-- signal: span_id, 80274.689-81483.633001 s, 62409 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 80274.689-81483.633001 s.
```

<!-- signal: status_code, 80274.689-81483.633001 s, 62409 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 80274.689-81483.633001 s.
```

<!-- signal: trace_id, 80274.689-81483.633001 s, 62409 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 80274.689-81483.633001 s.
```

<!-- signal: type, 80274.689-81483.633001 s, 62409 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 80274.689-81483.633001 s.
```

```text
        Source: part 00080
```

<!-- signal: cmdb_id, 81483.633-85326.520001 s, 199730 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 81483.633-85326.520001 s.
```

<!-- signal: duration, 81483.633-85326.520001 s, 199730 values -->
![duration](../229/signal-1213-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 81483.633-85326.520001 s.
```

<!-- signal: operation_name, 81483.633-85326.520001 s, 199730 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 81483.633-85326.520001 s.
```

<!-- signal: parent_span, 81483.633-85326.520001 s, 199730 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 81483.633-85326.520001 s.
```

<!-- signal: span_id, 81483.633-85326.520001 s, 199730 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 81483.633-85326.520001 s.
```

<!-- signal: status_code, 81483.633-85326.520001 s, 199730 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 81483.633-85326.520001 s.
```

<!-- signal: trace_id, 81483.633-85326.520001 s, 199730 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 81483.633-85326.520001 s.
```

<!-- signal: type, 81483.633-85326.520001 s, 199730 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 81483.633-85326.520001 s.
```

```text
        Source: part 00081
```

<!-- signal: cmdb_id, 85326.525-85326.525001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 85326.525-85326.525001 s.
```

<!-- signal: duration, 85326.525-85326.525001 s, 1 values -->
![duration](../229/signal-1221-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 85326.525-85326.525001 s.
```

<!-- signal: operation_name, 85326.525-85326.525001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 85326.525-85326.525001 s.
```

<!-- signal: parent_span, 85326.525-85326.525001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 85326.525-85326.525001 s.
```

<!-- signal: span_id, 85326.525-85326.525001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 85326.525-85326.525001 s.
```

<!-- signal: status_code, 85326.525-85326.525001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 85326.525-85326.525001 s.
```

<!-- signal: trace_id, 85326.525-85326.525001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 85326.525-85326.525001 s.
```

<!-- signal: type, 85326.525-85326.525001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 85326.525-85326.525001 s.
```

```text
        Source: part 00082
```

<!-- signal: cmdb_id, 85326.525-86399.962001 s, 55843 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 85326.525-86399.962001 s.
```

<!-- signal: duration, 85326.525-86399.962001 s, 55843 values -->
![duration](../229/signal-1229-duration.svg)

```text
          Channel duration: OpenRCA trace_span duration, 85326.525-86399.962001 s.
```

<!-- signal: operation_name, 85326.525-86399.962001 s, 55843 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel operation_name: OpenRCA trace_span operation_name, 85326.525-86399.962001 s.
```

<!-- signal: parent_span, 85326.525-86399.962001 s, 55843 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel parent_span: OpenRCA trace_span parent_span, 85326.525-86399.962001 s.
```

<!-- signal: span_id, 85326.525-86399.962001 s, 55843 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel span_id: OpenRCA trace_span span_id, 85326.525-86399.962001 s.
```

<!-- signal: status_code, 85326.525-86399.962001 s, 55843 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel status_code: OpenRCA trace_span status_code, 85326.525-86399.962001 s.
```

<!-- signal: trace_id, 85326.525-86399.962001 s, 55843 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel trace_id: OpenRCA trace_span trace_id, 85326.525-86399.962001 s.
```

<!-- signal: type, 85326.525-86399.962001 s, 55843 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel type: OpenRCA trace_span type, 85326.525-86399.962001 s.
```

```text
The cloud service system, cloudbed-2, may have experienced two failures within the time range of March 20, 2022, from 10:30 to 11:00. The exact components affected by these failures and the underlying reasons are currently unknown. You are tasked with identifying the root cause component and the root cause reason.
```

## Target

```text
{"1":{"root cause component":"currencyservice-0","root cause reason":"container read I/O load"},"2":{"root cause component":"node-4","root cause reason":"node disk read I/O consumption"}}
```
