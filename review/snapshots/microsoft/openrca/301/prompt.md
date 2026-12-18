# microsoft/openrca@1.0.0 · Task 301 · AnswerTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  root_cause_component_candidates (Closed component vocabulary supplied to the official OpenRCA agent.):
    1. os_001
    2. os_002
    3. os_003
    4. os_004
    5. os_005
    6. os_006
    7. os_007
    8. os_008
    9. os_009
    10. os_010
    11. os_011
    12. os_012
    13. os_013
    14. os_014
    15. os_015
    16. os_016
    17. os_017
    18. os_018
    19. os_019
    20. os_020
    21. os_021
    22. os_022
    23. docker_001
    24. docker_002
    25. docker_003
    26. docker_004
    27. docker_005
    28. docker_006
    29. docker_007
    30. docker_008
    31. db_001
    32. db_002
    33. db_003
    34. db_004
    35. db_005
    36. db_006
    37. db_007
    38. db_008
    39. db_009
    40. db_010
    41. db_011
    42. db_012
    43. db_013
  root_cause_reason_candidates (Closed reason vocabulary supplied to the official OpenRCA agent.):
    1. CPU fault
    2. network delay
    3. network loss
    4. db connection limit
    5. db close
  system_context (System and telemetry semantics supplied to the official OpenRCA agent.):
    A telecom database service system. Root causes can occur at node, container, or service level. The deployment workbook maps components to their hosts. All telemetry timestamps use Unix milliseconds.
  telemetry_schema (Machine-readable mapping from raw telemetry files to row-aligned Signals.):
    [{"file":"metric/metric_app.csv","source_timestamp_unit":"milliseconds","timestamp_factor_to_us":1000,"group_columns":["serviceName"],"signal_columns":["avg_time","num","succee_num","succee_rate"]},{"file":"metric/metric_container.csv","source_timestamp_unit":"milliseconds","timestamp_factor_to_us":1000,"group_columns":[],"signal_columns":["itemid","name","bomc_id","value","cmdb_id"]},{"file":"metric/metric_middleware.csv","source_timestamp_unit":"milliseconds","timestamp_factor_to_us":1000,"group_columns":[],"signal_columns":["itemid","name","bomc_id","value","cmdb_id"]},{"file":"metric/metric_node.csv","source_timestamp_unit":"milliseconds","timestamp_factor_to_us":1000,"group_columns":[],"signal_columns":["itemid","name","bomc_id","value","cmdb_id"]},{"file":"metric/metric_service.csv","source_timestamp_unit":"milliseconds","timestamp_factor_to_us":1000,"group_columns":[],"signal_columns":["itemid","name","bomc_id","value","cmdb_id"]},{"file":"trace/trace_span.csv","source_timestamp_unit":"milliseconds","timestamp_factor_to_us":1000,"group_columns":[],"signal_columns":["callType","elapsedTime","success","traceId","id","pid","cmdb_id","dsName","serviceName"]}]
  timezone (Timezone required by the benchmark for incident timestamps.):
    Asia/Shanghai
  deployment_topology (Rows from the official Telecom component deployment workbook.):
    1. Sheet1: Type | Number | Host | Name | From (containers)
    2. Sheet1: OSB | 1 | osb_001
    3. Sheet1: CSF | 5 | csf_001 | container_001
    4. Sheet1: csf_002 | container_002
    5. Sheet1: csf_003
    6. Sheet1: csf_004
    7. Sheet1: csf_005
    8. Sheet1: oracle_11G | 13 | db_001
    9. Sheet1: db_002
    10. Sheet1: db_003
    11. Sheet1: db_004
    12. Sheet1: db_005
    13. Sheet1: db_006
    14. Sheet1: db_007
    15. Sheet1: db_008
    16. Sheet1: db_009
    17. Sheet1: db_010
    18. Sheet1: db_011
    19. Sheet1: db_012
    20. Sheet1: db_013
    21. Sheet1: redis | 12 | os_003 | redis_001
    22. Sheet1: os_003 | redis_002
    23. Sheet1: os_003 | redis_003
    24. Sheet1: os_003 | redis_004
    25. Sheet1: os_004 | redis_005
    26. Sheet1: os_004 | redis_006
    27. Sheet1: os_004 | redis_007
    28. Sheet1: os_004 | redis_008
    29. Sheet1: os_005 | redis_009
    30. Sheet1: os_005 | redis_010
    31. Sheet1: os_005 | redis_011
    32. Sheet1: os_005 | redis_012
    33. Sheet1: container_001 | 4 | os_017 | docker_001
    34. Sheet1: os_018 | docker_002
    35. Sheet1: os_019 | docker_003
    36. Sheet1: os_020 | docker_004
    37. Sheet1: container_002 | 4 | os_017 | docker_005
    38. Sheet1: os_018 | docker_006
    39. Sheet1: os_019 | docker_007
    40. Sheet1: os_020 | docker_008
    41. Sheet1: Virtual Machine | 22 | os_001
    42. Sheet1: os_002
    43. Sheet1: os_006
    44. Sheet1: os_007
    45. Sheet1: os_008
    46. Sheet1: os_009
    47. Sheet1: os_010
    48. Sheet1: os_003
    49. Sheet1: os_004
    50. Sheet1: os_005
    51. Sheet1: os_011
    52. Sheet1: os_012
    53. Sheet1: os_013
    54. Sheet1: os_014
    55. Sheet1: os_015
    56. Sheet1: os_016
    57. Sheet1: os_017
    58. Sheet1: os_018
    59. Sheet1: os_019
    60. Sheet1: os_020
    61. Sheet1: os_021
    62. Sheet1: os_022
  incident_window (Thirty-minute incident interval stated in the source question.) (5400-7200 s)
  Source: metrics
    Source: metric_app.csv
      Source: serviceName=osb_001
        Source: part 00000
```

<!-- signal: avg_time, 0-21540.000001 s, 374 values -->
![avg_time](signal-1-avg_time.svg)

```text
          Channel avg_time: OpenRCA metric_app avg_time, 0-21540.000001 s.
```

<!-- signal: num, 0-21540.000001 s, 374 values -->
![num](signal-2-num.svg)

```text
          Channel num: OpenRCA metric_app num, 0-21540.000001 s.
```

<!-- signal: succee_num, 0-21540.000001 s, 374 values -->
![succee_num](signal-3-succee_num.svg)

```text
          Channel succee_num: OpenRCA metric_app succee_num, 0-21540.000001 s.
```

<!-- signal: succee_rate, 0-21540.000001 s, 374 values -->
![succee_rate](signal-4-succee_rate.svg)

```text
          Channel succee_rate: OpenRCA metric_app succee_rate, 0-21540.000001 s.
```

```text
    Source: metric_container.csv
      Source: all rows
        Source: part 00000
```

<!-- signal: bomc_id, 1-21594.000001 s, 25461 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel bomc_id: OpenRCA metric_container bomc_id, 1-21594.000001 s.
```

<!-- signal: cmdb_id, 1-21594.000001 s, 25461 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 1-21594.000001 s.
```

<!-- signal: itemid, 1-21594.000001 s, 25461 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel itemid: OpenRCA metric_container itemid, 1-21594.000001 s.
```

<!-- signal: name, 1-21594.000001 s, 25461 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel name: OpenRCA metric_container name, 1-21594.000001 s.
```

<!-- signal: value, 1-21594.000001 s, 25461 values -->
![value](signal-9-value.svg)

```text
          Channel value: OpenRCA metric_container value, 1-21594.000001 s.
```

```text
    Source: metric_middleware.csv
      Source: all rows
        Source: part 00000
```

<!-- signal: bomc_id, 3-21599.000001 s, 95036 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel bomc_id: OpenRCA metric_middleware bomc_id, 3-21599.000001 s.
```

<!-- signal: cmdb_id, 3-21599.000001 s, 95036 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_middleware cmdb_id, 3-21599.000001 s.
```

<!-- signal: itemid, 3-21599.000001 s, 95036 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel itemid: OpenRCA metric_middleware itemid, 3-21599.000001 s.
```

<!-- signal: name, 3-21599.000001 s, 95036 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel name: OpenRCA metric_middleware name, 3-21599.000001 s.
```

<!-- signal: value, 3-21599.000001 s, 95036 values -->
![value](signal-14-value.svg)

```text
          Channel value: OpenRCA metric_middleware value, 3-21599.000001 s.
```

```text
    Source: metric_node.csv
      Source: all rows
        Source: part 00000
```

<!-- signal: bomc_id, 0-18762.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel bomc_id: OpenRCA metric_node bomc_id, 0-18762.000001 s.
```

<!-- signal: cmdb_id, 0-18762.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_node cmdb_id, 0-18762.000001 s.
```

<!-- signal: itemid, 0-18762.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel itemid: OpenRCA metric_node itemid, 0-18762.000001 s.
```

<!-- signal: name, 0-18762.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel name: OpenRCA metric_node name, 0-18762.000001 s.
```

<!-- signal: value, 0-18762.000001 s, 262144 values -->
![value](signal-19-value.svg)

```text
          Channel value: OpenRCA metric_node value, 0-18762.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: bomc_id, 18762-21599.000001 s, 39511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel bomc_id: OpenRCA metric_node bomc_id, 18762-21599.000001 s.
```

<!-- signal: cmdb_id, 18762-21599.000001 s, 39511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_node cmdb_id, 18762-21599.000001 s.
```

<!-- signal: itemid, 18762-21599.000001 s, 39511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel itemid: OpenRCA metric_node itemid, 18762-21599.000001 s.
```

<!-- signal: name, 18762-21599.000001 s, 39511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel name: OpenRCA metric_node name, 18762-21599.000001 s.
```

<!-- signal: value, 18762-21599.000001 s, 39511 values -->
![value](signal-24-value.svg)

```text
          Channel value: OpenRCA metric_node value, 18762-21599.000001 s.
```

```text
    Source: metric_service.csv
      Source: all rows
        Source: part 00000
```

<!-- signal: bomc_id, 0-21598.000001 s, 171952 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel bomc_id: OpenRCA metric_service bomc_id, 0-21598.000001 s.
```

<!-- signal: cmdb_id, 0-21598.000001 s, 171952 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_service cmdb_id, 0-21598.000001 s.
```

<!-- signal: itemid, 0-21598.000001 s, 171952 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel itemid: OpenRCA metric_service itemid, 0-21598.000001 s.
```

<!-- signal: name, 0-21598.000001 s, 171952 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel name: OpenRCA metric_service name, 0-21598.000001 s.
```

<!-- signal: value, 0-21598.000001 s, 171952 values -->
![value](signal-29-value.svg)

```text
          Channel value: OpenRCA metric_service value, 0-21598.000001 s.
```

```text
  Source: traces
    Source: trace_span.csv
      Source: all rows
        Source: part 00000
```

<!-- signal: callType, 0.016-547.712001 s, 254514 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 0.016-547.712001 s.
```

<!-- signal: cmdb_id, 0.016-547.712001 s, 254514 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 0.016-547.712001 s.
```

<!-- signal: dsName, 0.016-547.712001 s, 254514 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 0.016-547.712001 s.
```

<!-- signal: elapsedTime, 0.016-547.712001 s, 254514 values -->
![elapsedTime](signal-33-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 0.016-547.712001 s.
```

<!-- signal: id, 0.016-547.712001 s, 254514 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 0.016-547.712001 s.
```

<!-- signal: pid, 0.016-547.712001 s, 254514 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 0.016-547.712001 s.
```

<!-- signal: serviceName, 0.016-547.712001 s, 254514 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 0.016-547.712001 s.
```

<!-- signal: success, 0.016-547.712001 s, 254514 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 0.016-547.712001 s.
```

<!-- signal: traceId, 0.016-547.712001 s, 254514 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 0.016-547.712001 s.
```

```text
        Source: part 00001
```

<!-- signal: callType, 547.712-553.496001 s, 7630 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 547.712-553.496001 s.
```

<!-- signal: cmdb_id, 547.712-553.496001 s, 7630 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 547.712-553.496001 s.
```

<!-- signal: dsName, 547.712-553.496001 s, 7630 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 547.712-553.496001 s.
```

<!-- signal: elapsedTime, 547.712-553.496001 s, 7630 values -->
![elapsedTime](signal-42-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 547.712-553.496001 s.
```

<!-- signal: id, 547.712-553.496001 s, 7630 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 547.712-553.496001 s.
```

<!-- signal: pid, 547.712-553.496001 s, 7630 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 547.712-553.496001 s.
```

<!-- signal: serviceName, 547.712-553.496001 s, 7630 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 547.712-553.496001 s.
```

<!-- signal: success, 547.712-553.496001 s, 7630 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 547.712-553.496001 s.
```

<!-- signal: traceId, 547.712-553.496001 s, 7630 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 547.712-553.496001 s.
```

```text
        Source: part 00002
```

<!-- signal: callType, 553.497-1206.199001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 553.497-1206.199001 s.
```

<!-- signal: cmdb_id, 553.497-1206.199001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 553.497-1206.199001 s.
```

<!-- signal: dsName, 553.497-1206.199001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 553.497-1206.199001 s.
```

<!-- signal: elapsedTime, 553.497-1206.199001 s, 254511 values -->
![elapsedTime](signal-51-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 553.497-1206.199001 s.
```

<!-- signal: id, 553.497-1206.199001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 553.497-1206.199001 s.
```

<!-- signal: pid, 553.497-1206.199001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 553.497-1206.199001 s.
```

<!-- signal: serviceName, 553.497-1206.199001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 553.497-1206.199001 s.
```

<!-- signal: success, 553.497-1206.199001 s, 254511 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 553.497-1206.199001 s.
```

<!-- signal: traceId, 553.497-1206.199001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 553.497-1206.199001 s.
```

```text
        Source: part 00003
```

<!-- signal: callType, 1206.199-1213.322001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 1206.199-1213.322001 s.
```

<!-- signal: cmdb_id, 1206.199-1213.322001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 1206.199-1213.322001 s.
```

<!-- signal: dsName, 1206.199-1213.322001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 1206.199-1213.322001 s.
```

<!-- signal: elapsedTime, 1206.199-1213.322001 s, 7633 values -->
![elapsedTime](signal-60-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 1206.199-1213.322001 s.
```

<!-- signal: id, 1206.199-1213.322001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 1206.199-1213.322001 s.
```

<!-- signal: pid, 1206.199-1213.322001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 1206.199-1213.322001 s.
```

<!-- signal: serviceName, 1206.199-1213.322001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 1206.199-1213.322001 s.
```

<!-- signal: success, 1206.199-1213.322001 s, 7633 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 1206.199-1213.322001 s.
```

<!-- signal: traceId, 1206.199-1213.322001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 1206.199-1213.322001 s.
```

```text
        Source: part 00004
```

<!-- signal: callType, 1213.322-1769.352001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 1213.322-1769.352001 s.
```

<!-- signal: cmdb_id, 1213.322-1769.352001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 1213.322-1769.352001 s.
```

<!-- signal: dsName, 1213.322-1769.352001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 1213.322-1769.352001 s.
```

<!-- signal: elapsedTime, 1213.322-1769.352001 s, 254509 values -->
![elapsedTime](signal-69-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 1213.322-1769.352001 s.
```

<!-- signal: id, 1213.322-1769.352001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 1213.322-1769.352001 s.
```

<!-- signal: pid, 1213.322-1769.352001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 1213.322-1769.352001 s.
```

<!-- signal: serviceName, 1213.322-1769.352001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 1213.322-1769.352001 s.
```

<!-- signal: success, 1213.322-1769.352001 s, 254509 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 1213.322-1769.352001 s.
```

<!-- signal: traceId, 1213.322-1769.352001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 1213.322-1769.352001 s.
```

```text
        Source: part 00005
```

<!-- signal: callType, 1769.352-1769.352001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 1769.352-1769.352001 s.
```

<!-- signal: cmdb_id, 1769.352-1769.352001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 1769.352-1769.352001 s.
```

<!-- signal: dsName, 1769.352-1769.352001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 1769.352-1769.352001 s.
```

<!-- signal: elapsedTime, 1769.352-1769.352001 s, 1 values -->
![elapsedTime](signal-78-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 1769.352-1769.352001 s.
```

<!-- signal: id, 1769.352-1769.352001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 1769.352-1769.352001 s.
```

<!-- signal: pid, 1769.352-1769.352001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 1769.352-1769.352001 s.
```

<!-- signal: serviceName, 1769.352-1769.352001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 1769.352-1769.352001 s.
```

<!-- signal: success, 1769.352-1769.352001 s, 1 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 1769.352-1769.352001 s.
```

<!-- signal: traceId, 1769.352-1769.352001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 1769.352-1769.352001 s.
```

```text
        Source: part 00006
```

<!-- signal: callType, 1769.352-1807.938001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 1769.352-1807.938001 s.
```

<!-- signal: cmdb_id, 1769.352-1807.938001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 1769.352-1807.938001 s.
```

<!-- signal: dsName, 1769.352-1807.938001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 1769.352-1807.938001 s.
```

<!-- signal: elapsedTime, 1769.352-1807.938001 s, 7634 values -->
![elapsedTime](signal-87-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 1769.352-1807.938001 s.
```

<!-- signal: id, 1769.352-1807.938001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 1769.352-1807.938001 s.
```

<!-- signal: pid, 1769.352-1807.938001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 1769.352-1807.938001 s.
```

<!-- signal: serviceName, 1769.352-1807.938001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 1769.352-1807.938001 s.
```

<!-- signal: success, 1769.352-1807.938001 s, 7634 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 1769.352-1807.938001 s.
```

<!-- signal: traceId, 1769.352-1807.938001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 1769.352-1807.938001 s.
```

```text
        Source: part 00007
```

<!-- signal: callType, 1807.939-2349.157001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 1807.939-2349.157001 s.
```

<!-- signal: cmdb_id, 1807.939-2349.157001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 1807.939-2349.157001 s.
```

<!-- signal: dsName, 1807.939-2349.157001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 1807.939-2349.157001 s.
```

<!-- signal: elapsedTime, 1807.939-2349.157001 s, 254509 values -->
![elapsedTime](signal-96-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 1807.939-2349.157001 s.
```

<!-- signal: id, 1807.939-2349.157001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 1807.939-2349.157001 s.
```

<!-- signal: pid, 1807.939-2349.157001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 1807.939-2349.157001 s.
```

<!-- signal: serviceName, 1807.939-2349.157001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 1807.939-2349.157001 s.
```

<!-- signal: success, 1807.939-2349.157001 s, 254509 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 1807.939-2349.157001 s.
```

<!-- signal: traceId, 1807.939-2349.157001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 1807.939-2349.157001 s.
```

```text
        Source: part 00008
```

<!-- signal: callType, 2349.158-2355.059001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 2349.158-2355.059001 s.
```

<!-- signal: cmdb_id, 2349.158-2355.059001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 2349.158-2355.059001 s.
```

<!-- signal: dsName, 2349.158-2355.059001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 2349.158-2355.059001 s.
```

<!-- signal: elapsedTime, 2349.158-2355.059001 s, 7635 values -->
![elapsedTime](signal-105-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 2349.158-2355.059001 s.
```

<!-- signal: id, 2349.158-2355.059001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 2349.158-2355.059001 s.
```

<!-- signal: pid, 2349.158-2355.059001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 2349.158-2355.059001 s.
```

<!-- signal: serviceName, 2349.158-2355.059001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 2349.158-2355.059001 s.
```

<!-- signal: success, 2349.158-2355.059001 s, 7635 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 2349.158-2355.059001 s.
```

<!-- signal: traceId, 2349.158-2355.059001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 2349.158-2355.059001 s.
```

```text
        Source: part 00009
```

<!-- signal: callType, 2355.06-2889.351001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 2355.06-2889.351001 s.
```

<!-- signal: cmdb_id, 2355.06-2889.351001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 2355.06-2889.351001 s.
```

<!-- signal: dsName, 2355.06-2889.351001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 2355.06-2889.351001 s.
```

<!-- signal: elapsedTime, 2355.06-2889.351001 s, 254510 values -->
![elapsedTime](signal-114-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 2355.06-2889.351001 s.
```

<!-- signal: id, 2355.06-2889.351001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 2355.06-2889.351001 s.
```

<!-- signal: pid, 2355.06-2889.351001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 2355.06-2889.351001 s.
```

<!-- signal: serviceName, 2355.06-2889.351001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 2355.06-2889.351001 s.
```

<!-- signal: success, 2355.06-2889.351001 s, 254510 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 2355.06-2889.351001 s.
```

<!-- signal: traceId, 2355.06-2889.351001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 2355.06-2889.351001 s.
```

```text
        Source: part 00010
```

<!-- signal: callType, 2889.352-2895.084001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 2889.352-2895.084001 s.
```

<!-- signal: cmdb_id, 2889.352-2895.084001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 2889.352-2895.084001 s.
```

<!-- signal: dsName, 2889.352-2895.084001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 2889.352-2895.084001 s.
```

<!-- signal: elapsedTime, 2889.352-2895.084001 s, 7634 values -->
![elapsedTime](signal-123-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 2889.352-2895.084001 s.
```

<!-- signal: id, 2889.352-2895.084001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 2889.352-2895.084001 s.
```

<!-- signal: pid, 2889.352-2895.084001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 2889.352-2895.084001 s.
```

<!-- signal: serviceName, 2889.352-2895.084001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 2889.352-2895.084001 s.
```

<!-- signal: success, 2889.352-2895.084001 s, 7634 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 2889.352-2895.084001 s.
```

<!-- signal: traceId, 2889.352-2895.084001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 2889.352-2895.084001 s.
```

```text
        Source: part 00011
```

<!-- signal: callType, 2895.086-3373.380001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 2895.086-3373.380001 s.
```

<!-- signal: cmdb_id, 2895.086-3373.380001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 2895.086-3373.380001 s.
```

<!-- signal: dsName, 2895.086-3373.380001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 2895.086-3373.380001 s.
```

<!-- signal: elapsedTime, 2895.086-3373.380001 s, 254510 values -->
![elapsedTime](signal-132-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 2895.086-3373.380001 s.
```

<!-- signal: id, 2895.086-3373.380001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 2895.086-3373.380001 s.
```

<!-- signal: pid, 2895.086-3373.380001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 2895.086-3373.380001 s.
```

<!-- signal: serviceName, 2895.086-3373.380001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 2895.086-3373.380001 s.
```

<!-- signal: success, 2895.086-3373.380001 s, 254510 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 2895.086-3373.380001 s.
```

<!-- signal: traceId, 2895.086-3373.380001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 2895.086-3373.380001 s.
```

```text
        Source: part 00012
```

<!-- signal: callType, 3373.38-3381.268001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 3373.38-3381.268001 s.
```

<!-- signal: cmdb_id, 3373.38-3381.268001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 3373.38-3381.268001 s.
```

<!-- signal: dsName, 3373.38-3381.268001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 3373.38-3381.268001 s.
```

<!-- signal: elapsedTime, 3373.38-3381.268001 s, 7634 values -->
![elapsedTime](signal-141-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 3373.38-3381.268001 s.
```

<!-- signal: id, 3373.38-3381.268001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 3373.38-3381.268001 s.
```

<!-- signal: pid, 3373.38-3381.268001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 3373.38-3381.268001 s.
```

<!-- signal: serviceName, 3373.38-3381.268001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 3373.38-3381.268001 s.
```

<!-- signal: success, 3373.38-3381.268001 s, 7634 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 3373.38-3381.268001 s.
```

<!-- signal: traceId, 3373.38-3381.268001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 3373.38-3381.268001 s.
```

```text
        Source: part 00013
```

<!-- signal: callType, 3381.275-3793.425001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 3381.275-3793.425001 s.
```

<!-- signal: cmdb_id, 3381.275-3793.425001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 3381.275-3793.425001 s.
```

<!-- signal: dsName, 3381.275-3793.425001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 3381.275-3793.425001 s.
```

<!-- signal: elapsedTime, 3381.275-3793.425001 s, 254512 values -->
![elapsedTime](signal-150-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 3381.275-3793.425001 s.
```

<!-- signal: id, 3381.275-3793.425001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 3381.275-3793.425001 s.
```

<!-- signal: pid, 3381.275-3793.425001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 3381.275-3793.425001 s.
```

<!-- signal: serviceName, 3381.275-3793.425001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 3381.275-3793.425001 s.
```

<!-- signal: success, 3381.275-3793.425001 s, 254512 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 3381.275-3793.425001 s.
```

<!-- signal: traceId, 3381.275-3793.425001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 3381.275-3793.425001 s.
```

```text
        Source: part 00014
```

<!-- signal: callType, 3793.428-3801.894001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 3793.428-3801.894001 s.
```

<!-- signal: cmdb_id, 3793.428-3801.894001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 3793.428-3801.894001 s.
```

<!-- signal: dsName, 3793.428-3801.894001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 3793.428-3801.894001 s.
```

<!-- signal: elapsedTime, 3793.428-3801.894001 s, 7632 values -->
![elapsedTime](signal-159-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 3793.428-3801.894001 s.
```

<!-- signal: id, 3793.428-3801.894001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 3793.428-3801.894001 s.
```

<!-- signal: pid, 3793.428-3801.894001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 3793.428-3801.894001 s.
```

<!-- signal: serviceName, 3793.428-3801.894001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 3793.428-3801.894001 s.
```

<!-- signal: success, 3793.428-3801.894001 s, 7632 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 3793.428-3801.894001 s.
```

<!-- signal: traceId, 3793.428-3801.894001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 3793.428-3801.894001 s.
```

```text
        Source: part 00015
```

<!-- signal: callType, 3801.894-4272.848001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 3801.894-4272.848001 s.
```

<!-- signal: cmdb_id, 3801.894-4272.848001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 3801.894-4272.848001 s.
```

<!-- signal: dsName, 3801.894-4272.848001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 3801.894-4272.848001 s.
```

<!-- signal: elapsedTime, 3801.894-4272.848001 s, 254511 values -->
![elapsedTime](signal-168-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 3801.894-4272.848001 s.
```

<!-- signal: id, 3801.894-4272.848001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 3801.894-4272.848001 s.
```

<!-- signal: pid, 3801.894-4272.848001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 3801.894-4272.848001 s.
```

<!-- signal: serviceName, 3801.894-4272.848001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 3801.894-4272.848001 s.
```

<!-- signal: success, 3801.894-4272.848001 s, 254511 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 3801.894-4272.848001 s.
```

<!-- signal: traceId, 3801.894-4272.848001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 3801.894-4272.848001 s.
```

```text
        Source: part 00016
```

<!-- signal: callType, 4272.848-4279.181001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 4272.848-4279.181001 s.
```

<!-- signal: cmdb_id, 4272.848-4279.181001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 4272.848-4279.181001 s.
```

<!-- signal: dsName, 4272.848-4279.181001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 4272.848-4279.181001 s.
```

<!-- signal: elapsedTime, 4272.848-4279.181001 s, 7633 values -->
![elapsedTime](signal-177-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 4272.848-4279.181001 s.
```

<!-- signal: id, 4272.848-4279.181001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 4272.848-4279.181001 s.
```

<!-- signal: pid, 4272.848-4279.181001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 4272.848-4279.181001 s.
```

<!-- signal: serviceName, 4272.848-4279.181001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 4272.848-4279.181001 s.
```

<!-- signal: success, 4272.848-4279.181001 s, 7633 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 4272.848-4279.181001 s.
```

<!-- signal: traceId, 4272.848-4279.181001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 4272.848-4279.181001 s.
```

```text
        Source: part 00017
```

<!-- signal: callType, 4279.181-4753.899001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 4279.181-4753.899001 s.
```

<!-- signal: cmdb_id, 4279.181-4753.899001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 4279.181-4753.899001 s.
```

<!-- signal: dsName, 4279.181-4753.899001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 4279.181-4753.899001 s.
```

<!-- signal: elapsedTime, 4279.181-4753.899001 s, 254510 values -->
![elapsedTime](signal-186-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 4279.181-4753.899001 s.
```

<!-- signal: id, 4279.181-4753.899001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 4279.181-4753.899001 s.
```

<!-- signal: pid, 4279.181-4753.899001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 4279.181-4753.899001 s.
```

<!-- signal: serviceName, 4279.181-4753.899001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 4279.181-4753.899001 s.
```

<!-- signal: success, 4279.181-4753.899001 s, 254510 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 4279.181-4753.899001 s.
```

<!-- signal: traceId, 4279.181-4753.899001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 4279.181-4753.899001 s.
```

```text
        Source: part 00018
```

<!-- signal: callType, 4753.904-4760.942001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 4753.904-4760.942001 s.
```

<!-- signal: cmdb_id, 4753.904-4760.942001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 4753.904-4760.942001 s.
```

<!-- signal: dsName, 4753.904-4760.942001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 4753.904-4760.942001 s.
```

<!-- signal: elapsedTime, 4753.904-4760.942001 s, 7634 values -->
![elapsedTime](signal-195-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 4753.904-4760.942001 s.
```

<!-- signal: id, 4753.904-4760.942001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 4753.904-4760.942001 s.
```

<!-- signal: pid, 4753.904-4760.942001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 4753.904-4760.942001 s.
```

<!-- signal: serviceName, 4753.904-4760.942001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 4753.904-4760.942001 s.
```

<!-- signal: success, 4753.904-4760.942001 s, 7634 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 4753.904-4760.942001 s.
```

<!-- signal: traceId, 4753.904-4760.942001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 4753.904-4760.942001 s.
```

```text
        Source: part 00019
```

<!-- signal: callType, 4760.942-5225.422001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 4760.942-5225.422001 s.
```

<!-- signal: cmdb_id, 4760.942-5225.422001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 4760.942-5225.422001 s.
```

<!-- signal: dsName, 4760.942-5225.422001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 4760.942-5225.422001 s.
```

<!-- signal: elapsedTime, 4760.942-5225.422001 s, 254511 values -->
![elapsedTime](signal-204-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 4760.942-5225.422001 s.
```

<!-- signal: id, 4760.942-5225.422001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 4760.942-5225.422001 s.
```

<!-- signal: pid, 4760.942-5225.422001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 4760.942-5225.422001 s.
```

<!-- signal: serviceName, 4760.942-5225.422001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 4760.942-5225.422001 s.
```

<!-- signal: success, 4760.942-5225.422001 s, 254511 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 4760.942-5225.422001 s.
```

<!-- signal: traceId, 4760.942-5225.422001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 4760.942-5225.422001 s.
```

```text
        Source: part 00020
```

<!-- signal: callType, 5225.422-5231.196001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 5225.422-5231.196001 s.
```

<!-- signal: cmdb_id, 5225.422-5231.196001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 5225.422-5231.196001 s.
```

<!-- signal: dsName, 5225.422-5231.196001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 5225.422-5231.196001 s.
```

<!-- signal: elapsedTime, 5225.422-5231.196001 s, 7633 values -->
![elapsedTime](signal-213-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 5225.422-5231.196001 s.
```

<!-- signal: id, 5225.422-5231.196001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 5225.422-5231.196001 s.
```

<!-- signal: pid, 5225.422-5231.196001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 5225.422-5231.196001 s.
```

<!-- signal: serviceName, 5225.422-5231.196001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 5225.422-5231.196001 s.
```

<!-- signal: success, 5225.422-5231.196001 s, 7633 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 5225.422-5231.196001 s.
```

<!-- signal: traceId, 5225.422-5231.196001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 5225.422-5231.196001 s.
```

```text
        Source: part 00021
```

<!-- signal: callType, 5231.197-5672.658001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 5231.197-5672.658001 s.
```

<!-- signal: cmdb_id, 5231.197-5672.658001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 5231.197-5672.658001 s.
```

<!-- signal: dsName, 5231.197-5672.658001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 5231.197-5672.658001 s.
```

<!-- signal: elapsedTime, 5231.197-5672.658001 s, 254509 values -->
![elapsedTime](signal-222-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 5231.197-5672.658001 s.
```

<!-- signal: id, 5231.197-5672.658001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 5231.197-5672.658001 s.
```

<!-- signal: pid, 5231.197-5672.658001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 5231.197-5672.658001 s.
```

<!-- signal: serviceName, 5231.197-5672.658001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 5231.197-5672.658001 s.
```

<!-- signal: success, 5231.197-5672.658001 s, 254509 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 5231.197-5672.658001 s.
```

<!-- signal: traceId, 5231.197-5672.658001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 5231.197-5672.658001 s.
```

```text
        Source: part 00022
```

<!-- signal: callType, 5672.658-5706.970001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 5672.658-5706.970001 s.
```

<!-- signal: cmdb_id, 5672.658-5706.970001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 5672.658-5706.970001 s.
```

<!-- signal: dsName, 5672.658-5706.970001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 5672.658-5706.970001 s.
```

<!-- signal: elapsedTime, 5672.658-5706.970001 s, 7635 values -->
![elapsedTime](signal-231-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 5672.658-5706.970001 s.
```

<!-- signal: id, 5672.658-5706.970001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 5672.658-5706.970001 s.
```

<!-- signal: pid, 5672.658-5706.970001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 5672.658-5706.970001 s.
```

<!-- signal: serviceName, 5672.658-5706.970001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 5672.658-5706.970001 s.
```

<!-- signal: success, 5672.658-5706.970001 s, 7635 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 5672.658-5706.970001 s.
```

<!-- signal: traceId, 5672.658-5706.970001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 5672.658-5706.970001 s.
```

```text
        Source: part 00023
```

<!-- signal: callType, 5706.97-6139.058001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 5706.97-6139.058001 s.
```

<!-- signal: cmdb_id, 5706.97-6139.058001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 5706.97-6139.058001 s.
```

<!-- signal: dsName, 5706.97-6139.058001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 5706.97-6139.058001 s.
```

<!-- signal: elapsedTime, 5706.97-6139.058001 s, 254510 values -->
![elapsedTime](signal-240-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 5706.97-6139.058001 s.
```

<!-- signal: id, 5706.97-6139.058001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 5706.97-6139.058001 s.
```

<!-- signal: pid, 5706.97-6139.058001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 5706.97-6139.058001 s.
```

<!-- signal: serviceName, 5706.97-6139.058001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 5706.97-6139.058001 s.
```

<!-- signal: success, 5706.97-6139.058001 s, 254510 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 5706.97-6139.058001 s.
```

<!-- signal: traceId, 5706.97-6139.058001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 5706.97-6139.058001 s.
```

```text
        Source: part 00024
```

<!-- signal: callType, 6139.06-6148.943001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 6139.06-6148.943001 s.
```

<!-- signal: cmdb_id, 6139.06-6148.943001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 6139.06-6148.943001 s.
```

<!-- signal: dsName, 6139.06-6148.943001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 6139.06-6148.943001 s.
```

<!-- signal: elapsedTime, 6139.06-6148.943001 s, 7634 values -->
![elapsedTime](signal-249-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 6139.06-6148.943001 s.
```

<!-- signal: id, 6139.06-6148.943001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 6139.06-6148.943001 s.
```

<!-- signal: pid, 6139.06-6148.943001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 6139.06-6148.943001 s.
```

<!-- signal: serviceName, 6139.06-6148.943001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 6139.06-6148.943001 s.
```

<!-- signal: success, 6139.06-6148.943001 s, 7634 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 6139.06-6148.943001 s.
```

<!-- signal: traceId, 6139.06-6148.943001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 6139.06-6148.943001 s.
```

```text
        Source: part 00025
```

<!-- signal: callType, 6148.943-6616.041001 s, 254315 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 6148.943-6616.041001 s.
```

<!-- signal: cmdb_id, 6148.943-6616.041001 s, 254315 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 6148.943-6616.041001 s.
```

<!-- signal: dsName, 6148.943-6616.041001 s, 254315 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 6148.943-6616.041001 s.
```

<!-- signal: elapsedTime, 6148.943-6616.041001 s, 254315 values -->
![elapsedTime](signal-258-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 6148.943-6616.041001 s.
```

<!-- signal: id, 6148.943-6616.041001 s, 254315 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 6148.943-6616.041001 s.
```

<!-- signal: pid, 6148.943-6616.041001 s, 254315 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 6148.943-6616.041001 s.
```

<!-- signal: serviceName, 6148.943-6616.041001 s, 254315 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 6148.943-6616.041001 s.
```

<!-- signal: success, 6148.943-6616.041001 s, 254315 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 6148.943-6616.041001 s.
```

<!-- signal: traceId, 6148.943-6616.041001 s, 254315 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 6148.943-6616.041001 s.
```

```text
        Source: part 00026
```

<!-- signal: callType, 6616.041-6627.145001 s, 7829 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 6616.041-6627.145001 s.
```

<!-- signal: cmdb_id, 6616.041-6627.145001 s, 7829 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 6616.041-6627.145001 s.
```

<!-- signal: dsName, 6616.041-6627.145001 s, 7829 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 6616.041-6627.145001 s.
```

<!-- signal: elapsedTime, 6616.041-6627.145001 s, 7829 values -->
![elapsedTime](signal-267-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 6616.041-6627.145001 s.
```

<!-- signal: id, 6616.041-6627.145001 s, 7829 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 6616.041-6627.145001 s.
```

<!-- signal: pid, 6616.041-6627.145001 s, 7829 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 6616.041-6627.145001 s.
```

<!-- signal: serviceName, 6616.041-6627.145001 s, 7829 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 6616.041-6627.145001 s.
```

<!-- signal: success, 6616.041-6627.145001 s, 7829 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 6616.041-6627.145001 s.
```

<!-- signal: traceId, 6616.041-6627.145001 s, 7829 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 6616.041-6627.145001 s.
```

```text
        Source: part 00027
```

<!-- signal: callType, 6627.145-7105.252001 s, 254446 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 6627.145-7105.252001 s.
```

<!-- signal: cmdb_id, 6627.145-7105.252001 s, 254446 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 6627.145-7105.252001 s.
```

<!-- signal: dsName, 6627.145-7105.252001 s, 254446 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 6627.145-7105.252001 s.
```

<!-- signal: elapsedTime, 6627.145-7105.252001 s, 254446 values -->
![elapsedTime](signal-276-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 6627.145-7105.252001 s.
```

<!-- signal: id, 6627.145-7105.252001 s, 254446 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 6627.145-7105.252001 s.
```

<!-- signal: pid, 6627.145-7105.252001 s, 254446 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 6627.145-7105.252001 s.
```

<!-- signal: serviceName, 6627.145-7105.252001 s, 254446 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 6627.145-7105.252001 s.
```

<!-- signal: success, 6627.145-7105.252001 s, 254446 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 6627.145-7105.252001 s.
```

<!-- signal: traceId, 6627.145-7105.252001 s, 254446 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 6627.145-7105.252001 s.
```

```text
        Source: part 00028
```

<!-- signal: callType, 7105.253-7105.253001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 7105.253-7105.253001 s.
```

<!-- signal: cmdb_id, 7105.253-7105.253001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 7105.253-7105.253001 s.
```

<!-- signal: dsName, 7105.253-7105.253001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 7105.253-7105.253001 s.
```

<!-- signal: elapsedTime, 7105.253-7105.253001 s, 1 values -->
![elapsedTime](signal-285-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 7105.253-7105.253001 s.
```

<!-- signal: id, 7105.253-7105.253001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 7105.253-7105.253001 s.
```

<!-- signal: pid, 7105.253-7105.253001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 7105.253-7105.253001 s.
```

<!-- signal: serviceName, 7105.253-7105.253001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 7105.253-7105.253001 s.
```

<!-- signal: success, 7105.253-7105.253001 s, 1 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 7105.253-7105.253001 s.
```

<!-- signal: traceId, 7105.253-7105.253001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 7105.253-7105.253001 s.
```

```text
        Source: part 00029
```

<!-- signal: callType, 7105.253-7140.202001 s, 7697 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 7105.253-7140.202001 s.
```

<!-- signal: cmdb_id, 7105.253-7140.202001 s, 7697 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 7105.253-7140.202001 s.
```

<!-- signal: dsName, 7105.253-7140.202001 s, 7697 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 7105.253-7140.202001 s.
```

<!-- signal: elapsedTime, 7105.253-7140.202001 s, 7697 values -->
![elapsedTime](signal-294-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 7105.253-7140.202001 s.
```

<!-- signal: id, 7105.253-7140.202001 s, 7697 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 7105.253-7140.202001 s.
```

<!-- signal: pid, 7105.253-7140.202001 s, 7697 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 7105.253-7140.202001 s.
```

<!-- signal: serviceName, 7105.253-7140.202001 s, 7697 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 7105.253-7140.202001 s.
```

<!-- signal: success, 7105.253-7140.202001 s, 7697 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 7105.253-7140.202001 s.
```

<!-- signal: traceId, 7105.253-7140.202001 s, 7697 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 7105.253-7140.202001 s.
```

```text
        Source: part 00030
```

<!-- signal: callType, 7140.203-7527.468001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 7140.203-7527.468001 s.
```

<!-- signal: cmdb_id, 7140.203-7527.468001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 7140.203-7527.468001 s.
```

<!-- signal: dsName, 7140.203-7527.468001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 7140.203-7527.468001 s.
```

<!-- signal: elapsedTime, 7140.203-7527.468001 s, 254511 values -->
![elapsedTime](signal-303-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 7140.203-7527.468001 s.
```

<!-- signal: id, 7140.203-7527.468001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 7140.203-7527.468001 s.
```

<!-- signal: pid, 7140.203-7527.468001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 7140.203-7527.468001 s.
```

<!-- signal: serviceName, 7140.203-7527.468001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 7140.203-7527.468001 s.
```

<!-- signal: success, 7140.203-7527.468001 s, 254511 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 7140.203-7527.468001 s.
```

<!-- signal: traceId, 7140.203-7527.468001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 7140.203-7527.468001 s.
```

```text
        Source: part 00031
```

<!-- signal: callType, 7527.471-7563.591001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 7527.471-7563.591001 s.
```

<!-- signal: cmdb_id, 7527.471-7563.591001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 7527.471-7563.591001 s.
```

<!-- signal: dsName, 7527.471-7563.591001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 7527.471-7563.591001 s.
```

<!-- signal: elapsedTime, 7527.471-7563.591001 s, 7633 values -->
![elapsedTime](signal-312-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 7527.471-7563.591001 s.
```

<!-- signal: id, 7527.471-7563.591001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 7527.471-7563.591001 s.
```

<!-- signal: pid, 7527.471-7563.591001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 7527.471-7563.591001 s.
```

<!-- signal: serviceName, 7527.471-7563.591001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 7527.471-7563.591001 s.
```

<!-- signal: success, 7527.471-7563.591001 s, 7633 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 7527.471-7563.591001 s.
```

<!-- signal: traceId, 7527.471-7563.591001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 7527.471-7563.591001 s.
```

```text
        Source: part 00032
```

<!-- signal: callType, 7563.6-7996.498001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 7563.6-7996.498001 s.
```

<!-- signal: cmdb_id, 7563.6-7996.498001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 7563.6-7996.498001 s.
```

<!-- signal: dsName, 7563.6-7996.498001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 7563.6-7996.498001 s.
```

<!-- signal: elapsedTime, 7563.6-7996.498001 s, 254512 values -->
![elapsedTime](signal-321-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 7563.6-7996.498001 s.
```

<!-- signal: id, 7563.6-7996.498001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 7563.6-7996.498001 s.
```

<!-- signal: pid, 7563.6-7996.498001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 7563.6-7996.498001 s.
```

<!-- signal: serviceName, 7563.6-7996.498001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 7563.6-7996.498001 s.
```

<!-- signal: success, 7563.6-7996.498001 s, 254512 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 7563.6-7996.498001 s.
```

<!-- signal: traceId, 7563.6-7996.498001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 7563.6-7996.498001 s.
```

```text
        Source: part 00033
```

<!-- signal: callType, 7996.498-8008.658001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 7996.498-8008.658001 s.
```

<!-- signal: cmdb_id, 7996.498-8008.658001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 7996.498-8008.658001 s.
```

<!-- signal: dsName, 7996.498-8008.658001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 7996.498-8008.658001 s.
```

<!-- signal: elapsedTime, 7996.498-8008.658001 s, 7632 values -->
![elapsedTime](signal-330-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 7996.498-8008.658001 s.
```

<!-- signal: id, 7996.498-8008.658001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 7996.498-8008.658001 s.
```

<!-- signal: pid, 7996.498-8008.658001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 7996.498-8008.658001 s.
```

<!-- signal: serviceName, 7996.498-8008.658001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 7996.498-8008.658001 s.
```

<!-- signal: success, 7996.498-8008.658001 s, 7632 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 7996.498-8008.658001 s.
```

<!-- signal: traceId, 7996.498-8008.658001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 7996.498-8008.658001 s.
```

```text
        Source: part 00034
```

<!-- signal: callType, 8008.662-8726.860001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 8008.662-8726.860001 s.
```

<!-- signal: cmdb_id, 8008.662-8726.860001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 8008.662-8726.860001 s.
```

<!-- signal: dsName, 8008.662-8726.860001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 8008.662-8726.860001 s.
```

<!-- signal: elapsedTime, 8008.662-8726.860001 s, 254509 values -->
![elapsedTime](signal-339-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 8008.662-8726.860001 s.
```

<!-- signal: id, 8008.662-8726.860001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 8008.662-8726.860001 s.
```

<!-- signal: pid, 8008.662-8726.860001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 8008.662-8726.860001 s.
```

<!-- signal: serviceName, 8008.662-8726.860001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 8008.662-8726.860001 s.
```

<!-- signal: success, 8008.662-8726.860001 s, 254509 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 8008.662-8726.860001 s.
```

<!-- signal: traceId, 8008.662-8726.860001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 8008.662-8726.860001 s.
```

```text
        Source: part 00035
```

<!-- signal: callType, 8726.861-8765.248001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 8726.861-8765.248001 s.
```

<!-- signal: cmdb_id, 8726.861-8765.248001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 8726.861-8765.248001 s.
```

<!-- signal: dsName, 8726.861-8765.248001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 8726.861-8765.248001 s.
```

<!-- signal: elapsedTime, 8726.861-8765.248001 s, 7635 values -->
![elapsedTime](signal-348-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 8726.861-8765.248001 s.
```

<!-- signal: id, 8726.861-8765.248001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 8726.861-8765.248001 s.
```

<!-- signal: pid, 8726.861-8765.248001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 8726.861-8765.248001 s.
```

<!-- signal: serviceName, 8726.861-8765.248001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 8726.861-8765.248001 s.
```

<!-- signal: success, 8726.861-8765.248001 s, 7635 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 8726.861-8765.248001 s.
```

<!-- signal: traceId, 8726.861-8765.248001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 8726.861-8765.248001 s.
```

```text
        Source: part 00036
```

<!-- signal: callType, 8765.249-9254.641001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 8765.249-9254.641001 s.
```

<!-- signal: cmdb_id, 8765.249-9254.641001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 8765.249-9254.641001 s.
```

<!-- signal: dsName, 8765.249-9254.641001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 8765.249-9254.641001 s.
```

<!-- signal: elapsedTime, 8765.249-9254.641001 s, 254511 values -->
![elapsedTime](signal-357-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 8765.249-9254.641001 s.
```

<!-- signal: id, 8765.249-9254.641001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 8765.249-9254.641001 s.
```

<!-- signal: pid, 8765.249-9254.641001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 8765.249-9254.641001 s.
```

<!-- signal: serviceName, 8765.249-9254.641001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 8765.249-9254.641001 s.
```

<!-- signal: success, 8765.249-9254.641001 s, 254511 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 8765.249-9254.641001 s.
```

<!-- signal: traceId, 8765.249-9254.641001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 8765.249-9254.641001 s.
```

```text
        Source: part 00037
```

<!-- signal: callType, 9254.641-9261.955001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 9254.641-9261.955001 s.
```

<!-- signal: cmdb_id, 9254.641-9261.955001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 9254.641-9261.955001 s.
```

<!-- signal: dsName, 9254.641-9261.955001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 9254.641-9261.955001 s.
```

<!-- signal: elapsedTime, 9254.641-9261.955001 s, 7633 values -->
![elapsedTime](signal-366-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 9254.641-9261.955001 s.
```

<!-- signal: id, 9254.641-9261.955001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 9254.641-9261.955001 s.
```

<!-- signal: pid, 9254.641-9261.955001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 9254.641-9261.955001 s.
```

<!-- signal: serviceName, 9254.641-9261.955001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 9254.641-9261.955001 s.
```

<!-- signal: success, 9254.641-9261.955001 s, 7633 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 9254.641-9261.955001 s.
```

<!-- signal: traceId, 9254.641-9261.955001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 9254.641-9261.955001 s.
```

```text
        Source: part 00038
```

<!-- signal: callType, 9261.955-9803.009001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 9261.955-9803.009001 s.
```

<!-- signal: cmdb_id, 9261.955-9803.009001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 9261.955-9803.009001 s.
```

<!-- signal: dsName, 9261.955-9803.009001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 9261.955-9803.009001 s.
```

<!-- signal: elapsedTime, 9261.955-9803.009001 s, 254509 values -->
![elapsedTime](signal-375-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 9261.955-9803.009001 s.
```

<!-- signal: id, 9261.955-9803.009001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 9261.955-9803.009001 s.
```

<!-- signal: pid, 9261.955-9803.009001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 9261.955-9803.009001 s.
```

<!-- signal: serviceName, 9261.955-9803.009001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 9261.955-9803.009001 s.
```

<!-- signal: success, 9261.955-9803.009001 s, 254509 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 9261.955-9803.009001 s.
```

<!-- signal: traceId, 9261.955-9803.009001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 9261.955-9803.009001 s.
```

```text
        Source: part 00039
```

<!-- signal: callType, 9803.009-9845.760001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 9803.009-9845.760001 s.
```

<!-- signal: cmdb_id, 9803.009-9845.760001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 9803.009-9845.760001 s.
```

<!-- signal: dsName, 9803.009-9845.760001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 9803.009-9845.760001 s.
```

<!-- signal: elapsedTime, 9803.009-9845.760001 s, 7635 values -->
![elapsedTime](signal-384-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 9803.009-9845.760001 s.
```

<!-- signal: id, 9803.009-9845.760001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 9803.009-9845.760001 s.
```

<!-- signal: pid, 9803.009-9845.760001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 9803.009-9845.760001 s.
```

<!-- signal: serviceName, 9803.009-9845.760001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 9803.009-9845.760001 s.
```

<!-- signal: success, 9803.009-9845.760001 s, 7635 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 9803.009-9845.760001 s.
```

<!-- signal: traceId, 9803.009-9845.760001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 9803.009-9845.760001 s.
```

```text
        Source: part 00040
```

<!-- signal: callType, 9845.76-10399.598001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 9845.76-10399.598001 s.
```

<!-- signal: cmdb_id, 9845.76-10399.598001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 9845.76-10399.598001 s.
```

<!-- signal: dsName, 9845.76-10399.598001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 9845.76-10399.598001 s.
```

<!-- signal: elapsedTime, 9845.76-10399.598001 s, 254509 values -->
![elapsedTime](signal-393-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 9845.76-10399.598001 s.
```

<!-- signal: id, 9845.76-10399.598001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 9845.76-10399.598001 s.
```

<!-- signal: pid, 9845.76-10399.598001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 9845.76-10399.598001 s.
```

<!-- signal: serviceName, 9845.76-10399.598001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 9845.76-10399.598001 s.
```

<!-- signal: success, 9845.76-10399.598001 s, 254509 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 9845.76-10399.598001 s.
```

<!-- signal: traceId, 9845.76-10399.598001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 9845.76-10399.598001 s.
```

```text
        Source: part 00041
```

<!-- signal: callType, 10399.599-10445.068001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 10399.599-10445.068001 s.
```

<!-- signal: cmdb_id, 10399.599-10445.068001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 10399.599-10445.068001 s.
```

<!-- signal: dsName, 10399.599-10445.068001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 10399.599-10445.068001 s.
```

<!-- signal: elapsedTime, 10399.599-10445.068001 s, 7635 values -->
![elapsedTime](signal-402-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 10399.599-10445.068001 s.
```

<!-- signal: id, 10399.599-10445.068001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 10399.599-10445.068001 s.
```

<!-- signal: pid, 10399.599-10445.068001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 10399.599-10445.068001 s.
```

<!-- signal: serviceName, 10399.599-10445.068001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 10399.599-10445.068001 s.
```

<!-- signal: success, 10399.599-10445.068001 s, 7635 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 10399.599-10445.068001 s.
```

<!-- signal: traceId, 10399.599-10445.068001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 10399.599-10445.068001 s.
```

```text
        Source: part 00042
```

<!-- signal: callType, 10445.068-10937.180001 s, 254513 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 10445.068-10937.180001 s.
```

<!-- signal: cmdb_id, 10445.068-10937.180001 s, 254513 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 10445.068-10937.180001 s.
```

<!-- signal: dsName, 10445.068-10937.180001 s, 254513 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 10445.068-10937.180001 s.
```

<!-- signal: elapsedTime, 10445.068-10937.180001 s, 254513 values -->
![elapsedTime](signal-411-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 10445.068-10937.180001 s.
```

<!-- signal: id, 10445.068-10937.180001 s, 254513 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 10445.068-10937.180001 s.
```

<!-- signal: pid, 10445.068-10937.180001 s, 254513 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 10445.068-10937.180001 s.
```

<!-- signal: serviceName, 10445.068-10937.180001 s, 254513 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 10445.068-10937.180001 s.
```

<!-- signal: success, 10445.068-10937.180001 s, 254513 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 10445.068-10937.180001 s.
```

<!-- signal: traceId, 10445.068-10937.180001 s, 254513 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 10445.068-10937.180001 s.
```

```text
        Source: part 00043
```

<!-- signal: callType, 10937.181-10948.073001 s, 7631 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 10937.181-10948.073001 s.
```

<!-- signal: cmdb_id, 10937.181-10948.073001 s, 7631 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 10937.181-10948.073001 s.
```

<!-- signal: dsName, 10937.181-10948.073001 s, 7631 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 10937.181-10948.073001 s.
```

<!-- signal: elapsedTime, 10937.181-10948.073001 s, 7631 values -->
![elapsedTime](signal-420-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 10937.181-10948.073001 s.
```

<!-- signal: id, 10937.181-10948.073001 s, 7631 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 10937.181-10948.073001 s.
```

<!-- signal: pid, 10937.181-10948.073001 s, 7631 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 10937.181-10948.073001 s.
```

<!-- signal: serviceName, 10937.181-10948.073001 s, 7631 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 10937.181-10948.073001 s.
```

<!-- signal: success, 10937.181-10948.073001 s, 7631 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 10937.181-10948.073001 s.
```

<!-- signal: traceId, 10937.181-10948.073001 s, 7631 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 10937.181-10948.073001 s.
```

```text
        Source: part 00044
```

<!-- signal: callType, 10948.074-11551.703001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 10948.074-11551.703001 s.
```

<!-- signal: cmdb_id, 10948.074-11551.703001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 10948.074-11551.703001 s.
```

<!-- signal: dsName, 10948.074-11551.703001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 10948.074-11551.703001 s.
```

<!-- signal: elapsedTime, 10948.074-11551.703001 s, 254511 values -->
![elapsedTime](signal-429-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 10948.074-11551.703001 s.
```

<!-- signal: id, 10948.074-11551.703001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 10948.074-11551.703001 s.
```

<!-- signal: pid, 10948.074-11551.703001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 10948.074-11551.703001 s.
```

<!-- signal: serviceName, 10948.074-11551.703001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 10948.074-11551.703001 s.
```

<!-- signal: success, 10948.074-11551.703001 s, 254511 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 10948.074-11551.703001 s.
```

<!-- signal: traceId, 10948.074-11551.703001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 10948.074-11551.703001 s.
```

```text
        Source: part 00045
```

<!-- signal: callType, 11551.703-11588.051001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 11551.703-11588.051001 s.
```

<!-- signal: cmdb_id, 11551.703-11588.051001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 11551.703-11588.051001 s.
```

<!-- signal: dsName, 11551.703-11588.051001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 11551.703-11588.051001 s.
```

<!-- signal: elapsedTime, 11551.703-11588.051001 s, 7633 values -->
![elapsedTime](signal-438-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 11551.703-11588.051001 s.
```

<!-- signal: id, 11551.703-11588.051001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 11551.703-11588.051001 s.
```

<!-- signal: pid, 11551.703-11588.051001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 11551.703-11588.051001 s.
```

<!-- signal: serviceName, 11551.703-11588.051001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 11551.703-11588.051001 s.
```

<!-- signal: success, 11551.703-11588.051001 s, 7633 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 11551.703-11588.051001 s.
```

<!-- signal: traceId, 11551.703-11588.051001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 11551.703-11588.051001 s.
```

```text
        Source: part 00046
```

<!-- signal: callType, 11588.051-12379.485001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 11588.051-12379.485001 s.
```

<!-- signal: cmdb_id, 11588.051-12379.485001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 11588.051-12379.485001 s.
```

<!-- signal: dsName, 11588.051-12379.485001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 11588.051-12379.485001 s.
```

<!-- signal: elapsedTime, 11588.051-12379.485001 s, 254511 values -->
![elapsedTime](signal-447-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 11588.051-12379.485001 s.
```

<!-- signal: id, 11588.051-12379.485001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 11588.051-12379.485001 s.
```

<!-- signal: pid, 11588.051-12379.485001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 11588.051-12379.485001 s.
```

<!-- signal: serviceName, 11588.051-12379.485001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 11588.051-12379.485001 s.
```

<!-- signal: success, 11588.051-12379.485001 s, 254511 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 11588.051-12379.485001 s.
```

<!-- signal: traceId, 11588.051-12379.485001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 11588.051-12379.485001 s.
```

```text
        Source: part 00047
```

<!-- signal: callType, 12379.491-12424.339001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 12379.491-12424.339001 s.
```

<!-- signal: cmdb_id, 12379.491-12424.339001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 12379.491-12424.339001 s.
```

<!-- signal: dsName, 12379.491-12424.339001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 12379.491-12424.339001 s.
```

<!-- signal: elapsedTime, 12379.491-12424.339001 s, 7633 values -->
![elapsedTime](signal-456-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 12379.491-12424.339001 s.
```

<!-- signal: id, 12379.491-12424.339001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 12379.491-12424.339001 s.
```

<!-- signal: pid, 12379.491-12424.339001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 12379.491-12424.339001 s.
```

<!-- signal: serviceName, 12379.491-12424.339001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 12379.491-12424.339001 s.
```

<!-- signal: success, 12379.491-12424.339001 s, 7633 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 12379.491-12424.339001 s.
```

<!-- signal: traceId, 12379.491-12424.339001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 12379.491-12424.339001 s.
```

```text
        Source: part 00048
```

<!-- signal: callType, 12424.34-13081.845001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 12424.34-13081.845001 s.
```

<!-- signal: cmdb_id, 12424.34-13081.845001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 12424.34-13081.845001 s.
```

<!-- signal: dsName, 12424.34-13081.845001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 12424.34-13081.845001 s.
```

<!-- signal: elapsedTime, 12424.34-13081.845001 s, 254510 values -->
![elapsedTime](signal-465-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 12424.34-13081.845001 s.
```

<!-- signal: id, 12424.34-13081.845001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 12424.34-13081.845001 s.
```

<!-- signal: pid, 12424.34-13081.845001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 12424.34-13081.845001 s.
```

<!-- signal: serviceName, 12424.34-13081.845001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 12424.34-13081.845001 s.
```

<!-- signal: success, 12424.34-13081.845001 s, 254510 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 12424.34-13081.845001 s.
```

<!-- signal: traceId, 12424.34-13081.845001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 12424.34-13081.845001 s.
```

```text
        Source: part 00049
```

<!-- signal: callType, 13081.846-13081.846001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 13081.846-13081.846001 s.
```

<!-- signal: cmdb_id, 13081.846-13081.846001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 13081.846-13081.846001 s.
```

<!-- signal: dsName, 13081.846-13081.846001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 13081.846-13081.846001 s.
```

<!-- signal: elapsedTime, 13081.846-13081.846001 s, 1 values -->
![elapsedTime](signal-474-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 13081.846-13081.846001 s.
```

<!-- signal: id, 13081.846-13081.846001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 13081.846-13081.846001 s.
```

<!-- signal: pid, 13081.846-13081.846001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 13081.846-13081.846001 s.
```

<!-- signal: serviceName, 13081.846-13081.846001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 13081.846-13081.846001 s.
```

<!-- signal: success, 13081.846-13081.846001 s, 1 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 13081.846-13081.846001 s.
```

<!-- signal: traceId, 13081.846-13081.846001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 13081.846-13081.846001 s.
```

```text
        Source: part 00050
```

<!-- signal: callType, 13081.846-13089.864001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 13081.846-13089.864001 s.
```

<!-- signal: cmdb_id, 13081.846-13089.864001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 13081.846-13089.864001 s.
```

<!-- signal: dsName, 13081.846-13089.864001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 13081.846-13089.864001 s.
```

<!-- signal: elapsedTime, 13081.846-13089.864001 s, 7633 values -->
![elapsedTime](signal-483-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 13081.846-13089.864001 s.
```

<!-- signal: id, 13081.846-13089.864001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 13081.846-13089.864001 s.
```

<!-- signal: pid, 13081.846-13089.864001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 13081.846-13089.864001 s.
```

<!-- signal: serviceName, 13081.846-13089.864001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 13081.846-13089.864001 s.
```

<!-- signal: success, 13081.846-13089.864001 s, 7633 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 13081.846-13089.864001 s.
```

<!-- signal: traceId, 13081.846-13089.864001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 13081.846-13089.864001 s.
```

```text
        Source: part 00051
```

<!-- signal: callType, 13089.865-13746.844001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 13089.865-13746.844001 s.
```

<!-- signal: cmdb_id, 13089.865-13746.844001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 13089.865-13746.844001 s.
```

<!-- signal: dsName, 13089.865-13746.844001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 13089.865-13746.844001 s.
```

<!-- signal: elapsedTime, 13089.865-13746.844001 s, 254510 values -->
![elapsedTime](signal-492-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 13089.865-13746.844001 s.
```

<!-- signal: id, 13089.865-13746.844001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 13089.865-13746.844001 s.
```

<!-- signal: pid, 13089.865-13746.844001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 13089.865-13746.844001 s.
```

<!-- signal: serviceName, 13089.865-13746.844001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 13089.865-13746.844001 s.
```

<!-- signal: success, 13089.865-13746.844001 s, 254510 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 13089.865-13746.844001 s.
```

<!-- signal: traceId, 13089.865-13746.844001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 13089.865-13746.844001 s.
```

```text
        Source: part 00052
```

<!-- signal: callType, 13746.844-13752.855001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 13746.844-13752.855001 s.
```

<!-- signal: cmdb_id, 13746.844-13752.855001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 13746.844-13752.855001 s.
```

<!-- signal: dsName, 13746.844-13752.855001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 13746.844-13752.855001 s.
```

<!-- signal: elapsedTime, 13746.844-13752.855001 s, 7634 values -->
![elapsedTime](signal-501-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 13746.844-13752.855001 s.
```

<!-- signal: id, 13746.844-13752.855001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 13746.844-13752.855001 s.
```

<!-- signal: pid, 13746.844-13752.855001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 13746.844-13752.855001 s.
```

<!-- signal: serviceName, 13746.844-13752.855001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 13746.844-13752.855001 s.
```

<!-- signal: success, 13746.844-13752.855001 s, 7634 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 13746.844-13752.855001 s.
```

<!-- signal: traceId, 13746.844-13752.855001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 13746.844-13752.855001 s.
```

```text
        Source: part 00053
```

<!-- signal: callType, 13752.855-14353.083001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 13752.855-14353.083001 s.
```

<!-- signal: cmdb_id, 13752.855-14353.083001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 13752.855-14353.083001 s.
```

<!-- signal: dsName, 13752.855-14353.083001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 13752.855-14353.083001 s.
```

<!-- signal: elapsedTime, 13752.855-14353.083001 s, 254509 values -->
![elapsedTime](signal-510-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 13752.855-14353.083001 s.
```

<!-- signal: id, 13752.855-14353.083001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 13752.855-14353.083001 s.
```

<!-- signal: pid, 13752.855-14353.083001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 13752.855-14353.083001 s.
```

<!-- signal: serviceName, 13752.855-14353.083001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 13752.855-14353.083001 s.
```

<!-- signal: success, 13752.855-14353.083001 s, 254509 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 13752.855-14353.083001 s.
```

<!-- signal: traceId, 13752.855-14353.083001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 13752.855-14353.083001 s.
```

```text
        Source: part 00054
```

<!-- signal: callType, 14353.083-14360.718001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 14353.083-14360.718001 s.
```

<!-- signal: cmdb_id, 14353.083-14360.718001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 14353.083-14360.718001 s.
```

<!-- signal: dsName, 14353.083-14360.718001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 14353.083-14360.718001 s.
```

<!-- signal: elapsedTime, 14353.083-14360.718001 s, 7635 values -->
![elapsedTime](signal-519-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 14353.083-14360.718001 s.
```

<!-- signal: id, 14353.083-14360.718001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 14353.083-14360.718001 s.
```

<!-- signal: pid, 14353.083-14360.718001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 14353.083-14360.718001 s.
```

<!-- signal: serviceName, 14353.083-14360.718001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 14353.083-14360.718001 s.
```

<!-- signal: success, 14353.083-14360.718001 s, 7635 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 14353.083-14360.718001 s.
```

<!-- signal: traceId, 14353.083-14360.718001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 14353.083-14360.718001 s.
```

```text
        Source: part 00055
```

<!-- signal: callType, 14360.719-14894.372001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 14360.719-14894.372001 s.
```

<!-- signal: cmdb_id, 14360.719-14894.372001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 14360.719-14894.372001 s.
```

<!-- signal: dsName, 14360.719-14894.372001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 14360.719-14894.372001 s.
```

<!-- signal: elapsedTime, 14360.719-14894.372001 s, 254510 values -->
![elapsedTime](signal-528-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 14360.719-14894.372001 s.
```

<!-- signal: id, 14360.719-14894.372001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 14360.719-14894.372001 s.
```

<!-- signal: pid, 14360.719-14894.372001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 14360.719-14894.372001 s.
```

<!-- signal: serviceName, 14360.719-14894.372001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 14360.719-14894.372001 s.
```

<!-- signal: success, 14360.719-14894.372001 s, 254510 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 14360.719-14894.372001 s.
```

<!-- signal: traceId, 14360.719-14894.372001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 14360.719-14894.372001 s.
```

```text
        Source: part 00056
```

<!-- signal: callType, 14894.372-14894.372001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 14894.372-14894.372001 s.
```

<!-- signal: cmdb_id, 14894.372-14894.372001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 14894.372-14894.372001 s.
```

<!-- signal: dsName, 14894.372-14894.372001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 14894.372-14894.372001 s.
```

<!-- signal: elapsedTime, 14894.372-14894.372001 s, 1 values -->
![elapsedTime](signal-537-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 14894.372-14894.372001 s.
```

<!-- signal: id, 14894.372-14894.372001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 14894.372-14894.372001 s.
```

<!-- signal: pid, 14894.372-14894.372001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 14894.372-14894.372001 s.
```

<!-- signal: serviceName, 14894.372-14894.372001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 14894.372-14894.372001 s.
```

<!-- signal: success, 14894.372-14894.372001 s, 1 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 14894.372-14894.372001 s.
```

<!-- signal: traceId, 14894.372-14894.372001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 14894.372-14894.372001 s.
```

```text
        Source: part 00057
```

<!-- signal: callType, 14894.372-14902.548001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 14894.372-14902.548001 s.
```

<!-- signal: cmdb_id, 14894.372-14902.548001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 14894.372-14902.548001 s.
```

<!-- signal: dsName, 14894.372-14902.548001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 14894.372-14902.548001 s.
```

<!-- signal: elapsedTime, 14894.372-14902.548001 s, 7633 values -->
![elapsedTime](signal-546-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 14894.372-14902.548001 s.
```

<!-- signal: id, 14894.372-14902.548001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 14894.372-14902.548001 s.
```

<!-- signal: pid, 14894.372-14902.548001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 14894.372-14902.548001 s.
```

<!-- signal: serviceName, 14894.372-14902.548001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 14894.372-14902.548001 s.
```

<!-- signal: success, 14894.372-14902.548001 s, 7633 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 14894.372-14902.548001 s.
```

<!-- signal: traceId, 14894.372-14902.548001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 14894.372-14902.548001 s.
```

```text
        Source: part 00058
```

<!-- signal: callType, 14902.549-15509.303001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 14902.549-15509.303001 s.
```

<!-- signal: cmdb_id, 14902.549-15509.303001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 14902.549-15509.303001 s.
```

<!-- signal: dsName, 14902.549-15509.303001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 14902.549-15509.303001 s.
```

<!-- signal: elapsedTime, 14902.549-15509.303001 s, 254510 values -->
![elapsedTime](signal-555-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 14902.549-15509.303001 s.
```

<!-- signal: id, 14902.549-15509.303001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 14902.549-15509.303001 s.
```

<!-- signal: pid, 14902.549-15509.303001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 14902.549-15509.303001 s.
```

<!-- signal: serviceName, 14902.549-15509.303001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 14902.549-15509.303001 s.
```

<!-- signal: success, 14902.549-15509.303001 s, 254510 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 14902.549-15509.303001 s.
```

<!-- signal: traceId, 14902.549-15509.303001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 14902.549-15509.303001 s.
```

```text
        Source: part 00059
```

<!-- signal: callType, 15509.304-15533.363001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 15509.304-15533.363001 s.
```

<!-- signal: cmdb_id, 15509.304-15533.363001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 15509.304-15533.363001 s.
```

<!-- signal: dsName, 15509.304-15533.363001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 15509.304-15533.363001 s.
```

<!-- signal: elapsedTime, 15509.304-15533.363001 s, 7634 values -->
![elapsedTime](signal-564-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 15509.304-15533.363001 s.
```

<!-- signal: id, 15509.304-15533.363001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 15509.304-15533.363001 s.
```

<!-- signal: pid, 15509.304-15533.363001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 15509.304-15533.363001 s.
```

<!-- signal: serviceName, 15509.304-15533.363001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 15509.304-15533.363001 s.
```

<!-- signal: success, 15509.304-15533.363001 s, 7634 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 15509.304-15533.363001 s.
```

<!-- signal: traceId, 15509.304-15533.363001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 15509.304-15533.363001 s.
```

```text
        Source: part 00060
```

<!-- signal: callType, 15533.368-16156.021001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 15533.368-16156.021001 s.
```

<!-- signal: cmdb_id, 15533.368-16156.021001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 15533.368-16156.021001 s.
```

<!-- signal: dsName, 15533.368-16156.021001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 15533.368-16156.021001 s.
```

<!-- signal: elapsedTime, 15533.368-16156.021001 s, 254509 values -->
![elapsedTime](signal-573-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 15533.368-16156.021001 s.
```

<!-- signal: id, 15533.368-16156.021001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 15533.368-16156.021001 s.
```

<!-- signal: pid, 15533.368-16156.021001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 15533.368-16156.021001 s.
```

<!-- signal: serviceName, 15533.368-16156.021001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 15533.368-16156.021001 s.
```

<!-- signal: success, 15533.368-16156.021001 s, 254509 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 15533.368-16156.021001 s.
```

<!-- signal: traceId, 15533.368-16156.021001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 15533.368-16156.021001 s.
```

```text
        Source: part 00061
```

<!-- signal: callType, 16156.021-16156.021001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 16156.021-16156.021001 s.
```

<!-- signal: cmdb_id, 16156.021-16156.021001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 16156.021-16156.021001 s.
```

<!-- signal: dsName, 16156.021-16156.021001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 16156.021-16156.021001 s.
```

<!-- signal: elapsedTime, 16156.021-16156.021001 s, 1 values -->
![elapsedTime](signal-582-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 16156.021-16156.021001 s.
```

<!-- signal: id, 16156.021-16156.021001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 16156.021-16156.021001 s.
```

<!-- signal: pid, 16156.021-16156.021001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 16156.021-16156.021001 s.
```

<!-- signal: serviceName, 16156.021-16156.021001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 16156.021-16156.021001 s.
```

<!-- signal: success, 16156.021-16156.021001 s, 1 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 16156.021-16156.021001 s.
```

<!-- signal: traceId, 16156.021-16156.021001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 16156.021-16156.021001 s.
```

```text
        Source: part 00062
```

<!-- signal: callType, 16156.021-16165.260001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 16156.021-16165.260001 s.
```

<!-- signal: cmdb_id, 16156.021-16165.260001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 16156.021-16165.260001 s.
```

<!-- signal: dsName, 16156.021-16165.260001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 16156.021-16165.260001 s.
```

<!-- signal: elapsedTime, 16156.021-16165.260001 s, 7634 values -->
![elapsedTime](signal-591-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 16156.021-16165.260001 s.
```

<!-- signal: id, 16156.021-16165.260001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 16156.021-16165.260001 s.
```

<!-- signal: pid, 16156.021-16165.260001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 16156.021-16165.260001 s.
```

<!-- signal: serviceName, 16156.021-16165.260001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 16156.021-16165.260001 s.
```

<!-- signal: success, 16156.021-16165.260001 s, 7634 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 16156.021-16165.260001 s.
```

<!-- signal: traceId, 16156.021-16165.260001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 16156.021-16165.260001 s.
```

```text
        Source: part 00063
```

<!-- signal: callType, 16165.261-16698.675001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 16165.261-16698.675001 s.
```

<!-- signal: cmdb_id, 16165.261-16698.675001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 16165.261-16698.675001 s.
```

<!-- signal: dsName, 16165.261-16698.675001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 16165.261-16698.675001 s.
```

<!-- signal: elapsedTime, 16165.261-16698.675001 s, 254510 values -->
![elapsedTime](signal-600-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 16165.261-16698.675001 s.
```

<!-- signal: id, 16165.261-16698.675001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 16165.261-16698.675001 s.
```

<!-- signal: pid, 16165.261-16698.675001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 16165.261-16698.675001 s.
```

<!-- signal: serviceName, 16165.261-16698.675001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 16165.261-16698.675001 s.
```

<!-- signal: success, 16165.261-16698.675001 s, 254510 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 16165.261-16698.675001 s.
```

<!-- signal: traceId, 16165.261-16698.675001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 16165.261-16698.675001 s.
```

```text
        Source: part 00064
```

<!-- signal: callType, 16698.675-16698.675001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 16698.675-16698.675001 s.
```

<!-- signal: cmdb_id, 16698.675-16698.675001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 16698.675-16698.675001 s.
```

<!-- signal: dsName, 16698.675-16698.675001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 16698.675-16698.675001 s.
```

<!-- signal: elapsedTime, 16698.675-16698.675001 s, 1 values -->
![elapsedTime](signal-609-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 16698.675-16698.675001 s.
```

<!-- signal: id, 16698.675-16698.675001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 16698.675-16698.675001 s.
```

<!-- signal: pid, 16698.675-16698.675001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 16698.675-16698.675001 s.
```

<!-- signal: serviceName, 16698.675-16698.675001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 16698.675-16698.675001 s.
```

<!-- signal: success, 16698.675-16698.675001 s, 1 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 16698.675-16698.675001 s.
```

<!-- signal: traceId, 16698.675-16698.675001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 16698.675-16698.675001 s.
```

```text
        Source: part 00065
```

<!-- signal: callType, 16698.676-16709.973001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 16698.676-16709.973001 s.
```

<!-- signal: cmdb_id, 16698.676-16709.973001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 16698.676-16709.973001 s.
```

<!-- signal: dsName, 16698.676-16709.973001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 16698.676-16709.973001 s.
```

<!-- signal: elapsedTime, 16698.676-16709.973001 s, 7633 values -->
![elapsedTime](signal-618-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 16698.676-16709.973001 s.
```

<!-- signal: id, 16698.676-16709.973001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 16698.676-16709.973001 s.
```

<!-- signal: pid, 16698.676-16709.973001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 16698.676-16709.973001 s.
```

<!-- signal: serviceName, 16698.676-16709.973001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 16698.676-16709.973001 s.
```

<!-- signal: success, 16698.676-16709.973001 s, 7633 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 16698.676-16709.973001 s.
```

<!-- signal: traceId, 16698.676-16709.973001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 16698.676-16709.973001 s.
```

```text
        Source: part 00066
```

<!-- signal: callType, 16709.973-17251.343001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 16709.973-17251.343001 s.
```

<!-- signal: cmdb_id, 16709.973-17251.343001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 16709.973-17251.343001 s.
```

<!-- signal: dsName, 16709.973-17251.343001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 16709.973-17251.343001 s.
```

<!-- signal: elapsedTime, 16709.973-17251.343001 s, 254509 values -->
![elapsedTime](signal-627-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 16709.973-17251.343001 s.
```

<!-- signal: id, 16709.973-17251.343001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 16709.973-17251.343001 s.
```

<!-- signal: pid, 16709.973-17251.343001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 16709.973-17251.343001 s.
```

<!-- signal: serviceName, 16709.973-17251.343001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 16709.973-17251.343001 s.
```

<!-- signal: success, 16709.973-17251.343001 s, 254509 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 16709.973-17251.343001 s.
```

<!-- signal: traceId, 16709.973-17251.343001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 16709.973-17251.343001 s.
```

```text
        Source: part 00067
```

<!-- signal: callType, 17251.345-17265.894001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 17251.345-17265.894001 s.
```

<!-- signal: cmdb_id, 17251.345-17265.894001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 17251.345-17265.894001 s.
```

<!-- signal: dsName, 17251.345-17265.894001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 17251.345-17265.894001 s.
```

<!-- signal: elapsedTime, 17251.345-17265.894001 s, 7635 values -->
![elapsedTime](signal-636-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 17251.345-17265.894001 s.
```

<!-- signal: id, 17251.345-17265.894001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 17251.345-17265.894001 s.
```

<!-- signal: pid, 17251.345-17265.894001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 17251.345-17265.894001 s.
```

<!-- signal: serviceName, 17251.345-17265.894001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 17251.345-17265.894001 s.
```

<!-- signal: success, 17251.345-17265.894001 s, 7635 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 17251.345-17265.894001 s.
```

<!-- signal: traceId, 17251.345-17265.894001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 17251.345-17265.894001 s.
```

```text
        Source: part 00068
```

<!-- signal: callType, 17265.895-17778.668001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 17265.895-17778.668001 s.
```

<!-- signal: cmdb_id, 17265.895-17778.668001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 17265.895-17778.668001 s.
```

<!-- signal: dsName, 17265.895-17778.668001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 17265.895-17778.668001 s.
```

<!-- signal: elapsedTime, 17265.895-17778.668001 s, 254509 values -->
![elapsedTime](signal-645-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 17265.895-17778.668001 s.
```

<!-- signal: id, 17265.895-17778.668001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 17265.895-17778.668001 s.
```

<!-- signal: pid, 17265.895-17778.668001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 17265.895-17778.668001 s.
```

<!-- signal: serviceName, 17265.895-17778.668001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 17265.895-17778.668001 s.
```

<!-- signal: success, 17265.895-17778.668001 s, 254509 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 17265.895-17778.668001 s.
```

<!-- signal: traceId, 17265.895-17778.668001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 17265.895-17778.668001 s.
```

```text
        Source: part 00069
```

<!-- signal: callType, 17778.668-17778.668001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 17778.668-17778.668001 s.
```

<!-- signal: cmdb_id, 17778.668-17778.668001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 17778.668-17778.668001 s.
```

<!-- signal: dsName, 17778.668-17778.668001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 17778.668-17778.668001 s.
```

<!-- signal: elapsedTime, 17778.668-17778.668001 s, 1 values -->
![elapsedTime](signal-654-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 17778.668-17778.668001 s.
```

<!-- signal: id, 17778.668-17778.668001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 17778.668-17778.668001 s.
```

<!-- signal: pid, 17778.668-17778.668001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 17778.668-17778.668001 s.
```

<!-- signal: serviceName, 17778.668-17778.668001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 17778.668-17778.668001 s.
```

<!-- signal: success, 17778.668-17778.668001 s, 1 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 17778.668-17778.668001 s.
```

<!-- signal: traceId, 17778.668-17778.668001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 17778.668-17778.668001 s.
```

```text
        Source: part 00070
```

<!-- signal: callType, 17778.669-17789.889001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 17778.669-17789.889001 s.
```

<!-- signal: cmdb_id, 17778.669-17789.889001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 17778.669-17789.889001 s.
```

<!-- signal: dsName, 17778.669-17789.889001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 17778.669-17789.889001 s.
```

<!-- signal: elapsedTime, 17778.669-17789.889001 s, 7634 values -->
![elapsedTime](signal-663-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 17778.669-17789.889001 s.
```

<!-- signal: id, 17778.669-17789.889001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 17778.669-17789.889001 s.
```

<!-- signal: pid, 17778.669-17789.889001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 17778.669-17789.889001 s.
```

<!-- signal: serviceName, 17778.669-17789.889001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 17778.669-17789.889001 s.
```

<!-- signal: success, 17778.669-17789.889001 s, 7634 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 17778.669-17789.889001 s.
```

<!-- signal: traceId, 17778.669-17789.889001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 17778.669-17789.889001 s.
```

```text
        Source: part 00071
```

<!-- signal: callType, 17789.89-18211.509001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 17789.89-18211.509001 s.
```

<!-- signal: cmdb_id, 17789.89-18211.509001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 17789.89-18211.509001 s.
```

<!-- signal: dsName, 17789.89-18211.509001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 17789.89-18211.509001 s.
```

<!-- signal: elapsedTime, 17789.89-18211.509001 s, 254512 values -->
![elapsedTime](signal-672-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 17789.89-18211.509001 s.
```

<!-- signal: id, 17789.89-18211.509001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 17789.89-18211.509001 s.
```

<!-- signal: pid, 17789.89-18211.509001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 17789.89-18211.509001 s.
```

<!-- signal: serviceName, 17789.89-18211.509001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 17789.89-18211.509001 s.
```

<!-- signal: success, 17789.89-18211.509001 s, 254512 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 17789.89-18211.509001 s.
```

<!-- signal: traceId, 17789.89-18211.509001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 17789.89-18211.509001 s.
```

```text
        Source: part 00072
```

<!-- signal: callType, 18211.509-18211.509001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 18211.509-18211.509001 s.
```

<!-- signal: cmdb_id, 18211.509-18211.509001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 18211.509-18211.509001 s.
```

<!-- signal: dsName, 18211.509-18211.509001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 18211.509-18211.509001 s.
```

<!-- signal: elapsedTime, 18211.509-18211.509001 s, 1 values -->
![elapsedTime](signal-681-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 18211.509-18211.509001 s.
```

<!-- signal: id, 18211.509-18211.509001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 18211.509-18211.509001 s.
```

<!-- signal: pid, 18211.509-18211.509001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 18211.509-18211.509001 s.
```

<!-- signal: serviceName, 18211.509-18211.509001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 18211.509-18211.509001 s.
```

<!-- signal: success, 18211.509-18211.509001 s, 1 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 18211.509-18211.509001 s.
```

<!-- signal: traceId, 18211.509-18211.509001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 18211.509-18211.509001 s.
```

```text
        Source: part 00073
```

<!-- signal: callType, 18211.51-18250.268001 s, 7631 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 18211.51-18250.268001 s.
```

<!-- signal: cmdb_id, 18211.51-18250.268001 s, 7631 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 18211.51-18250.268001 s.
```

<!-- signal: dsName, 18211.51-18250.268001 s, 7631 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 18211.51-18250.268001 s.
```

<!-- signal: elapsedTime, 18211.51-18250.268001 s, 7631 values -->
![elapsedTime](signal-690-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 18211.51-18250.268001 s.
```

<!-- signal: id, 18211.51-18250.268001 s, 7631 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 18211.51-18250.268001 s.
```

<!-- signal: pid, 18211.51-18250.268001 s, 7631 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 18211.51-18250.268001 s.
```

<!-- signal: serviceName, 18211.51-18250.268001 s, 7631 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 18211.51-18250.268001 s.
```

<!-- signal: success, 18211.51-18250.268001 s, 7631 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 18211.51-18250.268001 s.
```

<!-- signal: traceId, 18211.51-18250.268001 s, 7631 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 18211.51-18250.268001 s.
```

```text
        Source: part 00074
```

<!-- signal: callType, 18250.27-18697.746001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 18250.27-18697.746001 s.
```

<!-- signal: cmdb_id, 18250.27-18697.746001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 18250.27-18697.746001 s.
```

<!-- signal: dsName, 18250.27-18697.746001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 18250.27-18697.746001 s.
```

<!-- signal: elapsedTime, 18250.27-18697.746001 s, 254510 values -->
![elapsedTime](signal-699-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 18250.27-18697.746001 s.
```

<!-- signal: id, 18250.27-18697.746001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 18250.27-18697.746001 s.
```

<!-- signal: pid, 18250.27-18697.746001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 18250.27-18697.746001 s.
```

<!-- signal: serviceName, 18250.27-18697.746001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 18250.27-18697.746001 s.
```

<!-- signal: success, 18250.27-18697.746001 s, 254510 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 18250.27-18697.746001 s.
```

<!-- signal: traceId, 18250.27-18697.746001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 18250.27-18697.746001 s.
```

```text
        Source: part 00075
```

<!-- signal: callType, 18697.746-18730.449001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 18697.746-18730.449001 s.
```

<!-- signal: cmdb_id, 18697.746-18730.449001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 18697.746-18730.449001 s.
```

<!-- signal: dsName, 18697.746-18730.449001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 18697.746-18730.449001 s.
```

<!-- signal: elapsedTime, 18697.746-18730.449001 s, 7634 values -->
![elapsedTime](signal-708-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 18697.746-18730.449001 s.
```

<!-- signal: id, 18697.746-18730.449001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 18697.746-18730.449001 s.
```

<!-- signal: pid, 18697.746-18730.449001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 18697.746-18730.449001 s.
```

<!-- signal: serviceName, 18697.746-18730.449001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 18697.746-18730.449001 s.
```

<!-- signal: success, 18697.746-18730.449001 s, 7634 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 18697.746-18730.449001 s.
```

<!-- signal: traceId, 18697.746-18730.449001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 18697.746-18730.449001 s.
```

```text
        Source: part 00076
```

<!-- signal: callType, 18730.449-19174.040001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 18730.449-19174.040001 s.
```

<!-- signal: cmdb_id, 18730.449-19174.040001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 18730.449-19174.040001 s.
```

<!-- signal: dsName, 18730.449-19174.040001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 18730.449-19174.040001 s.
```

<!-- signal: elapsedTime, 18730.449-19174.040001 s, 254511 values -->
![elapsedTime](signal-717-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 18730.449-19174.040001 s.
```

<!-- signal: id, 18730.449-19174.040001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 18730.449-19174.040001 s.
```

<!-- signal: pid, 18730.449-19174.040001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 18730.449-19174.040001 s.
```

<!-- signal: serviceName, 18730.449-19174.040001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 18730.449-19174.040001 s.
```

<!-- signal: success, 18730.449-19174.040001 s, 254511 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 18730.449-19174.040001 s.
```

<!-- signal: traceId, 18730.449-19174.040001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 18730.449-19174.040001 s.
```

```text
        Source: part 00077
```

<!-- signal: callType, 19174.04-19174.040001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 19174.04-19174.040001 s.
```

<!-- signal: cmdb_id, 19174.04-19174.040001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 19174.04-19174.040001 s.
```

<!-- signal: dsName, 19174.04-19174.040001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 19174.04-19174.040001 s.
```

<!-- signal: elapsedTime, 19174.04-19174.040001 s, 1 values -->
![elapsedTime](signal-726-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 19174.04-19174.040001 s.
```

<!-- signal: id, 19174.04-19174.040001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 19174.04-19174.040001 s.
```

<!-- signal: pid, 19174.04-19174.040001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 19174.04-19174.040001 s.
```

<!-- signal: serviceName, 19174.04-19174.040001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 19174.04-19174.040001 s.
```

<!-- signal: success, 19174.04-19174.040001 s, 1 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 19174.04-19174.040001 s.
```

<!-- signal: traceId, 19174.04-19174.040001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 19174.04-19174.040001 s.
```

```text
        Source: part 00078
```

<!-- signal: callType, 19174.041-19208.221001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 19174.041-19208.221001 s.
```

<!-- signal: cmdb_id, 19174.041-19208.221001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 19174.041-19208.221001 s.
```

<!-- signal: dsName, 19174.041-19208.221001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 19174.041-19208.221001 s.
```

<!-- signal: elapsedTime, 19174.041-19208.221001 s, 7632 values -->
![elapsedTime](signal-735-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 19174.041-19208.221001 s.
```

<!-- signal: id, 19174.041-19208.221001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 19174.041-19208.221001 s.
```

<!-- signal: pid, 19174.041-19208.221001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 19174.041-19208.221001 s.
```

<!-- signal: serviceName, 19174.041-19208.221001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 19174.041-19208.221001 s.
```

<!-- signal: success, 19174.041-19208.221001 s, 7632 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 19174.041-19208.221001 s.
```

<!-- signal: traceId, 19174.041-19208.221001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 19174.041-19208.221001 s.
```

```text
        Source: part 00079
```

<!-- signal: callType, 19208.222-19640.096001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 19208.222-19640.096001 s.
```

<!-- signal: cmdb_id, 19208.222-19640.096001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 19208.222-19640.096001 s.
```

<!-- signal: dsName, 19208.222-19640.096001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 19208.222-19640.096001 s.
```

<!-- signal: elapsedTime, 19208.222-19640.096001 s, 254509 values -->
![elapsedTime](signal-744-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 19208.222-19640.096001 s.
```

<!-- signal: id, 19208.222-19640.096001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 19208.222-19640.096001 s.
```

<!-- signal: pid, 19208.222-19640.096001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 19208.222-19640.096001 s.
```

<!-- signal: serviceName, 19208.222-19640.096001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 19208.222-19640.096001 s.
```

<!-- signal: success, 19208.222-19640.096001 s, 254509 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 19208.222-19640.096001 s.
```

<!-- signal: traceId, 19208.222-19640.096001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 19208.222-19640.096001 s.
```

```text
        Source: part 00080
```

<!-- signal: callType, 19640.096-19640.096001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 19640.096-19640.096001 s.
```

<!-- signal: cmdb_id, 19640.096-19640.096001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 19640.096-19640.096001 s.
```

<!-- signal: dsName, 19640.096-19640.096001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 19640.096-19640.096001 s.
```

<!-- signal: elapsedTime, 19640.096-19640.096001 s, 1 values -->
![elapsedTime](signal-753-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 19640.096-19640.096001 s.
```

<!-- signal: id, 19640.096-19640.096001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 19640.096-19640.096001 s.
```

<!-- signal: pid, 19640.096-19640.096001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 19640.096-19640.096001 s.
```

<!-- signal: serviceName, 19640.096-19640.096001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 19640.096-19640.096001 s.
```

<!-- signal: success, 19640.096-19640.096001 s, 1 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 19640.096-19640.096001 s.
```

<!-- signal: traceId, 19640.096-19640.096001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 19640.096-19640.096001 s.
```

```text
        Source: part 00081
```

<!-- signal: callType, 19640.096-19651.047001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 19640.096-19651.047001 s.
```

<!-- signal: cmdb_id, 19640.096-19651.047001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 19640.096-19651.047001 s.
```

<!-- signal: dsName, 19640.096-19651.047001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 19640.096-19651.047001 s.
```

<!-- signal: elapsedTime, 19640.096-19651.047001 s, 7634 values -->
![elapsedTime](signal-762-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 19640.096-19651.047001 s.
```

<!-- signal: id, 19640.096-19651.047001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 19640.096-19651.047001 s.
```

<!-- signal: pid, 19640.096-19651.047001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 19640.096-19651.047001 s.
```

<!-- signal: serviceName, 19640.096-19651.047001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 19640.096-19651.047001 s.
```

<!-- signal: success, 19640.096-19651.047001 s, 7634 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 19640.096-19651.047001 s.
```

<!-- signal: traceId, 19640.096-19651.047001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 19640.096-19651.047001 s.
```

```text
        Source: part 00082
```

<!-- signal: callType, 19651.048-20120.702001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 19651.048-20120.702001 s.
```

<!-- signal: cmdb_id, 19651.048-20120.702001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 19651.048-20120.702001 s.
```

<!-- signal: dsName, 19651.048-20120.702001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 19651.048-20120.702001 s.
```

<!-- signal: elapsedTime, 19651.048-20120.702001 s, 254511 values -->
![elapsedTime](signal-771-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 19651.048-20120.702001 s.
```

<!-- signal: id, 19651.048-20120.702001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 19651.048-20120.702001 s.
```

<!-- signal: pid, 19651.048-20120.702001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 19651.048-20120.702001 s.
```

<!-- signal: serviceName, 19651.048-20120.702001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 19651.048-20120.702001 s.
```

<!-- signal: success, 19651.048-20120.702001 s, 254511 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 19651.048-20120.702001 s.
```

<!-- signal: traceId, 19651.048-20120.702001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 19651.048-20120.702001 s.
```

```text
        Source: part 00083
```

<!-- signal: callType, 20120.702-20120.702001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 20120.702-20120.702001 s.
```

<!-- signal: cmdb_id, 20120.702-20120.702001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 20120.702-20120.702001 s.
```

<!-- signal: dsName, 20120.702-20120.702001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 20120.702-20120.702001 s.
```

<!-- signal: elapsedTime, 20120.702-20120.702001 s, 1 values -->
![elapsedTime](signal-780-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 20120.702-20120.702001 s.
```

<!-- signal: id, 20120.702-20120.702001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 20120.702-20120.702001 s.
```

<!-- signal: pid, 20120.702-20120.702001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 20120.702-20120.702001 s.
```

<!-- signal: serviceName, 20120.702-20120.702001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 20120.702-20120.702001 s.
```

<!-- signal: success, 20120.702-20120.702001 s, 1 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 20120.702-20120.702001 s.
```

<!-- signal: traceId, 20120.702-20120.702001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 20120.702-20120.702001 s.
```

```text
        Source: part 00084
```

<!-- signal: callType, 20120.702-20132.513001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 20120.702-20132.513001 s.
```

<!-- signal: cmdb_id, 20120.702-20132.513001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 20120.702-20132.513001 s.
```

<!-- signal: dsName, 20120.702-20132.513001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 20120.702-20132.513001 s.
```

<!-- signal: elapsedTime, 20120.702-20132.513001 s, 7632 values -->
![elapsedTime](signal-789-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 20120.702-20132.513001 s.
```

<!-- signal: id, 20120.702-20132.513001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 20120.702-20132.513001 s.
```

<!-- signal: pid, 20120.702-20132.513001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 20120.702-20132.513001 s.
```

<!-- signal: serviceName, 20120.702-20132.513001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 20120.702-20132.513001 s.
```

<!-- signal: success, 20120.702-20132.513001 s, 7632 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 20120.702-20132.513001 s.
```

<!-- signal: traceId, 20120.702-20132.513001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 20120.702-20132.513001 s.
```

```text
        Source: part 00085
```

<!-- signal: callType, 20132.514-20770.820001 s, 255050 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 20132.514-20770.820001 s.
```

<!-- signal: cmdb_id, 20132.514-20770.820001 s, 255050 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 20132.514-20770.820001 s.
```

<!-- signal: dsName, 20132.514-20770.820001 s, 255050 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 20132.514-20770.820001 s.
```

<!-- signal: elapsedTime, 20132.514-20770.820001 s, 255050 values -->
![elapsedTime](signal-798-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 20132.514-20770.820001 s.
```

<!-- signal: id, 20132.514-20770.820001 s, 255050 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 20132.514-20770.820001 s.
```

<!-- signal: pid, 20132.514-20770.820001 s, 255050 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 20132.514-20770.820001 s.
```

<!-- signal: serviceName, 20132.514-20770.820001 s, 255050 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 20132.514-20770.820001 s.
```

<!-- signal: success, 20132.514-20770.820001 s, 255050 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 20132.514-20770.820001 s.
```

<!-- signal: traceId, 20132.514-20770.820001 s, 255050 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 20132.514-20770.820001 s.
```

```text
        Source: part 00086
```

<!-- signal: callType, 20770.823-20770.844001 s, 19 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 20770.823-20770.844001 s.
```

<!-- signal: cmdb_id, 20770.823-20770.844001 s, 19 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 20770.823-20770.844001 s.
```

<!-- signal: dsName, 20770.823-20770.844001 s, 19 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 20770.823-20770.844001 s.
```

<!-- signal: elapsedTime, 20770.823-20770.844001 s, 19 values -->
![elapsedTime](signal-807-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 20770.823-20770.844001 s.
```

<!-- signal: id, 20770.823-20770.844001 s, 19 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 20770.823-20770.844001 s.
```

<!-- signal: pid, 20770.823-20770.844001 s, 19 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 20770.823-20770.844001 s.
```

<!-- signal: serviceName, 20770.823-20770.844001 s, 19 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 20770.823-20770.844001 s.
```

<!-- signal: success, 20770.823-20770.844001 s, 19 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 20770.823-20770.844001 s.
```

<!-- signal: traceId, 20770.823-20770.844001 s, 19 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 20770.823-20770.844001 s.
```

```text
        Source: part 00087
```

<!-- signal: callType, 20770.844-20783.020001 s, 7075 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 20770.844-20783.020001 s.
```

<!-- signal: cmdb_id, 20770.844-20783.020001 s, 7075 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 20770.844-20783.020001 s.
```

<!-- signal: dsName, 20770.844-20783.020001 s, 7075 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 20770.844-20783.020001 s.
```

<!-- signal: elapsedTime, 20770.844-20783.020001 s, 7075 values -->
![elapsedTime](signal-816-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 20770.844-20783.020001 s.
```

<!-- signal: id, 20770.844-20783.020001 s, 7075 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 20770.844-20783.020001 s.
```

<!-- signal: pid, 20770.844-20783.020001 s, 7075 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 20770.844-20783.020001 s.
```

<!-- signal: serviceName, 20770.844-20783.020001 s, 7075 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 20770.844-20783.020001 s.
```

<!-- signal: success, 20770.844-20783.020001 s, 7075 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 20770.844-20783.020001 s.
```

<!-- signal: traceId, 20770.844-20783.020001 s, 7075 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 20770.844-20783.020001 s.
```

```text
        Source: part 00088
```

<!-- signal: callType, 20783.021-21581.859001 s, 227725 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 20783.021-21581.859001 s.
```

<!-- signal: cmdb_id, 20783.021-21581.859001 s, 227725 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 20783.021-21581.859001 s.
```

<!-- signal: dsName, 20783.021-21581.859001 s, 227725 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 20783.021-21581.859001 s.
```

<!-- signal: elapsedTime, 20783.021-21581.859001 s, 227725 values -->
![elapsedTime](signal-825-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 20783.021-21581.859001 s.
```

<!-- signal: id, 20783.021-21581.859001 s, 227725 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 20783.021-21581.859001 s.
```

<!-- signal: pid, 20783.021-21581.859001 s, 227725 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 20783.021-21581.859001 s.
```

<!-- signal: serviceName, 20783.021-21581.859001 s, 227725 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 20783.021-21581.859001 s.
```

<!-- signal: success, 20783.021-21581.859001 s, 227725 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 20783.021-21581.859001 s.
```

<!-- signal: traceId, 20783.021-21581.859001 s, 227725 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 20783.021-21581.859001 s.
```

```text
During the specified time range of May 24, 2020, from 01:30 to 02:00, the system experienced a failure. The exact time of the root cause occurrence, the affected component, and the underlying reason for this failure are currently unknown. You are tasked with identifying the root cause occurrence datetime, the root cause component, and the root cause reason.
```

## Target

```text
{"1":{"root cause component":"db_007","root cause occurrence datetime":"2020-05-24 01:47:00","root cause reason":"db close"}}
```
