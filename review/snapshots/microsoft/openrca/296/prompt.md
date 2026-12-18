# microsoft/openrca@1.0.0 · Task 296 · AnswerTask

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
  incident_window (Thirty-minute incident interval stated in the source question.) (1800-3600 s)
  Source: metrics
    Source: metric_app.csv
      Source: serviceName=osb_001
        Source: part 00000
```

<!-- signal: avg_time, 0-21540.000001 s, 383 values -->
![avg_time](signal-1-avg_time.svg)

```text
          Channel avg_time: OpenRCA metric_app avg_time, 0-21540.000001 s.
```

<!-- signal: num, 0-21540.000001 s, 383 values -->
![num](signal-2-num.svg)

```text
          Channel num: OpenRCA metric_app num, 0-21540.000001 s.
```

<!-- signal: succee_num, 0-21540.000001 s, 383 values -->
![succee_num](signal-3-succee_num.svg)

```text
          Channel succee_num: OpenRCA metric_app succee_num, 0-21540.000001 s.
```

<!-- signal: succee_rate, 0-21540.000001 s, 383 values -->
![succee_rate](signal-4-succee_rate.svg)

```text
          Channel succee_rate: OpenRCA metric_app succee_rate, 0-21540.000001 s.
```

```text
    Source: metric_container.csv
      Source: all rows
        Source: part 00000
```

<!-- signal: bomc_id, 3-21584.000001 s, 23495 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel bomc_id: OpenRCA metric_container bomc_id, 3-21584.000001 s.
```

<!-- signal: cmdb_id, 3-21584.000001 s, 23495 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 3-21584.000001 s.
```

<!-- signal: itemid, 3-21584.000001 s, 23495 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel itemid: OpenRCA metric_container itemid, 3-21584.000001 s.
```

<!-- signal: name, 3-21584.000001 s, 23495 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel name: OpenRCA metric_container name, 3-21584.000001 s.
```

<!-- signal: value, 3-21584.000001 s, 23495 values -->
![value](signal-9-value.svg)

```text
          Channel value: OpenRCA metric_container value, 3-21584.000001 s.
```

```text
    Source: metric_middleware.csv
      Source: all rows
        Source: part 00000
```

<!-- signal: bomc_id, 1-21599.000001 s, 95038 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel bomc_id: OpenRCA metric_middleware bomc_id, 1-21599.000001 s.
```

<!-- signal: cmdb_id, 1-21599.000001 s, 95038 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_middleware cmdb_id, 1-21599.000001 s.
```

<!-- signal: itemid, 1-21599.000001 s, 95038 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel itemid: OpenRCA metric_middleware itemid, 1-21599.000001 s.
```

<!-- signal: name, 1-21599.000001 s, 95038 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel name: OpenRCA metric_middleware name, 1-21599.000001 s.
```

<!-- signal: value, 1-21599.000001 s, 95038 values -->
![value](signal-14-value.svg)

```text
          Channel value: OpenRCA metric_middleware value, 1-21599.000001 s.
```

```text
    Source: metric_node.csv
      Source: all rows
        Source: part 00000
```

<!-- signal: bomc_id, 0-18773.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel bomc_id: OpenRCA metric_node bomc_id, 0-18773.000001 s.
```

<!-- signal: cmdb_id, 0-18773.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_node cmdb_id, 0-18773.000001 s.
```

<!-- signal: itemid, 0-18773.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel itemid: OpenRCA metric_node itemid, 0-18773.000001 s.
```

<!-- signal: name, 0-18773.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel name: OpenRCA metric_node name, 0-18773.000001 s.
```

<!-- signal: value, 0-18773.000001 s, 262144 values -->
![value](signal-19-value.svg)

```text
          Channel value: OpenRCA metric_node value, 0-18773.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: bomc_id, 18773-21599.000001 s, 39473 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel bomc_id: OpenRCA metric_node bomc_id, 18773-21599.000001 s.
```

<!-- signal: cmdb_id, 18773-21599.000001 s, 39473 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_node cmdb_id, 18773-21599.000001 s.
```

<!-- signal: itemid, 18773-21599.000001 s, 39473 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel itemid: OpenRCA metric_node itemid, 18773-21599.000001 s.
```

<!-- signal: name, 18773-21599.000001 s, 39473 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel name: OpenRCA metric_node name, 18773-21599.000001 s.
```

<!-- signal: value, 18773-21599.000001 s, 39473 values -->
![value](signal-24-value.svg)

```text
          Channel value: OpenRCA metric_node value, 18773-21599.000001 s.
```

```text
    Source: metric_service.csv
      Source: all rows
        Source: part 00000
```

<!-- signal: bomc_id, 0-21599.000001 s, 171875 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel bomc_id: OpenRCA metric_service bomc_id, 0-21599.000001 s.
```

<!-- signal: cmdb_id, 0-21599.000001 s, 171875 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_service cmdb_id, 0-21599.000001 s.
```

<!-- signal: itemid, 0-21599.000001 s, 171875 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel itemid: OpenRCA metric_service itemid, 0-21599.000001 s.
```

<!-- signal: name, 0-21599.000001 s, 171875 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel name: OpenRCA metric_service name, 0-21599.000001 s.
```

<!-- signal: value, 0-21599.000001 s, 171875 values -->
![value](signal-29-value.svg)

```text
          Channel value: OpenRCA metric_service value, 0-21599.000001 s.
```

```text
  Source: traces
    Source: trace_span.csv
      Source: all rows
        Source: part 00000
```

<!-- signal: callType, 0.024-865.890001 s, 254516 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 0.024-865.890001 s.
```

<!-- signal: cmdb_id, 0.024-865.890001 s, 254516 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 0.024-865.890001 s.
```

<!-- signal: dsName, 0.024-865.890001 s, 254516 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 0.024-865.890001 s.
```

<!-- signal: elapsedTime, 0.024-865.890001 s, 254516 values -->
![elapsedTime](signal-33-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 0.024-865.890001 s.
```

<!-- signal: id, 0.024-865.890001 s, 254516 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 0.024-865.890001 s.
```

<!-- signal: pid, 0.024-865.890001 s, 254516 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 0.024-865.890001 s.
```

<!-- signal: serviceName, 0.024-865.890001 s, 254516 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 0.024-865.890001 s.
```

<!-- signal: success, 0.024-865.890001 s, 254516 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 0.024-865.890001 s.
```

<!-- signal: traceId, 0.024-865.890001 s, 254516 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 0.024-865.890001 s.
```

```text
        Source: part 00001
```

<!-- signal: callType, 865.893-905.762001 s, 7628 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 865.893-905.762001 s.
```

<!-- signal: cmdb_id, 865.893-905.762001 s, 7628 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 865.893-905.762001 s.
```

<!-- signal: dsName, 865.893-905.762001 s, 7628 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 865.893-905.762001 s.
```

<!-- signal: elapsedTime, 865.893-905.762001 s, 7628 values -->
![elapsedTime](signal-42-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 865.893-905.762001 s.
```

<!-- signal: id, 865.893-905.762001 s, 7628 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 865.893-905.762001 s.
```

<!-- signal: pid, 865.893-905.762001 s, 7628 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 865.893-905.762001 s.
```

<!-- signal: serviceName, 865.893-905.762001 s, 7628 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 865.893-905.762001 s.
```

<!-- signal: success, 865.893-905.762001 s, 7628 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 865.893-905.762001 s.
```

<!-- signal: traceId, 865.893-905.762001 s, 7628 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 865.893-905.762001 s.
```

```text
        Source: part 00002
```

<!-- signal: callType, 905.762-1468.507001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 905.762-1468.507001 s.
```

<!-- signal: cmdb_id, 905.762-1468.507001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 905.762-1468.507001 s.
```

<!-- signal: dsName, 905.762-1468.507001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 905.762-1468.507001 s.
```

<!-- signal: elapsedTime, 905.762-1468.507001 s, 254510 values -->
![elapsedTime](signal-51-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 905.762-1468.507001 s.
```

<!-- signal: id, 905.762-1468.507001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 905.762-1468.507001 s.
```

<!-- signal: pid, 905.762-1468.507001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 905.762-1468.507001 s.
```

<!-- signal: serviceName, 905.762-1468.507001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 905.762-1468.507001 s.
```

<!-- signal: success, 905.762-1468.507001 s, 254510 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 905.762-1468.507001 s.
```

<!-- signal: traceId, 905.762-1468.507001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 905.762-1468.507001 s.
```

```text
        Source: part 00003
```

<!-- signal: callType, 1468.509-1505.552001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 1468.509-1505.552001 s.
```

<!-- signal: cmdb_id, 1468.509-1505.552001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 1468.509-1505.552001 s.
```

<!-- signal: dsName, 1468.509-1505.552001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 1468.509-1505.552001 s.
```

<!-- signal: elapsedTime, 1468.509-1505.552001 s, 7634 values -->
![elapsedTime](signal-60-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 1468.509-1505.552001 s.
```

<!-- signal: id, 1468.509-1505.552001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 1468.509-1505.552001 s.
```

<!-- signal: pid, 1468.509-1505.552001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 1468.509-1505.552001 s.
```

<!-- signal: serviceName, 1468.509-1505.552001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 1468.509-1505.552001 s.
```

<!-- signal: success, 1468.509-1505.552001 s, 7634 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 1468.509-1505.552001 s.
```

<!-- signal: traceId, 1468.509-1505.552001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 1468.509-1505.552001 s.
```

```text
        Source: part 00004
```

<!-- signal: callType, 1505.553-2051.960001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 1505.553-2051.960001 s.
```

<!-- signal: cmdb_id, 1505.553-2051.960001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 1505.553-2051.960001 s.
```

<!-- signal: dsName, 1505.553-2051.960001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 1505.553-2051.960001 s.
```

<!-- signal: elapsedTime, 1505.553-2051.960001 s, 254510 values -->
![elapsedTime](signal-69-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 1505.553-2051.960001 s.
```

<!-- signal: id, 1505.553-2051.960001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 1505.553-2051.960001 s.
```

<!-- signal: pid, 1505.553-2051.960001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 1505.553-2051.960001 s.
```

<!-- signal: serviceName, 1505.553-2051.960001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 1505.553-2051.960001 s.
```

<!-- signal: success, 1505.553-2051.960001 s, 254510 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 1505.553-2051.960001 s.
```

<!-- signal: traceId, 1505.553-2051.960001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 1505.553-2051.960001 s.
```

```text
        Source: part 00005
```

<!-- signal: callType, 2051.96-2051.960001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 2051.96-2051.960001 s.
```

<!-- signal: cmdb_id, 2051.96-2051.960001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 2051.96-2051.960001 s.
```

<!-- signal: dsName, 2051.96-2051.960001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 2051.96-2051.960001 s.
```

<!-- signal: elapsedTime, 2051.96-2051.960001 s, 1 values -->
![elapsedTime](signal-78-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 2051.96-2051.960001 s.
```

<!-- signal: id, 2051.96-2051.960001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 2051.96-2051.960001 s.
```

<!-- signal: pid, 2051.96-2051.960001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 2051.96-2051.960001 s.
```

<!-- signal: serviceName, 2051.96-2051.960001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 2051.96-2051.960001 s.
```

<!-- signal: success, 2051.96-2051.960001 s, 1 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 2051.96-2051.960001 s.
```

<!-- signal: traceId, 2051.96-2051.960001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 2051.96-2051.960001 s.
```

```text
        Source: part 00006
```

<!-- signal: callType, 2051.961-2062.294001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 2051.961-2062.294001 s.
```

<!-- signal: cmdb_id, 2051.961-2062.294001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 2051.961-2062.294001 s.
```

<!-- signal: dsName, 2051.961-2062.294001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 2051.961-2062.294001 s.
```

<!-- signal: elapsedTime, 2051.961-2062.294001 s, 7633 values -->
![elapsedTime](signal-87-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 2051.961-2062.294001 s.
```

<!-- signal: id, 2051.961-2062.294001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 2051.961-2062.294001 s.
```

<!-- signal: pid, 2051.961-2062.294001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 2051.961-2062.294001 s.
```

<!-- signal: serviceName, 2051.961-2062.294001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 2051.961-2062.294001 s.
```

<!-- signal: success, 2051.961-2062.294001 s, 7633 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 2051.961-2062.294001 s.
```

<!-- signal: traceId, 2051.961-2062.294001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 2051.961-2062.294001 s.
```

```text
        Source: part 00007
```

<!-- signal: callType, 2062.294-2833.408001 s, 254903 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 2062.294-2833.408001 s.
```

<!-- signal: cmdb_id, 2062.294-2833.408001 s, 254903 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 2062.294-2833.408001 s.
```

<!-- signal: dsName, 2062.294-2833.408001 s, 254903 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 2062.294-2833.408001 s.
```

<!-- signal: elapsedTime, 2062.294-2833.408001 s, 254903 values -->
![elapsedTime](signal-96-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 2062.294-2833.408001 s.
```

<!-- signal: id, 2062.294-2833.408001 s, 254903 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 2062.294-2833.408001 s.
```

<!-- signal: pid, 2062.294-2833.408001 s, 254903 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 2062.294-2833.408001 s.
```

<!-- signal: serviceName, 2062.294-2833.408001 s, 254903 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 2062.294-2833.408001 s.
```

<!-- signal: success, 2062.294-2833.408001 s, 254903 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 2062.294-2833.408001 s.
```

<!-- signal: traceId, 2062.294-2833.408001 s, 254903 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 2062.294-2833.408001 s.
```

```text
        Source: part 00008
```

<!-- signal: callType, 2833.408-2842.774001 s, 7241 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 2833.408-2842.774001 s.
```

<!-- signal: cmdb_id, 2833.408-2842.774001 s, 7241 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 2833.408-2842.774001 s.
```

<!-- signal: dsName, 2833.408-2842.774001 s, 7241 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 2833.408-2842.774001 s.
```

<!-- signal: elapsedTime, 2833.408-2842.774001 s, 7241 values -->
![elapsedTime](signal-105-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 2833.408-2842.774001 s.
```

<!-- signal: id, 2833.408-2842.774001 s, 7241 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 2833.408-2842.774001 s.
```

<!-- signal: pid, 2833.408-2842.774001 s, 7241 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 2833.408-2842.774001 s.
```

<!-- signal: serviceName, 2833.408-2842.774001 s, 7241 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 2833.408-2842.774001 s.
```

<!-- signal: success, 2833.408-2842.774001 s, 7241 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 2833.408-2842.774001 s.
```

<!-- signal: traceId, 2833.408-2842.774001 s, 7241 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 2833.408-2842.774001 s.
```

```text
        Source: part 00009
```

<!-- signal: callType, 2842.774-3329.137001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 2842.774-3329.137001 s.
```

<!-- signal: cmdb_id, 2842.774-3329.137001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 2842.774-3329.137001 s.
```

<!-- signal: dsName, 2842.774-3329.137001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 2842.774-3329.137001 s.
```

<!-- signal: elapsedTime, 2842.774-3329.137001 s, 254509 values -->
![elapsedTime](signal-114-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 2842.774-3329.137001 s.
```

<!-- signal: id, 2842.774-3329.137001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 2842.774-3329.137001 s.
```

<!-- signal: pid, 2842.774-3329.137001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 2842.774-3329.137001 s.
```

<!-- signal: serviceName, 2842.774-3329.137001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 2842.774-3329.137001 s.
```

<!-- signal: success, 2842.774-3329.137001 s, 254509 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 2842.774-3329.137001 s.
```

<!-- signal: traceId, 2842.774-3329.137001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 2842.774-3329.137001 s.
```

```text
        Source: part 00010
```

<!-- signal: callType, 3329.138-3336.981001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 3329.138-3336.981001 s.
```

<!-- signal: cmdb_id, 3329.138-3336.981001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 3329.138-3336.981001 s.
```

<!-- signal: dsName, 3329.138-3336.981001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 3329.138-3336.981001 s.
```

<!-- signal: elapsedTime, 3329.138-3336.981001 s, 7635 values -->
![elapsedTime](signal-123-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 3329.138-3336.981001 s.
```

<!-- signal: id, 3329.138-3336.981001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 3329.138-3336.981001 s.
```

<!-- signal: pid, 3329.138-3336.981001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 3329.138-3336.981001 s.
```

<!-- signal: serviceName, 3329.138-3336.981001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 3329.138-3336.981001 s.
```

<!-- signal: success, 3329.138-3336.981001 s, 7635 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 3329.138-3336.981001 s.
```

<!-- signal: traceId, 3329.138-3336.981001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 3329.138-3336.981001 s.
```

```text
        Source: part 00011
```

<!-- signal: callType, 3336.981-3811.310001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 3336.981-3811.310001 s.
```

<!-- signal: cmdb_id, 3336.981-3811.310001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 3336.981-3811.310001 s.
```

<!-- signal: dsName, 3336.981-3811.310001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 3336.981-3811.310001 s.
```

<!-- signal: elapsedTime, 3336.981-3811.310001 s, 254512 values -->
![elapsedTime](signal-132-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 3336.981-3811.310001 s.
```

<!-- signal: id, 3336.981-3811.310001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 3336.981-3811.310001 s.
```

<!-- signal: pid, 3336.981-3811.310001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 3336.981-3811.310001 s.
```

<!-- signal: serviceName, 3336.981-3811.310001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 3336.981-3811.310001 s.
```

<!-- signal: success, 3336.981-3811.310001 s, 254512 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 3336.981-3811.310001 s.
```

<!-- signal: traceId, 3336.981-3811.310001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 3336.981-3811.310001 s.
```

```text
        Source: part 00012
```

<!-- signal: callType, 3811.31-3840.325001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 3811.31-3840.325001 s.
```

<!-- signal: cmdb_id, 3811.31-3840.325001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 3811.31-3840.325001 s.
```

<!-- signal: dsName, 3811.31-3840.325001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 3811.31-3840.325001 s.
```

<!-- signal: elapsedTime, 3811.31-3840.325001 s, 7632 values -->
![elapsedTime](signal-141-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 3811.31-3840.325001 s.
```

<!-- signal: id, 3811.31-3840.325001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 3811.31-3840.325001 s.
```

<!-- signal: pid, 3811.31-3840.325001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 3811.31-3840.325001 s.
```

<!-- signal: serviceName, 3811.31-3840.325001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 3811.31-3840.325001 s.
```

<!-- signal: success, 3811.31-3840.325001 s, 7632 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 3811.31-3840.325001 s.
```

<!-- signal: traceId, 3811.31-3840.325001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 3811.31-3840.325001 s.
```

```text
        Source: part 00013
```

<!-- signal: callType, 3840.325-4285.721001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 3840.325-4285.721001 s.
```

<!-- signal: cmdb_id, 3840.325-4285.721001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 3840.325-4285.721001 s.
```

<!-- signal: dsName, 3840.325-4285.721001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 3840.325-4285.721001 s.
```

<!-- signal: elapsedTime, 3840.325-4285.721001 s, 254510 values -->
![elapsedTime](signal-150-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 3840.325-4285.721001 s.
```

<!-- signal: id, 3840.325-4285.721001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 3840.325-4285.721001 s.
```

<!-- signal: pid, 3840.325-4285.721001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 3840.325-4285.721001 s.
```

<!-- signal: serviceName, 3840.325-4285.721001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 3840.325-4285.721001 s.
```

<!-- signal: success, 3840.325-4285.721001 s, 254510 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 3840.325-4285.721001 s.
```

<!-- signal: traceId, 3840.325-4285.721001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 3840.325-4285.721001 s.
```

```text
        Source: part 00014
```

<!-- signal: callType, 4285.721-4285.721001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 4285.721-4285.721001 s.
```

<!-- signal: cmdb_id, 4285.721-4285.721001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 4285.721-4285.721001 s.
```

<!-- signal: dsName, 4285.721-4285.721001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 4285.721-4285.721001 s.
```

<!-- signal: elapsedTime, 4285.721-4285.721001 s, 1 values -->
![elapsedTime](signal-159-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 4285.721-4285.721001 s.
```

<!-- signal: id, 4285.721-4285.721001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 4285.721-4285.721001 s.
```

<!-- signal: pid, 4285.721-4285.721001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 4285.721-4285.721001 s.
```

<!-- signal: serviceName, 4285.721-4285.721001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 4285.721-4285.721001 s.
```

<!-- signal: success, 4285.721-4285.721001 s, 1 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 4285.721-4285.721001 s.
```

<!-- signal: traceId, 4285.721-4285.721001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 4285.721-4285.721001 s.
```

```text
        Source: part 00015
```

<!-- signal: callType, 4285.722-4292.933001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 4285.722-4292.933001 s.
```

<!-- signal: cmdb_id, 4285.722-4292.933001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 4285.722-4292.933001 s.
```

<!-- signal: dsName, 4285.722-4292.933001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 4285.722-4292.933001 s.
```

<!-- signal: elapsedTime, 4285.722-4292.933001 s, 7633 values -->
![elapsedTime](signal-168-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 4285.722-4292.933001 s.
```

<!-- signal: id, 4285.722-4292.933001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 4285.722-4292.933001 s.
```

<!-- signal: pid, 4285.722-4292.933001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 4285.722-4292.933001 s.
```

<!-- signal: serviceName, 4285.722-4292.933001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 4285.722-4292.933001 s.
```

<!-- signal: success, 4285.722-4292.933001 s, 7633 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 4285.722-4292.933001 s.
```

<!-- signal: traceId, 4285.722-4292.933001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 4285.722-4292.933001 s.
```

```text
        Source: part 00016
```

<!-- signal: callType, 4292.934-4985.571001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 4292.934-4985.571001 s.
```

<!-- signal: cmdb_id, 4292.934-4985.571001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 4292.934-4985.571001 s.
```

<!-- signal: dsName, 4292.934-4985.571001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 4292.934-4985.571001 s.
```

<!-- signal: elapsedTime, 4292.934-4985.571001 s, 254512 values -->
![elapsedTime](signal-177-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 4292.934-4985.571001 s.
```

<!-- signal: id, 4292.934-4985.571001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 4292.934-4985.571001 s.
```

<!-- signal: pid, 4292.934-4985.571001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 4292.934-4985.571001 s.
```

<!-- signal: serviceName, 4292.934-4985.571001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 4292.934-4985.571001 s.
```

<!-- signal: success, 4292.934-4985.571001 s, 254512 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 4292.934-4985.571001 s.
```

<!-- signal: traceId, 4292.934-4985.571001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 4292.934-4985.571001 s.
```

```text
        Source: part 00017
```

<!-- signal: callType, 4985.571-4993.659001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 4985.571-4993.659001 s.
```

<!-- signal: cmdb_id, 4985.571-4993.659001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 4985.571-4993.659001 s.
```

<!-- signal: dsName, 4985.571-4993.659001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 4985.571-4993.659001 s.
```

<!-- signal: elapsedTime, 4985.571-4993.659001 s, 7632 values -->
![elapsedTime](signal-186-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 4985.571-4993.659001 s.
```

<!-- signal: id, 4985.571-4993.659001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 4985.571-4993.659001 s.
```

<!-- signal: pid, 4985.571-4993.659001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 4985.571-4993.659001 s.
```

<!-- signal: serviceName, 4985.571-4993.659001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 4985.571-4993.659001 s.
```

<!-- signal: success, 4985.571-4993.659001 s, 7632 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 4985.571-4993.659001 s.
```

<!-- signal: traceId, 4985.571-4993.659001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 4985.571-4993.659001 s.
```

```text
        Source: part 00018
```

<!-- signal: callType, 4993.659-5439.873001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 4993.659-5439.873001 s.
```

<!-- signal: cmdb_id, 4993.659-5439.873001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 4993.659-5439.873001 s.
```

<!-- signal: dsName, 4993.659-5439.873001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 4993.659-5439.873001 s.
```

<!-- signal: elapsedTime, 4993.659-5439.873001 s, 254511 values -->
![elapsedTime](signal-195-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 4993.659-5439.873001 s.
```

<!-- signal: id, 4993.659-5439.873001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 4993.659-5439.873001 s.
```

<!-- signal: pid, 4993.659-5439.873001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 4993.659-5439.873001 s.
```

<!-- signal: serviceName, 4993.659-5439.873001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 4993.659-5439.873001 s.
```

<!-- signal: success, 4993.659-5439.873001 s, 254511 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 4993.659-5439.873001 s.
```

<!-- signal: traceId, 4993.659-5439.873001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 4993.659-5439.873001 s.
```

```text
        Source: part 00019
```

<!-- signal: callType, 5439.874-5466.217001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 5439.874-5466.217001 s.
```

<!-- signal: cmdb_id, 5439.874-5466.217001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 5439.874-5466.217001 s.
```

<!-- signal: dsName, 5439.874-5466.217001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 5439.874-5466.217001 s.
```

<!-- signal: elapsedTime, 5439.874-5466.217001 s, 7633 values -->
![elapsedTime](signal-204-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 5439.874-5466.217001 s.
```

<!-- signal: id, 5439.874-5466.217001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 5439.874-5466.217001 s.
```

<!-- signal: pid, 5439.874-5466.217001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 5439.874-5466.217001 s.
```

<!-- signal: serviceName, 5439.874-5466.217001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 5439.874-5466.217001 s.
```

<!-- signal: success, 5439.874-5466.217001 s, 7633 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 5439.874-5466.217001 s.
```

<!-- signal: traceId, 5439.874-5466.217001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 5439.874-5466.217001 s.
```

```text
        Source: part 00020
```

<!-- signal: callType, 5466.217-5905.997001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 5466.217-5905.997001 s.
```

<!-- signal: cmdb_id, 5466.217-5905.997001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 5466.217-5905.997001 s.
```

<!-- signal: dsName, 5466.217-5905.997001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 5466.217-5905.997001 s.
```

<!-- signal: elapsedTime, 5466.217-5905.997001 s, 254510 values -->
![elapsedTime](signal-213-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 5466.217-5905.997001 s.
```

<!-- signal: id, 5466.217-5905.997001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 5466.217-5905.997001 s.
```

<!-- signal: pid, 5466.217-5905.997001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 5466.217-5905.997001 s.
```

<!-- signal: serviceName, 5466.217-5905.997001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 5466.217-5905.997001 s.
```

<!-- signal: success, 5466.217-5905.997001 s, 254510 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 5466.217-5905.997001 s.
```

<!-- signal: traceId, 5466.217-5905.997001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 5466.217-5905.997001 s.
```

```text
        Source: part 00021
```

<!-- signal: callType, 5905.997-5905.997001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 5905.997-5905.997001 s.
```

<!-- signal: cmdb_id, 5905.997-5905.997001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 5905.997-5905.997001 s.
```

<!-- signal: dsName, 5905.997-5905.997001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 5905.997-5905.997001 s.
```

<!-- signal: elapsedTime, 5905.997-5905.997001 s, 1 values -->
![elapsedTime](signal-222-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 5905.997-5905.997001 s.
```

<!-- signal: id, 5905.997-5905.997001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 5905.997-5905.997001 s.
```

<!-- signal: pid, 5905.997-5905.997001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 5905.997-5905.997001 s.
```

<!-- signal: serviceName, 5905.997-5905.997001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 5905.997-5905.997001 s.
```

<!-- signal: success, 5905.997-5905.997001 s, 1 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 5905.997-5905.997001 s.
```

<!-- signal: traceId, 5905.997-5905.997001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 5905.997-5905.997001 s.
```

```text
        Source: part 00022
```

<!-- signal: callType, 5905.998-5913.442001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 5905.998-5913.442001 s.
```

<!-- signal: cmdb_id, 5905.998-5913.442001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 5905.998-5913.442001 s.
```

<!-- signal: dsName, 5905.998-5913.442001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 5905.998-5913.442001 s.
```

<!-- signal: elapsedTime, 5905.998-5913.442001 s, 7633 values -->
![elapsedTime](signal-231-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 5905.998-5913.442001 s.
```

<!-- signal: id, 5905.998-5913.442001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 5905.998-5913.442001 s.
```

<!-- signal: pid, 5905.998-5913.442001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 5905.998-5913.442001 s.
```

<!-- signal: serviceName, 5905.998-5913.442001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 5905.998-5913.442001 s.
```

<!-- signal: success, 5905.998-5913.442001 s, 7633 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 5905.998-5913.442001 s.
```

<!-- signal: traceId, 5905.998-5913.442001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 5905.998-5913.442001 s.
```

```text
        Source: part 00023
```

<!-- signal: callType, 5913.443-6366.883001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 5913.443-6366.883001 s.
```

<!-- signal: cmdb_id, 5913.443-6366.883001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 5913.443-6366.883001 s.
```

<!-- signal: dsName, 5913.443-6366.883001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 5913.443-6366.883001 s.
```

<!-- signal: elapsedTime, 5913.443-6366.883001 s, 254509 values -->
![elapsedTime](signal-240-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 5913.443-6366.883001 s.
```

<!-- signal: id, 5913.443-6366.883001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 5913.443-6366.883001 s.
```

<!-- signal: pid, 5913.443-6366.883001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 5913.443-6366.883001 s.
```

<!-- signal: serviceName, 5913.443-6366.883001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 5913.443-6366.883001 s.
```

<!-- signal: success, 5913.443-6366.883001 s, 254509 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 5913.443-6366.883001 s.
```

<!-- signal: traceId, 5913.443-6366.883001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 5913.443-6366.883001 s.
```

```text
        Source: part 00024
```

<!-- signal: callType, 6366.884-6366.884001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 6366.884-6366.884001 s.
```

<!-- signal: cmdb_id, 6366.884-6366.884001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 6366.884-6366.884001 s.
```

<!-- signal: dsName, 6366.884-6366.884001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 6366.884-6366.884001 s.
```

<!-- signal: elapsedTime, 6366.884-6366.884001 s, 1 values -->
![elapsedTime](signal-249-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 6366.884-6366.884001 s.
```

<!-- signal: id, 6366.884-6366.884001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 6366.884-6366.884001 s.
```

<!-- signal: pid, 6366.884-6366.884001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 6366.884-6366.884001 s.
```

<!-- signal: serviceName, 6366.884-6366.884001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 6366.884-6366.884001 s.
```

<!-- signal: success, 6366.884-6366.884001 s, 1 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 6366.884-6366.884001 s.
```

<!-- signal: traceId, 6366.884-6366.884001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 6366.884-6366.884001 s.
```

```text
        Source: part 00025
```

<!-- signal: callType, 6366.885-6373.942001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 6366.885-6373.942001 s.
```

<!-- signal: cmdb_id, 6366.885-6373.942001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 6366.885-6373.942001 s.
```

<!-- signal: dsName, 6366.885-6373.942001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 6366.885-6373.942001 s.
```

<!-- signal: elapsedTime, 6366.885-6373.942001 s, 7634 values -->
![elapsedTime](signal-258-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 6366.885-6373.942001 s.
```

<!-- signal: id, 6366.885-6373.942001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 6366.885-6373.942001 s.
```

<!-- signal: pid, 6366.885-6373.942001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 6366.885-6373.942001 s.
```

<!-- signal: serviceName, 6366.885-6373.942001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 6366.885-6373.942001 s.
```

<!-- signal: success, 6366.885-6373.942001 s, 7634 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 6366.885-6373.942001 s.
```

<!-- signal: traceId, 6366.885-6373.942001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 6366.885-6373.942001 s.
```

```text
        Source: part 00026
```

<!-- signal: callType, 6373.942-6871.712001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 6373.942-6871.712001 s.
```

<!-- signal: cmdb_id, 6373.942-6871.712001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 6373.942-6871.712001 s.
```

<!-- signal: dsName, 6373.942-6871.712001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 6373.942-6871.712001 s.
```

<!-- signal: elapsedTime, 6373.942-6871.712001 s, 254511 values -->
![elapsedTime](signal-267-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 6373.942-6871.712001 s.
```

<!-- signal: id, 6373.942-6871.712001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 6373.942-6871.712001 s.
```

<!-- signal: pid, 6373.942-6871.712001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 6373.942-6871.712001 s.
```

<!-- signal: serviceName, 6373.942-6871.712001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 6373.942-6871.712001 s.
```

<!-- signal: success, 6373.942-6871.712001 s, 254511 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 6373.942-6871.712001 s.
```

<!-- signal: traceId, 6373.942-6871.712001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 6373.942-6871.712001 s.
```

```text
        Source: part 00027
```

<!-- signal: callType, 6871.713-6882.849001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 6871.713-6882.849001 s.
```

<!-- signal: cmdb_id, 6871.713-6882.849001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 6871.713-6882.849001 s.
```

<!-- signal: dsName, 6871.713-6882.849001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 6871.713-6882.849001 s.
```

<!-- signal: elapsedTime, 6871.713-6882.849001 s, 7633 values -->
![elapsedTime](signal-276-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 6871.713-6882.849001 s.
```

<!-- signal: id, 6871.713-6882.849001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 6871.713-6882.849001 s.
```

<!-- signal: pid, 6871.713-6882.849001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 6871.713-6882.849001 s.
```

<!-- signal: serviceName, 6871.713-6882.849001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 6871.713-6882.849001 s.
```

<!-- signal: success, 6871.713-6882.849001 s, 7633 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 6871.713-6882.849001 s.
```

<!-- signal: traceId, 6871.713-6882.849001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 6871.713-6882.849001 s.
```

```text
        Source: part 00028
```

<!-- signal: callType, 6882.85-7334.888001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 6882.85-7334.888001 s.
```

<!-- signal: cmdb_id, 6882.85-7334.888001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 6882.85-7334.888001 s.
```

<!-- signal: dsName, 6882.85-7334.888001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 6882.85-7334.888001 s.
```

<!-- signal: elapsedTime, 6882.85-7334.888001 s, 254510 values -->
![elapsedTime](signal-285-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 6882.85-7334.888001 s.
```

<!-- signal: id, 6882.85-7334.888001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 6882.85-7334.888001 s.
```

<!-- signal: pid, 6882.85-7334.888001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 6882.85-7334.888001 s.
```

<!-- signal: serviceName, 6882.85-7334.888001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 6882.85-7334.888001 s.
```

<!-- signal: success, 6882.85-7334.888001 s, 254510 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 6882.85-7334.888001 s.
```

<!-- signal: traceId, 6882.85-7334.888001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 6882.85-7334.888001 s.
```

```text
        Source: part 00029
```

<!-- signal: callType, 7334.89-7343.645001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 7334.89-7343.645001 s.
```

<!-- signal: cmdb_id, 7334.89-7343.645001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 7334.89-7343.645001 s.
```

<!-- signal: dsName, 7334.89-7343.645001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 7334.89-7343.645001 s.
```

<!-- signal: elapsedTime, 7334.89-7343.645001 s, 7634 values -->
![elapsedTime](signal-294-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 7334.89-7343.645001 s.
```

<!-- signal: id, 7334.89-7343.645001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 7334.89-7343.645001 s.
```

<!-- signal: pid, 7334.89-7343.645001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 7334.89-7343.645001 s.
```

<!-- signal: serviceName, 7334.89-7343.645001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 7334.89-7343.645001 s.
```

<!-- signal: success, 7334.89-7343.645001 s, 7634 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 7334.89-7343.645001 s.
```

<!-- signal: traceId, 7334.89-7343.645001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 7334.89-7343.645001 s.
```

```text
        Source: part 00030
```

<!-- signal: callType, 7343.646-7809.703001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 7343.646-7809.703001 s.
```

<!-- signal: cmdb_id, 7343.646-7809.703001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 7343.646-7809.703001 s.
```

<!-- signal: dsName, 7343.646-7809.703001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 7343.646-7809.703001 s.
```

<!-- signal: elapsedTime, 7343.646-7809.703001 s, 254510 values -->
![elapsedTime](signal-303-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 7343.646-7809.703001 s.
```

<!-- signal: id, 7343.646-7809.703001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 7343.646-7809.703001 s.
```

<!-- signal: pid, 7343.646-7809.703001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 7343.646-7809.703001 s.
```

<!-- signal: serviceName, 7343.646-7809.703001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 7343.646-7809.703001 s.
```

<!-- signal: success, 7343.646-7809.703001 s, 254510 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 7343.646-7809.703001 s.
```

<!-- signal: traceId, 7343.646-7809.703001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 7343.646-7809.703001 s.
```

```text
        Source: part 00031
```

<!-- signal: callType, 7809.703-7820.639001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 7809.703-7820.639001 s.
```

<!-- signal: cmdb_id, 7809.703-7820.639001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 7809.703-7820.639001 s.
```

<!-- signal: dsName, 7809.703-7820.639001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 7809.703-7820.639001 s.
```

<!-- signal: elapsedTime, 7809.703-7820.639001 s, 7634 values -->
![elapsedTime](signal-312-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 7809.703-7820.639001 s.
```

<!-- signal: id, 7809.703-7820.639001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 7809.703-7820.639001 s.
```

<!-- signal: pid, 7809.703-7820.639001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 7809.703-7820.639001 s.
```

<!-- signal: serviceName, 7809.703-7820.639001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 7809.703-7820.639001 s.
```

<!-- signal: success, 7809.703-7820.639001 s, 7634 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 7809.703-7820.639001 s.
```

<!-- signal: traceId, 7809.703-7820.639001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 7809.703-7820.639001 s.
```

```text
        Source: part 00032
```

<!-- signal: callType, 7820.642-8292.295001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 7820.642-8292.295001 s.
```

<!-- signal: cmdb_id, 7820.642-8292.295001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 7820.642-8292.295001 s.
```

<!-- signal: dsName, 7820.642-8292.295001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 7820.642-8292.295001 s.
```

<!-- signal: elapsedTime, 7820.642-8292.295001 s, 254510 values -->
![elapsedTime](signal-321-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 7820.642-8292.295001 s.
```

<!-- signal: id, 7820.642-8292.295001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 7820.642-8292.295001 s.
```

<!-- signal: pid, 7820.642-8292.295001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 7820.642-8292.295001 s.
```

<!-- signal: serviceName, 7820.642-8292.295001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 7820.642-8292.295001 s.
```

<!-- signal: success, 7820.642-8292.295001 s, 254510 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 7820.642-8292.295001 s.
```

<!-- signal: traceId, 7820.642-8292.295001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 7820.642-8292.295001 s.
```

```text
        Source: part 00033
```

<!-- signal: callType, 8292.295-8302.265001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 8292.295-8302.265001 s.
```

<!-- signal: cmdb_id, 8292.295-8302.265001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 8292.295-8302.265001 s.
```

<!-- signal: dsName, 8292.295-8302.265001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 8292.295-8302.265001 s.
```

<!-- signal: elapsedTime, 8292.295-8302.265001 s, 7634 values -->
![elapsedTime](signal-330-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 8292.295-8302.265001 s.
```

<!-- signal: id, 8292.295-8302.265001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 8292.295-8302.265001 s.
```

<!-- signal: pid, 8292.295-8302.265001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 8292.295-8302.265001 s.
```

<!-- signal: serviceName, 8292.295-8302.265001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 8292.295-8302.265001 s.
```

<!-- signal: success, 8292.295-8302.265001 s, 7634 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 8292.295-8302.265001 s.
```

<!-- signal: traceId, 8292.295-8302.265001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 8292.295-8302.265001 s.
```

```text
        Source: part 00034
```

<!-- signal: callType, 8302.265-8790.970001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 8302.265-8790.970001 s.
```

<!-- signal: cmdb_id, 8302.265-8790.970001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 8302.265-8790.970001 s.
```

<!-- signal: dsName, 8302.265-8790.970001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 8302.265-8790.970001 s.
```

<!-- signal: elapsedTime, 8302.265-8790.970001 s, 254510 values -->
![elapsedTime](signal-339-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 8302.265-8790.970001 s.
```

<!-- signal: id, 8302.265-8790.970001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 8302.265-8790.970001 s.
```

<!-- signal: pid, 8302.265-8790.970001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 8302.265-8790.970001 s.
```

<!-- signal: serviceName, 8302.265-8790.970001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 8302.265-8790.970001 s.
```

<!-- signal: success, 8302.265-8790.970001 s, 254510 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 8302.265-8790.970001 s.
```

<!-- signal: traceId, 8302.265-8790.970001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 8302.265-8790.970001 s.
```

```text
        Source: part 00035
```

<!-- signal: callType, 8790.971-8799.849001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 8790.971-8799.849001 s.
```

<!-- signal: cmdb_id, 8790.971-8799.849001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 8790.971-8799.849001 s.
```

<!-- signal: dsName, 8790.971-8799.849001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 8790.971-8799.849001 s.
```

<!-- signal: elapsedTime, 8790.971-8799.849001 s, 7634 values -->
![elapsedTime](signal-348-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 8790.971-8799.849001 s.
```

<!-- signal: id, 8790.971-8799.849001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 8790.971-8799.849001 s.
```

<!-- signal: pid, 8790.971-8799.849001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 8790.971-8799.849001 s.
```

<!-- signal: serviceName, 8790.971-8799.849001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 8790.971-8799.849001 s.
```

<!-- signal: success, 8790.971-8799.849001 s, 7634 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 8790.971-8799.849001 s.
```

<!-- signal: traceId, 8790.971-8799.849001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 8790.971-8799.849001 s.
```

```text
        Source: part 00036
```

<!-- signal: callType, 8799.849-9360.229001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 8799.849-9360.229001 s.
```

<!-- signal: cmdb_id, 8799.849-9360.229001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 8799.849-9360.229001 s.
```

<!-- signal: dsName, 8799.849-9360.229001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 8799.849-9360.229001 s.
```

<!-- signal: elapsedTime, 8799.849-9360.229001 s, 254512 values -->
![elapsedTime](signal-357-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 8799.849-9360.229001 s.
```

<!-- signal: id, 8799.849-9360.229001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 8799.849-9360.229001 s.
```

<!-- signal: pid, 8799.849-9360.229001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 8799.849-9360.229001 s.
```

<!-- signal: serviceName, 8799.849-9360.229001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 8799.849-9360.229001 s.
```

<!-- signal: success, 8799.849-9360.229001 s, 254512 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 8799.849-9360.229001 s.
```

<!-- signal: traceId, 8799.849-9360.229001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 8799.849-9360.229001 s.
```

```text
        Source: part 00037
```

<!-- signal: callType, 9360.23-9367.980001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 9360.23-9367.980001 s.
```

<!-- signal: cmdb_id, 9360.23-9367.980001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 9360.23-9367.980001 s.
```

<!-- signal: dsName, 9360.23-9367.980001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 9360.23-9367.980001 s.
```

<!-- signal: elapsedTime, 9360.23-9367.980001 s, 7632 values -->
![elapsedTime](signal-366-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 9360.23-9367.980001 s.
```

<!-- signal: id, 9360.23-9367.980001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 9360.23-9367.980001 s.
```

<!-- signal: pid, 9360.23-9367.980001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 9360.23-9367.980001 s.
```

<!-- signal: serviceName, 9360.23-9367.980001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 9360.23-9367.980001 s.
```

<!-- signal: success, 9360.23-9367.980001 s, 7632 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 9360.23-9367.980001 s.
```

<!-- signal: traceId, 9360.23-9367.980001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 9360.23-9367.980001 s.
```

```text
        Source: part 00038
```

<!-- signal: callType, 9367.98-9915.566001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 9367.98-9915.566001 s.
```

<!-- signal: cmdb_id, 9367.98-9915.566001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 9367.98-9915.566001 s.
```

<!-- signal: dsName, 9367.98-9915.566001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 9367.98-9915.566001 s.
```

<!-- signal: elapsedTime, 9367.98-9915.566001 s, 254510 values -->
![elapsedTime](signal-375-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 9367.98-9915.566001 s.
```

<!-- signal: id, 9367.98-9915.566001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 9367.98-9915.566001 s.
```

<!-- signal: pid, 9367.98-9915.566001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 9367.98-9915.566001 s.
```

<!-- signal: serviceName, 9367.98-9915.566001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 9367.98-9915.566001 s.
```

<!-- signal: success, 9367.98-9915.566001 s, 254510 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 9367.98-9915.566001 s.
```

<!-- signal: traceId, 9367.98-9915.566001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 9367.98-9915.566001 s.
```

```text
        Source: part 00039
```

<!-- signal: callType, 9915.567-9926.143001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 9915.567-9926.143001 s.
```

<!-- signal: cmdb_id, 9915.567-9926.143001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 9915.567-9926.143001 s.
```

<!-- signal: dsName, 9915.567-9926.143001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 9915.567-9926.143001 s.
```

<!-- signal: elapsedTime, 9915.567-9926.143001 s, 7634 values -->
![elapsedTime](signal-384-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 9915.567-9926.143001 s.
```

<!-- signal: id, 9915.567-9926.143001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 9915.567-9926.143001 s.
```

<!-- signal: pid, 9915.567-9926.143001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 9915.567-9926.143001 s.
```

<!-- signal: serviceName, 9915.567-9926.143001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 9915.567-9926.143001 s.
```

<!-- signal: success, 9915.567-9926.143001 s, 7634 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 9915.567-9926.143001 s.
```

<!-- signal: traceId, 9915.567-9926.143001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 9915.567-9926.143001 s.
```

```text
        Source: part 00040
```

<!-- signal: callType, 9926.143-10506.708001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 9926.143-10506.708001 s.
```

<!-- signal: cmdb_id, 9926.143-10506.708001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 9926.143-10506.708001 s.
```

<!-- signal: dsName, 9926.143-10506.708001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 9926.143-10506.708001 s.
```

<!-- signal: elapsedTime, 9926.143-10506.708001 s, 254511 values -->
![elapsedTime](signal-393-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 9926.143-10506.708001 s.
```

<!-- signal: id, 9926.143-10506.708001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 9926.143-10506.708001 s.
```

<!-- signal: pid, 9926.143-10506.708001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 9926.143-10506.708001 s.
```

<!-- signal: serviceName, 9926.143-10506.708001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 9926.143-10506.708001 s.
```

<!-- signal: success, 9926.143-10506.708001 s, 254511 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 9926.143-10506.708001 s.
```

<!-- signal: traceId, 9926.143-10506.708001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 9926.143-10506.708001 s.
```

```text
        Source: part 00041
```

<!-- signal: callType, 10506.708-10513.961001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 10506.708-10513.961001 s.
```

<!-- signal: cmdb_id, 10506.708-10513.961001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 10506.708-10513.961001 s.
```

<!-- signal: dsName, 10506.708-10513.961001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 10506.708-10513.961001 s.
```

<!-- signal: elapsedTime, 10506.708-10513.961001 s, 7633 values -->
![elapsedTime](signal-402-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 10506.708-10513.961001 s.
```

<!-- signal: id, 10506.708-10513.961001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 10506.708-10513.961001 s.
```

<!-- signal: pid, 10506.708-10513.961001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 10506.708-10513.961001 s.
```

<!-- signal: serviceName, 10506.708-10513.961001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 10506.708-10513.961001 s.
```

<!-- signal: success, 10506.708-10513.961001 s, 7633 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 10506.708-10513.961001 s.
```

<!-- signal: traceId, 10506.708-10513.961001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 10506.708-10513.961001 s.
```

```text
        Source: part 00042
```

<!-- signal: callType, 10513.962-11347.705001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 10513.962-11347.705001 s.
```

<!-- signal: cmdb_id, 10513.962-11347.705001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 10513.962-11347.705001 s.
```

<!-- signal: dsName, 10513.962-11347.705001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 10513.962-11347.705001 s.
```

<!-- signal: elapsedTime, 10513.962-11347.705001 s, 254510 values -->
![elapsedTime](signal-411-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 10513.962-11347.705001 s.
```

<!-- signal: id, 10513.962-11347.705001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 10513.962-11347.705001 s.
```

<!-- signal: pid, 10513.962-11347.705001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 10513.962-11347.705001 s.
```

<!-- signal: serviceName, 10513.962-11347.705001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 10513.962-11347.705001 s.
```

<!-- signal: success, 10513.962-11347.705001 s, 254510 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 10513.962-11347.705001 s.
```

<!-- signal: traceId, 10513.962-11347.705001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 10513.962-11347.705001 s.
```

```text
        Source: part 00043
```

<!-- signal: callType, 11347.706-11356.258001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 11347.706-11356.258001 s.
```

<!-- signal: cmdb_id, 11347.706-11356.258001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 11347.706-11356.258001 s.
```

<!-- signal: dsName, 11347.706-11356.258001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 11347.706-11356.258001 s.
```

<!-- signal: elapsedTime, 11347.706-11356.258001 s, 7634 values -->
![elapsedTime](signal-420-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 11347.706-11356.258001 s.
```

<!-- signal: id, 11347.706-11356.258001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 11347.706-11356.258001 s.
```

<!-- signal: pid, 11347.706-11356.258001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 11347.706-11356.258001 s.
```

<!-- signal: serviceName, 11347.706-11356.258001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 11347.706-11356.258001 s.
```

<!-- signal: success, 11347.706-11356.258001 s, 7634 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 11347.706-11356.258001 s.
```

<!-- signal: traceId, 11347.706-11356.258001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 11347.706-11356.258001 s.
```

```text
        Source: part 00044
```

<!-- signal: callType, 11356.259-11960.944001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 11356.259-11960.944001 s.
```

<!-- signal: cmdb_id, 11356.259-11960.944001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 11356.259-11960.944001 s.
```

<!-- signal: dsName, 11356.259-11960.944001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 11356.259-11960.944001 s.
```

<!-- signal: elapsedTime, 11356.259-11960.944001 s, 254510 values -->
![elapsedTime](signal-429-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 11356.259-11960.944001 s.
```

<!-- signal: id, 11356.259-11960.944001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 11356.259-11960.944001 s.
```

<!-- signal: pid, 11356.259-11960.944001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 11356.259-11960.944001 s.
```

<!-- signal: serviceName, 11356.259-11960.944001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 11356.259-11960.944001 s.
```

<!-- signal: success, 11356.259-11960.944001 s, 254510 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 11356.259-11960.944001 s.
```

<!-- signal: traceId, 11356.259-11960.944001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 11356.259-11960.944001 s.
```

```text
        Source: part 00045
```

<!-- signal: callType, 11960.945-12003.915001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 11960.945-12003.915001 s.
```

<!-- signal: cmdb_id, 11960.945-12003.915001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 11960.945-12003.915001 s.
```

<!-- signal: dsName, 11960.945-12003.915001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 11960.945-12003.915001 s.
```

<!-- signal: elapsedTime, 11960.945-12003.915001 s, 7634 values -->
![elapsedTime](signal-438-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 11960.945-12003.915001 s.
```

<!-- signal: id, 11960.945-12003.915001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 11960.945-12003.915001 s.
```

<!-- signal: pid, 11960.945-12003.915001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 11960.945-12003.915001 s.
```

<!-- signal: serviceName, 11960.945-12003.915001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 11960.945-12003.915001 s.
```

<!-- signal: success, 11960.945-12003.915001 s, 7634 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 11960.945-12003.915001 s.
```

<!-- signal: traceId, 11960.945-12003.915001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 11960.945-12003.915001 s.
```

```text
        Source: part 00046
```

<!-- signal: callType, 12003.915-12620.391001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 12003.915-12620.391001 s.
```

<!-- signal: cmdb_id, 12003.915-12620.391001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 12003.915-12620.391001 s.
```

<!-- signal: dsName, 12003.915-12620.391001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 12003.915-12620.391001 s.
```

<!-- signal: elapsedTime, 12003.915-12620.391001 s, 254511 values -->
![elapsedTime](signal-447-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 12003.915-12620.391001 s.
```

<!-- signal: id, 12003.915-12620.391001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 12003.915-12620.391001 s.
```

<!-- signal: pid, 12003.915-12620.391001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 12003.915-12620.391001 s.
```

<!-- signal: serviceName, 12003.915-12620.391001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 12003.915-12620.391001 s.
```

<!-- signal: success, 12003.915-12620.391001 s, 254511 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 12003.915-12620.391001 s.
```

<!-- signal: traceId, 12003.915-12620.391001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 12003.915-12620.391001 s.
```

```text
        Source: part 00047
```

<!-- signal: callType, 12620.393-12629.293001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 12620.393-12629.293001 s.
```

<!-- signal: cmdb_id, 12620.393-12629.293001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 12620.393-12629.293001 s.
```

<!-- signal: dsName, 12620.393-12629.293001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 12620.393-12629.293001 s.
```

<!-- signal: elapsedTime, 12620.393-12629.293001 s, 7633 values -->
![elapsedTime](signal-456-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 12620.393-12629.293001 s.
```

<!-- signal: id, 12620.393-12629.293001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 12620.393-12629.293001 s.
```

<!-- signal: pid, 12620.393-12629.293001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 12620.393-12629.293001 s.
```

<!-- signal: serviceName, 12620.393-12629.293001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 12620.393-12629.293001 s.
```

<!-- signal: success, 12620.393-12629.293001 s, 7633 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 12620.393-12629.293001 s.
```

<!-- signal: traceId, 12620.393-12629.293001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 12620.393-12629.293001 s.
```

```text
        Source: part 00048
```

<!-- signal: callType, 12629.294-13565.706001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 12629.294-13565.706001 s.
```

<!-- signal: cmdb_id, 12629.294-13565.706001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 12629.294-13565.706001 s.
```

<!-- signal: dsName, 12629.294-13565.706001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 12629.294-13565.706001 s.
```

<!-- signal: elapsedTime, 12629.294-13565.706001 s, 254512 values -->
![elapsedTime](signal-465-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 12629.294-13565.706001 s.
```

<!-- signal: id, 12629.294-13565.706001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 12629.294-13565.706001 s.
```

<!-- signal: pid, 12629.294-13565.706001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 12629.294-13565.706001 s.
```

<!-- signal: serviceName, 12629.294-13565.706001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 12629.294-13565.706001 s.
```

<!-- signal: success, 12629.294-13565.706001 s, 254512 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 12629.294-13565.706001 s.
```

<!-- signal: traceId, 12629.294-13565.706001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 12629.294-13565.706001 s.
```

```text
        Source: part 00049
```

<!-- signal: callType, 13565.707-13571.602001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 13565.707-13571.602001 s.
```

<!-- signal: cmdb_id, 13565.707-13571.602001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 13565.707-13571.602001 s.
```

<!-- signal: dsName, 13565.707-13571.602001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 13565.707-13571.602001 s.
```

<!-- signal: elapsedTime, 13565.707-13571.602001 s, 7632 values -->
![elapsedTime](signal-474-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 13565.707-13571.602001 s.
```

<!-- signal: id, 13565.707-13571.602001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 13565.707-13571.602001 s.
```

<!-- signal: pid, 13565.707-13571.602001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 13565.707-13571.602001 s.
```

<!-- signal: serviceName, 13565.707-13571.602001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 13565.707-13571.602001 s.
```

<!-- signal: success, 13565.707-13571.602001 s, 7632 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 13565.707-13571.602001 s.
```

<!-- signal: traceId, 13565.707-13571.602001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 13565.707-13571.602001 s.
```

```text
        Source: part 00050
```

<!-- signal: callType, 13571.602-14178.951001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 13571.602-14178.951001 s.
```

<!-- signal: cmdb_id, 13571.602-14178.951001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 13571.602-14178.951001 s.
```

<!-- signal: dsName, 13571.602-14178.951001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 13571.602-14178.951001 s.
```

<!-- signal: elapsedTime, 13571.602-14178.951001 s, 254510 values -->
![elapsedTime](signal-483-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 13571.602-14178.951001 s.
```

<!-- signal: id, 13571.602-14178.951001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 13571.602-14178.951001 s.
```

<!-- signal: pid, 13571.602-14178.951001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 13571.602-14178.951001 s.
```

<!-- signal: serviceName, 13571.602-14178.951001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 13571.602-14178.951001 s.
```

<!-- signal: success, 13571.602-14178.951001 s, 254510 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 13571.602-14178.951001 s.
```

<!-- signal: traceId, 13571.602-14178.951001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 13571.602-14178.951001 s.
```

```text
        Source: part 00051
```

<!-- signal: callType, 14178.958-14178.958001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 14178.958-14178.958001 s.
```

<!-- signal: cmdb_id, 14178.958-14178.958001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 14178.958-14178.958001 s.
```

<!-- signal: dsName, 14178.958-14178.958001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 14178.958-14178.958001 s.
```

<!-- signal: elapsedTime, 14178.958-14178.958001 s, 1 values -->
![elapsedTime](signal-492-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 14178.958-14178.958001 s.
```

<!-- signal: id, 14178.958-14178.958001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 14178.958-14178.958001 s.
```

<!-- signal: pid, 14178.958-14178.958001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 14178.958-14178.958001 s.
```

<!-- signal: serviceName, 14178.958-14178.958001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 14178.958-14178.958001 s.
```

<!-- signal: success, 14178.958-14178.958001 s, 1 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 14178.958-14178.958001 s.
```

<!-- signal: traceId, 14178.958-14178.958001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 14178.958-14178.958001 s.
```

```text
        Source: part 00052
```

<!-- signal: callType, 14178.958-14187.349001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 14178.958-14187.349001 s.
```

<!-- signal: cmdb_id, 14178.958-14187.349001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 14178.958-14187.349001 s.
```

<!-- signal: dsName, 14178.958-14187.349001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 14178.958-14187.349001 s.
```

<!-- signal: elapsedTime, 14178.958-14187.349001 s, 7633 values -->
![elapsedTime](signal-501-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 14178.958-14187.349001 s.
```

<!-- signal: id, 14178.958-14187.349001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 14178.958-14187.349001 s.
```

<!-- signal: pid, 14178.958-14187.349001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 14178.958-14187.349001 s.
```

<!-- signal: serviceName, 14178.958-14187.349001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 14178.958-14187.349001 s.
```

<!-- signal: success, 14178.958-14187.349001 s, 7633 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 14178.958-14187.349001 s.
```

<!-- signal: traceId, 14178.958-14187.349001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 14178.958-14187.349001 s.
```

```text
        Source: part 00053
```

<!-- signal: callType, 14187.35-14820.152001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 14187.35-14820.152001 s.
```

<!-- signal: cmdb_id, 14187.35-14820.152001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 14187.35-14820.152001 s.
```

<!-- signal: dsName, 14187.35-14820.152001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 14187.35-14820.152001 s.
```

<!-- signal: elapsedTime, 14187.35-14820.152001 s, 254510 values -->
![elapsedTime](signal-510-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 14187.35-14820.152001 s.
```

<!-- signal: id, 14187.35-14820.152001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 14187.35-14820.152001 s.
```

<!-- signal: pid, 14187.35-14820.152001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 14187.35-14820.152001 s.
```

<!-- signal: serviceName, 14187.35-14820.152001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 14187.35-14820.152001 s.
```

<!-- signal: success, 14187.35-14820.152001 s, 254510 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 14187.35-14820.152001 s.
```

<!-- signal: traceId, 14187.35-14820.152001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 14187.35-14820.152001 s.
```

```text
        Source: part 00054
```

<!-- signal: callType, 14820.153-14827.583001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 14820.153-14827.583001 s.
```

<!-- signal: cmdb_id, 14820.153-14827.583001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 14820.153-14827.583001 s.
```

<!-- signal: dsName, 14820.153-14827.583001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 14820.153-14827.583001 s.
```

<!-- signal: elapsedTime, 14820.153-14827.583001 s, 7634 values -->
![elapsedTime](signal-519-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 14820.153-14827.583001 s.
```

<!-- signal: id, 14820.153-14827.583001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 14820.153-14827.583001 s.
```

<!-- signal: pid, 14820.153-14827.583001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 14820.153-14827.583001 s.
```

<!-- signal: serviceName, 14820.153-14827.583001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 14820.153-14827.583001 s.
```

<!-- signal: success, 14820.153-14827.583001 s, 7634 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 14820.153-14827.583001 s.
```

<!-- signal: traceId, 14820.153-14827.583001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 14820.153-14827.583001 s.
```

```text
        Source: part 00055
```

<!-- signal: callType, 14827.584-15411.039001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 14827.584-15411.039001 s.
```

<!-- signal: cmdb_id, 14827.584-15411.039001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 14827.584-15411.039001 s.
```

<!-- signal: dsName, 14827.584-15411.039001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 14827.584-15411.039001 s.
```

<!-- signal: elapsedTime, 14827.584-15411.039001 s, 254509 values -->
![elapsedTime](signal-528-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 14827.584-15411.039001 s.
```

<!-- signal: id, 14827.584-15411.039001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 14827.584-15411.039001 s.
```

<!-- signal: pid, 14827.584-15411.039001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 14827.584-15411.039001 s.
```

<!-- signal: serviceName, 14827.584-15411.039001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 14827.584-15411.039001 s.
```

<!-- signal: success, 14827.584-15411.039001 s, 254509 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 14827.584-15411.039001 s.
```

<!-- signal: traceId, 14827.584-15411.039001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 14827.584-15411.039001 s.
```

```text
        Source: part 00056
```

<!-- signal: callType, 15411.04-15411.040001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 15411.04-15411.040001 s.
```

<!-- signal: cmdb_id, 15411.04-15411.040001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 15411.04-15411.040001 s.
```

<!-- signal: dsName, 15411.04-15411.040001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 15411.04-15411.040001 s.
```

<!-- signal: elapsedTime, 15411.04-15411.040001 s, 1 values -->
![elapsedTime](signal-537-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 15411.04-15411.040001 s.
```

<!-- signal: id, 15411.04-15411.040001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 15411.04-15411.040001 s.
```

<!-- signal: pid, 15411.04-15411.040001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 15411.04-15411.040001 s.
```

<!-- signal: serviceName, 15411.04-15411.040001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 15411.04-15411.040001 s.
```

<!-- signal: success, 15411.04-15411.040001 s, 1 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 15411.04-15411.040001 s.
```

<!-- signal: traceId, 15411.04-15411.040001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 15411.04-15411.040001 s.
```

```text
        Source: part 00057
```

<!-- signal: callType, 15411.04-15426.744001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 15411.04-15426.744001 s.
```

<!-- signal: cmdb_id, 15411.04-15426.744001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 15411.04-15426.744001 s.
```

<!-- signal: dsName, 15411.04-15426.744001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 15411.04-15426.744001 s.
```

<!-- signal: elapsedTime, 15411.04-15426.744001 s, 7634 values -->
![elapsedTime](signal-546-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 15411.04-15426.744001 s.
```

<!-- signal: id, 15411.04-15426.744001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 15411.04-15426.744001 s.
```

<!-- signal: pid, 15411.04-15426.744001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 15411.04-15426.744001 s.
```

<!-- signal: serviceName, 15411.04-15426.744001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 15411.04-15426.744001 s.
```

<!-- signal: success, 15411.04-15426.744001 s, 7634 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 15411.04-15426.744001 s.
```

<!-- signal: traceId, 15411.04-15426.744001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 15411.04-15426.744001 s.
```

```text
        Source: part 00058
```

<!-- signal: callType, 15426.745-15971.308001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 15426.745-15971.308001 s.
```

<!-- signal: cmdb_id, 15426.745-15971.308001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 15426.745-15971.308001 s.
```

<!-- signal: dsName, 15426.745-15971.308001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 15426.745-15971.308001 s.
```

<!-- signal: elapsedTime, 15426.745-15971.308001 s, 254512 values -->
![elapsedTime](signal-555-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 15426.745-15971.308001 s.
```

<!-- signal: id, 15426.745-15971.308001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 15426.745-15971.308001 s.
```

<!-- signal: pid, 15426.745-15971.308001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 15426.745-15971.308001 s.
```

<!-- signal: serviceName, 15426.745-15971.308001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 15426.745-15971.308001 s.
```

<!-- signal: success, 15426.745-15971.308001 s, 254512 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 15426.745-15971.308001 s.
```

<!-- signal: traceId, 15426.745-15971.308001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 15426.745-15971.308001 s.
```

```text
        Source: part 00059
```

<!-- signal: callType, 15971.308-15982.005001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 15971.308-15982.005001 s.
```

<!-- signal: cmdb_id, 15971.308-15982.005001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 15971.308-15982.005001 s.
```

<!-- signal: dsName, 15971.308-15982.005001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 15971.308-15982.005001 s.
```

<!-- signal: elapsedTime, 15971.308-15982.005001 s, 7632 values -->
![elapsedTime](signal-564-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 15971.308-15982.005001 s.
```

<!-- signal: id, 15971.308-15982.005001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 15971.308-15982.005001 s.
```

<!-- signal: pid, 15971.308-15982.005001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 15971.308-15982.005001 s.
```

<!-- signal: serviceName, 15971.308-15982.005001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 15971.308-15982.005001 s.
```

<!-- signal: success, 15971.308-15982.005001 s, 7632 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 15971.308-15982.005001 s.
```

<!-- signal: traceId, 15971.308-15982.005001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 15971.308-15982.005001 s.
```

```text
        Source: part 00060
```

<!-- signal: callType, 15982.005-16533.353001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 15982.005-16533.353001 s.
```

<!-- signal: cmdb_id, 15982.005-16533.353001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 15982.005-16533.353001 s.
```

<!-- signal: dsName, 15982.005-16533.353001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 15982.005-16533.353001 s.
```

<!-- signal: elapsedTime, 15982.005-16533.353001 s, 254510 values -->
![elapsedTime](signal-573-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 15982.005-16533.353001 s.
```

<!-- signal: id, 15982.005-16533.353001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 15982.005-16533.353001 s.
```

<!-- signal: pid, 15982.005-16533.353001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 15982.005-16533.353001 s.
```

<!-- signal: serviceName, 15982.005-16533.353001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 15982.005-16533.353001 s.
```

<!-- signal: success, 15982.005-16533.353001 s, 254510 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 15982.005-16533.353001 s.
```

<!-- signal: traceId, 15982.005-16533.353001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 15982.005-16533.353001 s.
```

```text
        Source: part 00061
```

<!-- signal: callType, 16533.354-16539.442001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 16533.354-16539.442001 s.
```

<!-- signal: cmdb_id, 16533.354-16539.442001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 16533.354-16539.442001 s.
```

<!-- signal: dsName, 16533.354-16539.442001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 16533.354-16539.442001 s.
```

<!-- signal: elapsedTime, 16533.354-16539.442001 s, 7634 values -->
![elapsedTime](signal-582-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 16533.354-16539.442001 s.
```

<!-- signal: id, 16533.354-16539.442001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 16533.354-16539.442001 s.
```

<!-- signal: pid, 16533.354-16539.442001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 16533.354-16539.442001 s.
```

<!-- signal: serviceName, 16533.354-16539.442001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 16533.354-16539.442001 s.
```

<!-- signal: success, 16533.354-16539.442001 s, 7634 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 16533.354-16539.442001 s.
```

<!-- signal: traceId, 16533.354-16539.442001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 16533.354-16539.442001 s.
```

```text
        Source: part 00062
```

<!-- signal: callType, 16539.442-17056.006001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 16539.442-17056.006001 s.
```

<!-- signal: cmdb_id, 16539.442-17056.006001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 16539.442-17056.006001 s.
```

<!-- signal: dsName, 16539.442-17056.006001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 16539.442-17056.006001 s.
```

<!-- signal: elapsedTime, 16539.442-17056.006001 s, 254510 values -->
![elapsedTime](signal-591-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 16539.442-17056.006001 s.
```

<!-- signal: id, 16539.442-17056.006001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 16539.442-17056.006001 s.
```

<!-- signal: pid, 16539.442-17056.006001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 16539.442-17056.006001 s.
```

<!-- signal: serviceName, 16539.442-17056.006001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 16539.442-17056.006001 s.
```

<!-- signal: success, 16539.442-17056.006001 s, 254510 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 16539.442-17056.006001 s.
```

<!-- signal: traceId, 16539.442-17056.006001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 16539.442-17056.006001 s.
```

```text
        Source: part 00063
```

<!-- signal: callType, 17056.017-17056.017001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 17056.017-17056.017001 s.
```

<!-- signal: cmdb_id, 17056.017-17056.017001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 17056.017-17056.017001 s.
```

<!-- signal: dsName, 17056.017-17056.017001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 17056.017-17056.017001 s.
```

<!-- signal: elapsedTime, 17056.017-17056.017001 s, 1 values -->
![elapsedTime](signal-600-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 17056.017-17056.017001 s.
```

<!-- signal: id, 17056.017-17056.017001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 17056.017-17056.017001 s.
```

<!-- signal: pid, 17056.017-17056.017001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 17056.017-17056.017001 s.
```

<!-- signal: serviceName, 17056.017-17056.017001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 17056.017-17056.017001 s.
```

<!-- signal: success, 17056.017-17056.017001 s, 1 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 17056.017-17056.017001 s.
```

<!-- signal: traceId, 17056.017-17056.017001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 17056.017-17056.017001 s.
```

```text
        Source: part 00064
```

<!-- signal: callType, 17056.017-17065.699001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 17056.017-17065.699001 s.
```

<!-- signal: cmdb_id, 17056.017-17065.699001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 17056.017-17065.699001 s.
```

<!-- signal: dsName, 17056.017-17065.699001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 17056.017-17065.699001 s.
```

<!-- signal: elapsedTime, 17056.017-17065.699001 s, 7633 values -->
![elapsedTime](signal-609-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 17056.017-17065.699001 s.
```

<!-- signal: id, 17056.017-17065.699001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 17056.017-17065.699001 s.
```

<!-- signal: pid, 17056.017-17065.699001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 17056.017-17065.699001 s.
```

<!-- signal: serviceName, 17056.017-17065.699001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 17056.017-17065.699001 s.
```

<!-- signal: success, 17056.017-17065.699001 s, 7633 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 17056.017-17065.699001 s.
```

<!-- signal: traceId, 17056.017-17065.699001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 17056.017-17065.699001 s.
```

```text
        Source: part 00065
```

<!-- signal: callType, 17065.699-17709.786001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 17065.699-17709.786001 s.
```

<!-- signal: cmdb_id, 17065.699-17709.786001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 17065.699-17709.786001 s.
```

<!-- signal: dsName, 17065.699-17709.786001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 17065.699-17709.786001 s.
```

<!-- signal: elapsedTime, 17065.699-17709.786001 s, 254510 values -->
![elapsedTime](signal-618-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 17065.699-17709.786001 s.
```

<!-- signal: id, 17065.699-17709.786001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 17065.699-17709.786001 s.
```

<!-- signal: pid, 17065.699-17709.786001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 17065.699-17709.786001 s.
```

<!-- signal: serviceName, 17065.699-17709.786001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 17065.699-17709.786001 s.
```

<!-- signal: success, 17065.699-17709.786001 s, 254510 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 17065.699-17709.786001 s.
```

<!-- signal: traceId, 17065.699-17709.786001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 17065.699-17709.786001 s.
```

```text
        Source: part 00066
```

<!-- signal: callType, 17709.788-17720.803001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 17709.788-17720.803001 s.
```

<!-- signal: cmdb_id, 17709.788-17720.803001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 17709.788-17720.803001 s.
```

<!-- signal: dsName, 17709.788-17720.803001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 17709.788-17720.803001 s.
```

<!-- signal: elapsedTime, 17709.788-17720.803001 s, 7634 values -->
![elapsedTime](signal-627-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 17709.788-17720.803001 s.
```

<!-- signal: id, 17709.788-17720.803001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 17709.788-17720.803001 s.
```

<!-- signal: pid, 17709.788-17720.803001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 17709.788-17720.803001 s.
```

<!-- signal: serviceName, 17709.788-17720.803001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 17709.788-17720.803001 s.
```

<!-- signal: success, 17709.788-17720.803001 s, 7634 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 17709.788-17720.803001 s.
```

<!-- signal: traceId, 17709.788-17720.803001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 17709.788-17720.803001 s.
```

```text
        Source: part 00067
```

<!-- signal: callType, 17720.809-18203.039001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 17720.809-18203.039001 s.
```

<!-- signal: cmdb_id, 17720.809-18203.039001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 17720.809-18203.039001 s.
```

<!-- signal: dsName, 17720.809-18203.039001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 17720.809-18203.039001 s.
```

<!-- signal: elapsedTime, 17720.809-18203.039001 s, 254511 values -->
![elapsedTime](signal-636-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 17720.809-18203.039001 s.
```

<!-- signal: id, 17720.809-18203.039001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 17720.809-18203.039001 s.
```

<!-- signal: pid, 17720.809-18203.039001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 17720.809-18203.039001 s.
```

<!-- signal: serviceName, 17720.809-18203.039001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 17720.809-18203.039001 s.
```

<!-- signal: success, 17720.809-18203.039001 s, 254511 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 17720.809-18203.039001 s.
```

<!-- signal: traceId, 17720.809-18203.039001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 17720.809-18203.039001 s.
```

```text
        Source: part 00068
```

<!-- signal: callType, 18203.042-18212.179001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 18203.042-18212.179001 s.
```

<!-- signal: cmdb_id, 18203.042-18212.179001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 18203.042-18212.179001 s.
```

<!-- signal: dsName, 18203.042-18212.179001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 18203.042-18212.179001 s.
```

<!-- signal: elapsedTime, 18203.042-18212.179001 s, 7633 values -->
![elapsedTime](signal-645-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 18203.042-18212.179001 s.
```

<!-- signal: id, 18203.042-18212.179001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 18203.042-18212.179001 s.
```

<!-- signal: pid, 18203.042-18212.179001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 18203.042-18212.179001 s.
```

<!-- signal: serviceName, 18203.042-18212.179001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 18203.042-18212.179001 s.
```

<!-- signal: success, 18203.042-18212.179001 s, 7633 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 18203.042-18212.179001 s.
```

<!-- signal: traceId, 18203.042-18212.179001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 18203.042-18212.179001 s.
```

```text
        Source: part 00069
```

<!-- signal: callType, 18212.179-18689.019001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 18212.179-18689.019001 s.
```

<!-- signal: cmdb_id, 18212.179-18689.019001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 18212.179-18689.019001 s.
```

<!-- signal: dsName, 18212.179-18689.019001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 18212.179-18689.019001 s.
```

<!-- signal: elapsedTime, 18212.179-18689.019001 s, 254510 values -->
![elapsedTime](signal-654-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 18212.179-18689.019001 s.
```

<!-- signal: id, 18212.179-18689.019001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 18212.179-18689.019001 s.
```

<!-- signal: pid, 18212.179-18689.019001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 18212.179-18689.019001 s.
```

<!-- signal: serviceName, 18212.179-18689.019001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 18212.179-18689.019001 s.
```

<!-- signal: success, 18212.179-18689.019001 s, 254510 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 18212.179-18689.019001 s.
```

<!-- signal: traceId, 18212.179-18689.019001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 18212.179-18689.019001 s.
```

```text
        Source: part 00070
```

<!-- signal: callType, 18689.021-18697.107001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 18689.021-18697.107001 s.
```

<!-- signal: cmdb_id, 18689.021-18697.107001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 18689.021-18697.107001 s.
```

<!-- signal: dsName, 18689.021-18697.107001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 18689.021-18697.107001 s.
```

<!-- signal: elapsedTime, 18689.021-18697.107001 s, 7634 values -->
![elapsedTime](signal-663-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 18689.021-18697.107001 s.
```

<!-- signal: id, 18689.021-18697.107001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 18689.021-18697.107001 s.
```

<!-- signal: pid, 18689.021-18697.107001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 18689.021-18697.107001 s.
```

<!-- signal: serviceName, 18689.021-18697.107001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 18689.021-18697.107001 s.
```

<!-- signal: success, 18689.021-18697.107001 s, 7634 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 18689.021-18697.107001 s.
```

<!-- signal: traceId, 18689.021-18697.107001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 18689.021-18697.107001 s.
```

```text
        Source: part 00071
```

<!-- signal: callType, 18697.108-19166.743001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 18697.108-19166.743001 s.
```

<!-- signal: cmdb_id, 18697.108-19166.743001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 18697.108-19166.743001 s.
```

<!-- signal: dsName, 18697.108-19166.743001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 18697.108-19166.743001 s.
```

<!-- signal: elapsedTime, 18697.108-19166.743001 s, 254510 values -->
![elapsedTime](signal-672-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 18697.108-19166.743001 s.
```

<!-- signal: id, 18697.108-19166.743001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 18697.108-19166.743001 s.
```

<!-- signal: pid, 18697.108-19166.743001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 18697.108-19166.743001 s.
```

<!-- signal: serviceName, 18697.108-19166.743001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 18697.108-19166.743001 s.
```

<!-- signal: success, 18697.108-19166.743001 s, 254510 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 18697.108-19166.743001 s.
```

<!-- signal: traceId, 18697.108-19166.743001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 18697.108-19166.743001 s.
```

```text
        Source: part 00072
```

<!-- signal: callType, 19166.743-19174.061001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 19166.743-19174.061001 s.
```

<!-- signal: cmdb_id, 19166.743-19174.061001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 19166.743-19174.061001 s.
```

<!-- signal: dsName, 19166.743-19174.061001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 19166.743-19174.061001 s.
```

<!-- signal: elapsedTime, 19166.743-19174.061001 s, 7634 values -->
![elapsedTime](signal-681-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 19166.743-19174.061001 s.
```

<!-- signal: id, 19166.743-19174.061001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 19166.743-19174.061001 s.
```

<!-- signal: pid, 19166.743-19174.061001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 19166.743-19174.061001 s.
```

<!-- signal: serviceName, 19166.743-19174.061001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 19166.743-19174.061001 s.
```

<!-- signal: success, 19166.743-19174.061001 s, 7634 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 19166.743-19174.061001 s.
```

<!-- signal: traceId, 19166.743-19174.061001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 19166.743-19174.061001 s.
```

```text
        Source: part 00073
```

<!-- signal: callType, 19174.061-19872.624001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 19174.061-19872.624001 s.
```

<!-- signal: cmdb_id, 19174.061-19872.624001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 19174.061-19872.624001 s.
```

<!-- signal: dsName, 19174.061-19872.624001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 19174.061-19872.624001 s.
```

<!-- signal: elapsedTime, 19174.061-19872.624001 s, 254512 values -->
![elapsedTime](signal-690-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 19174.061-19872.624001 s.
```

<!-- signal: id, 19174.061-19872.624001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 19174.061-19872.624001 s.
```

<!-- signal: pid, 19174.061-19872.624001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 19174.061-19872.624001 s.
```

<!-- signal: serviceName, 19174.061-19872.624001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 19174.061-19872.624001 s.
```

<!-- signal: success, 19174.061-19872.624001 s, 254512 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 19174.061-19872.624001 s.
```

<!-- signal: traceId, 19174.061-19872.624001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 19174.061-19872.624001 s.
```

```text
        Source: part 00074
```

<!-- signal: callType, 19872.625-19882.927001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 19872.625-19882.927001 s.
```

<!-- signal: cmdb_id, 19872.625-19882.927001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 19872.625-19882.927001 s.
```

<!-- signal: dsName, 19872.625-19882.927001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 19872.625-19882.927001 s.
```

<!-- signal: elapsedTime, 19872.625-19882.927001 s, 7632 values -->
![elapsedTime](signal-699-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 19872.625-19882.927001 s.
```

<!-- signal: id, 19872.625-19882.927001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 19872.625-19882.927001 s.
```

<!-- signal: pid, 19872.625-19882.927001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 19872.625-19882.927001 s.
```

<!-- signal: serviceName, 19872.625-19882.927001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 19872.625-19882.927001 s.
```

<!-- signal: success, 19872.625-19882.927001 s, 7632 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 19872.625-19882.927001 s.
```

<!-- signal: traceId, 19872.625-19882.927001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 19872.625-19882.927001 s.
```

```text
        Source: part 00075
```

<!-- signal: callType, 19882.927-20352.704001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 19882.927-20352.704001 s.
```

<!-- signal: cmdb_id, 19882.927-20352.704001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 19882.927-20352.704001 s.
```

<!-- signal: dsName, 19882.927-20352.704001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 19882.927-20352.704001 s.
```

<!-- signal: elapsedTime, 19882.927-20352.704001 s, 254511 values -->
![elapsedTime](signal-708-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 19882.927-20352.704001 s.
```

<!-- signal: id, 19882.927-20352.704001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 19882.927-20352.704001 s.
```

<!-- signal: pid, 19882.927-20352.704001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 19882.927-20352.704001 s.
```

<!-- signal: serviceName, 19882.927-20352.704001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 19882.927-20352.704001 s.
```

<!-- signal: success, 19882.927-20352.704001 s, 254511 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 19882.927-20352.704001 s.
```

<!-- signal: traceId, 19882.927-20352.704001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 19882.927-20352.704001 s.
```

```text
        Source: part 00076
```

<!-- signal: callType, 20352.705-20362.636001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 20352.705-20362.636001 s.
```

<!-- signal: cmdb_id, 20352.705-20362.636001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 20352.705-20362.636001 s.
```

<!-- signal: dsName, 20352.705-20362.636001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 20352.705-20362.636001 s.
```

<!-- signal: elapsedTime, 20352.705-20362.636001 s, 7633 values -->
![elapsedTime](signal-717-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 20352.705-20362.636001 s.
```

<!-- signal: id, 20352.705-20362.636001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 20352.705-20362.636001 s.
```

<!-- signal: pid, 20352.705-20362.636001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 20352.705-20362.636001 s.
```

<!-- signal: serviceName, 20352.705-20362.636001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 20352.705-20362.636001 s.
```

<!-- signal: success, 20352.705-20362.636001 s, 7633 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 20352.705-20362.636001 s.
```

<!-- signal: traceId, 20352.705-20362.636001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 20352.705-20362.636001 s.
```

```text
        Source: part 00077
```

<!-- signal: callType, 20362.636-20825.670001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 20362.636-20825.670001 s.
```

<!-- signal: cmdb_id, 20362.636-20825.670001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 20362.636-20825.670001 s.
```

<!-- signal: dsName, 20362.636-20825.670001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 20362.636-20825.670001 s.
```

<!-- signal: elapsedTime, 20362.636-20825.670001 s, 254510 values -->
![elapsedTime](signal-726-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 20362.636-20825.670001 s.
```

<!-- signal: id, 20362.636-20825.670001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 20362.636-20825.670001 s.
```

<!-- signal: pid, 20362.636-20825.670001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 20362.636-20825.670001 s.
```

<!-- signal: serviceName, 20362.636-20825.670001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 20362.636-20825.670001 s.
```

<!-- signal: success, 20362.636-20825.670001 s, 254510 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 20362.636-20825.670001 s.
```

<!-- signal: traceId, 20362.636-20825.670001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 20362.636-20825.670001 s.
```

```text
        Source: part 00078
```

<!-- signal: callType, 20825.671-20834.369001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 20825.671-20834.369001 s.
```

<!-- signal: cmdb_id, 20825.671-20834.369001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 20825.671-20834.369001 s.
```

<!-- signal: dsName, 20825.671-20834.369001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 20825.671-20834.369001 s.
```

<!-- signal: elapsedTime, 20825.671-20834.369001 s, 7634 values -->
![elapsedTime](signal-735-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 20825.671-20834.369001 s.
```

<!-- signal: id, 20825.671-20834.369001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 20825.671-20834.369001 s.
```

<!-- signal: pid, 20825.671-20834.369001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 20825.671-20834.369001 s.
```

<!-- signal: serviceName, 20825.671-20834.369001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 20825.671-20834.369001 s.
```

<!-- signal: success, 20825.671-20834.369001 s, 7634 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 20825.671-20834.369001 s.
```

<!-- signal: traceId, 20825.671-20834.369001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 20825.671-20834.369001 s.
```

```text
        Source: part 00079
```

<!-- signal: callType, 20834.37-21304.596001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 20834.37-21304.596001 s.
```

<!-- signal: cmdb_id, 20834.37-21304.596001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 20834.37-21304.596001 s.
```

<!-- signal: dsName, 20834.37-21304.596001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 20834.37-21304.596001 s.
```

<!-- signal: elapsedTime, 20834.37-21304.596001 s, 254511 values -->
![elapsedTime](signal-744-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 20834.37-21304.596001 s.
```

<!-- signal: id, 20834.37-21304.596001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 20834.37-21304.596001 s.
```

<!-- signal: pid, 20834.37-21304.596001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 20834.37-21304.596001 s.
```

<!-- signal: serviceName, 20834.37-21304.596001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 20834.37-21304.596001 s.
```

<!-- signal: success, 20834.37-21304.596001 s, 254511 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 20834.37-21304.596001 s.
```

<!-- signal: traceId, 20834.37-21304.596001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 20834.37-21304.596001 s.
```

```text
        Source: part 00080
```

<!-- signal: callType, 21304.598-21304.598001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 21304.598-21304.598001 s.
```

<!-- signal: cmdb_id, 21304.598-21304.598001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 21304.598-21304.598001 s.
```

<!-- signal: dsName, 21304.598-21304.598001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 21304.598-21304.598001 s.
```

<!-- signal: elapsedTime, 21304.598-21304.598001 s, 1 values -->
![elapsedTime](signal-753-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 21304.598-21304.598001 s.
```

<!-- signal: id, 21304.598-21304.598001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 21304.598-21304.598001 s.
```

<!-- signal: pid, 21304.598-21304.598001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 21304.598-21304.598001 s.
```

<!-- signal: serviceName, 21304.598-21304.598001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 21304.598-21304.598001 s.
```

<!-- signal: success, 21304.598-21304.598001 s, 1 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 21304.598-21304.598001 s.
```

<!-- signal: traceId, 21304.598-21304.598001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 21304.598-21304.598001 s.
```

```text
        Source: part 00081
```

<!-- signal: callType, 21304.599-21321.622001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 21304.599-21321.622001 s.
```

<!-- signal: cmdb_id, 21304.599-21321.622001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 21304.599-21321.622001 s.
```

<!-- signal: dsName, 21304.599-21321.622001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 21304.599-21321.622001 s.
```

<!-- signal: elapsedTime, 21304.599-21321.622001 s, 7632 values -->
![elapsedTime](signal-762-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 21304.599-21321.622001 s.
```

<!-- signal: id, 21304.599-21321.622001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 21304.599-21321.622001 s.
```

<!-- signal: pid, 21304.599-21321.622001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 21304.599-21321.622001 s.
```

<!-- signal: serviceName, 21304.599-21321.622001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 21304.599-21321.622001 s.
```

<!-- signal: success, 21304.599-21321.622001 s, 7632 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 21304.599-21321.622001 s.
```

<!-- signal: traceId, 21304.599-21321.622001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 21304.599-21321.622001 s.
```

```text
        Source: part 00082
```

<!-- signal: callType, 21321.624-21599.942001 s, 84757 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 21321.624-21599.942001 s.
```

<!-- signal: cmdb_id, 21321.624-21599.942001 s, 84757 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 21321.624-21599.942001 s.
```

<!-- signal: dsName, 21321.624-21599.942001 s, 84757 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 21321.624-21599.942001 s.
```

<!-- signal: elapsedTime, 21321.624-21599.942001 s, 84757 values -->
![elapsedTime](signal-771-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 21321.624-21599.942001 s.
```

<!-- signal: id, 21321.624-21599.942001 s, 84757 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 21321.624-21599.942001 s.
```

<!-- signal: pid, 21321.624-21599.942001 s, 84757 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 21321.624-21599.942001 s.
```

<!-- signal: serviceName, 21321.624-21599.942001 s, 84757 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 21321.624-21599.942001 s.
```

<!-- signal: success, 21321.624-21599.942001 s, 84757 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 21321.624-21599.942001 s.
```

<!-- signal: traceId, 21321.624-21599.942001 s, 84757 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 21321.624-21599.942001 s.
```

```text
During the specified time range of May 23, 2020, from 00:30 to 01:00, the system experienced one failure. The exact component affected and the reason for this failure are unknown. Please identify the root cause component and the root cause reason.
```

## Target

```text
{"1":{"root cause component":"db_003","root cause reason":"db connection limit"}}
```
