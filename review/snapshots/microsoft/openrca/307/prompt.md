# microsoft/openrca@1.0.0 · Task 307 · AnswerTask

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
  incident_window (Thirty-minute incident interval stated in the source question.) (7200-9000 s)
  Source: metrics
    Source: metric_app.csv
      Source: serviceName=osb_001
        Source: part 00000
```

<!-- signal: avg_time, 0-21540.000001 s, 378 values -->
![avg_time](signal-1-avg_time.svg)

```text
          Channel avg_time: OpenRCA metric_app avg_time, 0-21540.000001 s.
```

<!-- signal: num, 0-21540.000001 s, 378 values -->
![num](signal-2-num.svg)

```text
          Channel num: OpenRCA metric_app num, 0-21540.000001 s.
```

<!-- signal: succee_num, 0-21540.000001 s, 378 values -->
![succee_num](signal-3-succee_num.svg)

```text
          Channel succee_num: OpenRCA metric_app succee_num, 0-21540.000001 s.
```

<!-- signal: succee_rate, 0-21540.000001 s, 378 values -->
![succee_rate](signal-4-succee_rate.svg)

```text
          Channel succee_rate: OpenRCA metric_app succee_rate, 0-21540.000001 s.
```

```text
    Source: metric_container.csv
      Source: all rows
        Source: part 00000
```

<!-- signal: bomc_id, 1-21591.000001 s, 24363 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel bomc_id: OpenRCA metric_container bomc_id, 1-21591.000001 s.
```

<!-- signal: cmdb_id, 1-21591.000001 s, 24363 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_container cmdb_id, 1-21591.000001 s.
```

<!-- signal: itemid, 1-21591.000001 s, 24363 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel itemid: OpenRCA metric_container itemid, 1-21591.000001 s.
```

<!-- signal: name, 1-21591.000001 s, 24363 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel name: OpenRCA metric_container name, 1-21591.000001 s.
```

<!-- signal: value, 1-21591.000001 s, 24363 values -->
![value](signal-9-value.svg)

```text
          Channel value: OpenRCA metric_container value, 1-21591.000001 s.
```

```text
    Source: metric_middleware.csv
      Source: all rows
        Source: part 00000
```

<!-- signal: bomc_id, 2-21597.000001 s, 95028 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel bomc_id: OpenRCA metric_middleware bomc_id, 2-21597.000001 s.
```

<!-- signal: cmdb_id, 2-21597.000001 s, 95028 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_middleware cmdb_id, 2-21597.000001 s.
```

<!-- signal: itemid, 2-21597.000001 s, 95028 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel itemid: OpenRCA metric_middleware itemid, 2-21597.000001 s.
```

<!-- signal: name, 2-21597.000001 s, 95028 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel name: OpenRCA metric_middleware name, 2-21597.000001 s.
```

<!-- signal: value, 2-21597.000001 s, 95028 values -->
![value](signal-14-value.svg)

```text
          Channel value: OpenRCA metric_middleware value, 2-21597.000001 s.
```

```text
    Source: metric_node.csv
      Source: all rows
        Source: part 00000
```

<!-- signal: bomc_id, 0-18652.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel bomc_id: OpenRCA metric_node bomc_id, 0-18652.000001 s.
```

<!-- signal: cmdb_id, 0-18652.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_node cmdb_id, 0-18652.000001 s.
```

<!-- signal: itemid, 0-18652.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel itemid: OpenRCA metric_node itemid, 0-18652.000001 s.
```

<!-- signal: name, 0-18652.000001 s, 262144 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel name: OpenRCA metric_node name, 0-18652.000001 s.
```

<!-- signal: value, 0-18652.000001 s, 262144 values -->
![value](signal-19-value.svg)

```text
          Channel value: OpenRCA metric_node value, 0-18652.000001 s.
```

```text
        Source: part 00001
```

<!-- signal: bomc_id, 18652-21599.000001 s, 41435 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel bomc_id: OpenRCA metric_node bomc_id, 18652-21599.000001 s.
```

<!-- signal: cmdb_id, 18652-21599.000001 s, 41435 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_node cmdb_id, 18652-21599.000001 s.
```

<!-- signal: itemid, 18652-21599.000001 s, 41435 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel itemid: OpenRCA metric_node itemid, 18652-21599.000001 s.
```

<!-- signal: name, 18652-21599.000001 s, 41435 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel name: OpenRCA metric_node name, 18652-21599.000001 s.
```

<!-- signal: value, 18652-21599.000001 s, 41435 values -->
![value](signal-24-value.svg)

```text
          Channel value: OpenRCA metric_node value, 18652-21599.000001 s.
```

```text
    Source: metric_service.csv
      Source: all rows
        Source: part 00000
```

<!-- signal: bomc_id, 0-21599.000001 s, 172616 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel bomc_id: OpenRCA metric_service bomc_id, 0-21599.000001 s.
```

<!-- signal: cmdb_id, 0-21599.000001 s, 172616 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA metric_service cmdb_id, 0-21599.000001 s.
```

<!-- signal: itemid, 0-21599.000001 s, 172616 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel itemid: OpenRCA metric_service itemid, 0-21599.000001 s.
```

<!-- signal: name, 0-21599.000001 s, 172616 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel name: OpenRCA metric_service name, 0-21599.000001 s.
```

<!-- signal: value, 0-21599.000001 s, 172616 values -->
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

<!-- signal: callType, 0.034-727.553001 s, 254508 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 0.034-727.553001 s.
```

<!-- signal: cmdb_id, 0.034-727.553001 s, 254508 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 0.034-727.553001 s.
```

<!-- signal: dsName, 0.034-727.553001 s, 254508 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 0.034-727.553001 s.
```

<!-- signal: elapsedTime, 0.034-727.553001 s, 254508 values -->
![elapsedTime](signal-33-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 0.034-727.553001 s.
```

<!-- signal: id, 0.034-727.553001 s, 254508 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 0.034-727.553001 s.
```

<!-- signal: pid, 0.034-727.553001 s, 254508 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 0.034-727.553001 s.
```

<!-- signal: serviceName, 0.034-727.553001 s, 254508 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 0.034-727.553001 s.
```

<!-- signal: success, 0.034-727.553001 s, 254508 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 0.034-727.553001 s.
```

<!-- signal: traceId, 0.034-727.553001 s, 254508 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 0.034-727.553001 s.
```

```text
        Source: part 00001
```

<!-- signal: callType, 727.558-735.517001 s, 7636 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 727.558-735.517001 s.
```

<!-- signal: cmdb_id, 727.558-735.517001 s, 7636 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 727.558-735.517001 s.
```

<!-- signal: dsName, 727.558-735.517001 s, 7636 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 727.558-735.517001 s.
```

<!-- signal: elapsedTime, 727.558-735.517001 s, 7636 values -->
![elapsedTime](signal-42-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 727.558-735.517001 s.
```

<!-- signal: id, 727.558-735.517001 s, 7636 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 727.558-735.517001 s.
```

<!-- signal: pid, 727.558-735.517001 s, 7636 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 727.558-735.517001 s.
```

<!-- signal: serviceName, 727.558-735.517001 s, 7636 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 727.558-735.517001 s.
```

<!-- signal: success, 727.558-735.517001 s, 7636 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 727.558-735.517001 s.
```

<!-- signal: traceId, 727.558-735.517001 s, 7636 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 727.558-735.517001 s.
```

```text
        Source: part 00002
```

<!-- signal: callType, 735.518-1386.204001 s, 254507 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 735.518-1386.204001 s.
```

<!-- signal: cmdb_id, 735.518-1386.204001 s, 254507 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 735.518-1386.204001 s.
```

<!-- signal: dsName, 735.518-1386.204001 s, 254507 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 735.518-1386.204001 s.
```

<!-- signal: elapsedTime, 735.518-1386.204001 s, 254507 values -->
![elapsedTime](signal-51-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 735.518-1386.204001 s.
```

<!-- signal: id, 735.518-1386.204001 s, 254507 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 735.518-1386.204001 s.
```

<!-- signal: pid, 735.518-1386.204001 s, 254507 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 735.518-1386.204001 s.
```

<!-- signal: serviceName, 735.518-1386.204001 s, 254507 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 735.518-1386.204001 s.
```

<!-- signal: success, 735.518-1386.204001 s, 254507 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 735.518-1386.204001 s.
```

<!-- signal: traceId, 735.518-1386.204001 s, 254507 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 735.518-1386.204001 s.
```

```text
        Source: part 00003
```

<!-- signal: callType, 1386.207-1393.391001 s, 7637 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 1386.207-1393.391001 s.
```

<!-- signal: cmdb_id, 1386.207-1393.391001 s, 7637 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 1386.207-1393.391001 s.
```

<!-- signal: dsName, 1386.207-1393.391001 s, 7637 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 1386.207-1393.391001 s.
```

<!-- signal: elapsedTime, 1386.207-1393.391001 s, 7637 values -->
![elapsedTime](signal-60-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 1386.207-1393.391001 s.
```

<!-- signal: id, 1386.207-1393.391001 s, 7637 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 1386.207-1393.391001 s.
```

<!-- signal: pid, 1386.207-1393.391001 s, 7637 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 1386.207-1393.391001 s.
```

<!-- signal: serviceName, 1386.207-1393.391001 s, 7637 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 1386.207-1393.391001 s.
```

<!-- signal: success, 1386.207-1393.391001 s, 7637 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 1386.207-1393.391001 s.
```

<!-- signal: traceId, 1386.207-1393.391001 s, 7637 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 1386.207-1393.391001 s.
```

```text
        Source: part 00004
```

<!-- signal: callType, 1393.392-1984.353001 s, 254505 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 1393.392-1984.353001 s.
```

<!-- signal: cmdb_id, 1393.392-1984.353001 s, 254505 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 1393.392-1984.353001 s.
```

<!-- signal: dsName, 1393.392-1984.353001 s, 254505 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 1393.392-1984.353001 s.
```

<!-- signal: elapsedTime, 1393.392-1984.353001 s, 254505 values -->
![elapsedTime](signal-69-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 1393.392-1984.353001 s.
```

<!-- signal: id, 1393.392-1984.353001 s, 254505 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 1393.392-1984.353001 s.
```

<!-- signal: pid, 1393.392-1984.353001 s, 254505 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 1393.392-1984.353001 s.
```

<!-- signal: serviceName, 1393.392-1984.353001 s, 254505 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 1393.392-1984.353001 s.
```

<!-- signal: success, 1393.392-1984.353001 s, 254505 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 1393.392-1984.353001 s.
```

<!-- signal: traceId, 1393.392-1984.353001 s, 254505 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 1393.392-1984.353001 s.
```

```text
        Source: part 00005
```

<!-- signal: callType, 1984.354-1994.749001 s, 7639 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 1984.354-1994.749001 s.
```

<!-- signal: cmdb_id, 1984.354-1994.749001 s, 7639 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 1984.354-1994.749001 s.
```

<!-- signal: dsName, 1984.354-1994.749001 s, 7639 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 1984.354-1994.749001 s.
```

<!-- signal: elapsedTime, 1984.354-1994.749001 s, 7639 values -->
![elapsedTime](signal-78-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 1984.354-1994.749001 s.
```

<!-- signal: id, 1984.354-1994.749001 s, 7639 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 1984.354-1994.749001 s.
```

<!-- signal: pid, 1984.354-1994.749001 s, 7639 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 1984.354-1994.749001 s.
```

<!-- signal: serviceName, 1984.354-1994.749001 s, 7639 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 1984.354-1994.749001 s.
```

<!-- signal: success, 1984.354-1994.749001 s, 7639 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 1984.354-1994.749001 s.
```

<!-- signal: traceId, 1984.354-1994.749001 s, 7639 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 1984.354-1994.749001 s.
```

```text
        Source: part 00006
```

<!-- signal: callType, 1994.749-2535.565001 s, 254508 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 1994.749-2535.565001 s.
```

<!-- signal: cmdb_id, 1994.749-2535.565001 s, 254508 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 1994.749-2535.565001 s.
```

<!-- signal: dsName, 1994.749-2535.565001 s, 254508 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 1994.749-2535.565001 s.
```

<!-- signal: elapsedTime, 1994.749-2535.565001 s, 254508 values -->
![elapsedTime](signal-87-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 1994.749-2535.565001 s.
```

<!-- signal: id, 1994.749-2535.565001 s, 254508 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 1994.749-2535.565001 s.
```

<!-- signal: pid, 1994.749-2535.565001 s, 254508 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 1994.749-2535.565001 s.
```

<!-- signal: serviceName, 1994.749-2535.565001 s, 254508 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 1994.749-2535.565001 s.
```

<!-- signal: success, 1994.749-2535.565001 s, 254508 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 1994.749-2535.565001 s.
```

<!-- signal: traceId, 1994.749-2535.565001 s, 254508 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 1994.749-2535.565001 s.
```

```text
        Source: part 00007
```

<!-- signal: callType, 2535.565-2544.834001 s, 7636 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 2535.565-2544.834001 s.
```

<!-- signal: cmdb_id, 2535.565-2544.834001 s, 7636 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 2535.565-2544.834001 s.
```

<!-- signal: dsName, 2535.565-2544.834001 s, 7636 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 2535.565-2544.834001 s.
```

<!-- signal: elapsedTime, 2535.565-2544.834001 s, 7636 values -->
![elapsedTime](signal-96-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 2535.565-2544.834001 s.
```

<!-- signal: id, 2535.565-2544.834001 s, 7636 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 2535.565-2544.834001 s.
```

<!-- signal: pid, 2535.565-2544.834001 s, 7636 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 2535.565-2544.834001 s.
```

<!-- signal: serviceName, 2535.565-2544.834001 s, 7636 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 2535.565-2544.834001 s.
```

<!-- signal: success, 2535.565-2544.834001 s, 7636 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 2535.565-2544.834001 s.
```

<!-- signal: traceId, 2535.565-2544.834001 s, 7636 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 2535.565-2544.834001 s.
```

```text
        Source: part 00008
```

<!-- signal: callType, 2544.835-3073.662001 s, 254504 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 2544.835-3073.662001 s.
```

<!-- signal: cmdb_id, 2544.835-3073.662001 s, 254504 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 2544.835-3073.662001 s.
```

<!-- signal: dsName, 2544.835-3073.662001 s, 254504 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 2544.835-3073.662001 s.
```

<!-- signal: elapsedTime, 2544.835-3073.662001 s, 254504 values -->
![elapsedTime](signal-105-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 2544.835-3073.662001 s.
```

<!-- signal: id, 2544.835-3073.662001 s, 254504 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 2544.835-3073.662001 s.
```

<!-- signal: pid, 2544.835-3073.662001 s, 254504 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 2544.835-3073.662001 s.
```

<!-- signal: serviceName, 2544.835-3073.662001 s, 254504 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 2544.835-3073.662001 s.
```

<!-- signal: success, 2544.835-3073.662001 s, 254504 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 2544.835-3073.662001 s.
```

<!-- signal: traceId, 2544.835-3073.662001 s, 254504 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 2544.835-3073.662001 s.
```

```text
        Source: part 00009
```

<!-- signal: callType, 3073.663-3073.664001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 3073.663-3073.664001 s.
```

<!-- signal: cmdb_id, 3073.663-3073.664001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 3073.663-3073.664001 s.
```

<!-- signal: dsName, 3073.663-3073.664001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 3073.663-3073.664001 s.
```

<!-- signal: elapsedTime, 3073.663-3073.664001 s, 2 values -->
![elapsedTime](signal-114-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 3073.663-3073.664001 s.
```

<!-- signal: id, 3073.663-3073.664001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 3073.663-3073.664001 s.
```

<!-- signal: pid, 3073.663-3073.664001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 3073.663-3073.664001 s.
```

<!-- signal: serviceName, 3073.663-3073.664001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 3073.663-3073.664001 s.
```

<!-- signal: success, 3073.663-3073.664001 s, 2 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 3073.663-3073.664001 s.
```

<!-- signal: traceId, 3073.663-3073.664001 s, 2 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 3073.663-3073.664001 s.
```

```text
        Source: part 00010
```

<!-- signal: callType, 3073.665-3082.520001 s, 7638 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 3073.665-3082.520001 s.
```

<!-- signal: cmdb_id, 3073.665-3082.520001 s, 7638 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 3073.665-3082.520001 s.
```

<!-- signal: dsName, 3073.665-3082.520001 s, 7638 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 3073.665-3082.520001 s.
```

<!-- signal: elapsedTime, 3073.665-3082.520001 s, 7638 values -->
![elapsedTime](signal-123-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 3073.665-3082.520001 s.
```

<!-- signal: id, 3073.665-3082.520001 s, 7638 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 3073.665-3082.520001 s.
```

<!-- signal: pid, 3073.665-3082.520001 s, 7638 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 3073.665-3082.520001 s.
```

<!-- signal: serviceName, 3073.665-3082.520001 s, 7638 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 3073.665-3082.520001 s.
```

<!-- signal: success, 3073.665-3082.520001 s, 7638 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 3073.665-3082.520001 s.
```

<!-- signal: traceId, 3073.665-3082.520001 s, 7638 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 3073.665-3082.520001 s.
```

```text
        Source: part 00011
```

<!-- signal: callType, 3082.52-3612.356001 s, 254507 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 3082.52-3612.356001 s.
```

<!-- signal: cmdb_id, 3082.52-3612.356001 s, 254507 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 3082.52-3612.356001 s.
```

<!-- signal: dsName, 3082.52-3612.356001 s, 254507 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 3082.52-3612.356001 s.
```

<!-- signal: elapsedTime, 3082.52-3612.356001 s, 254507 values -->
![elapsedTime](signal-132-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 3082.52-3612.356001 s.
```

<!-- signal: id, 3082.52-3612.356001 s, 254507 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 3082.52-3612.356001 s.
```

<!-- signal: pid, 3082.52-3612.356001 s, 254507 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 3082.52-3612.356001 s.
```

<!-- signal: serviceName, 3082.52-3612.356001 s, 254507 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 3082.52-3612.356001 s.
```

<!-- signal: success, 3082.52-3612.356001 s, 254507 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 3082.52-3612.356001 s.
```

<!-- signal: traceId, 3082.52-3612.356001 s, 254507 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 3082.52-3612.356001 s.
```

```text
        Source: part 00012
```

<!-- signal: callType, 3612.356-3619.908001 s, 7637 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 3612.356-3619.908001 s.
```

<!-- signal: cmdb_id, 3612.356-3619.908001 s, 7637 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 3612.356-3619.908001 s.
```

<!-- signal: dsName, 3612.356-3619.908001 s, 7637 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 3612.356-3619.908001 s.
```

<!-- signal: elapsedTime, 3612.356-3619.908001 s, 7637 values -->
![elapsedTime](signal-141-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 3612.356-3619.908001 s.
```

<!-- signal: id, 3612.356-3619.908001 s, 7637 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 3612.356-3619.908001 s.
```

<!-- signal: pid, 3612.356-3619.908001 s, 7637 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 3612.356-3619.908001 s.
```

<!-- signal: serviceName, 3612.356-3619.908001 s, 7637 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 3612.356-3619.908001 s.
```

<!-- signal: success, 3612.356-3619.908001 s, 7637 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 3612.356-3619.908001 s.
```

<!-- signal: traceId, 3612.356-3619.908001 s, 7637 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 3612.356-3619.908001 s.
```

```text
        Source: part 00013
```

<!-- signal: callType, 3619.908-4146.306001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 3619.908-4146.306001 s.
```

<!-- signal: cmdb_id, 3619.908-4146.306001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 3619.908-4146.306001 s.
```

<!-- signal: dsName, 3619.908-4146.306001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 3619.908-4146.306001 s.
```

<!-- signal: elapsedTime, 3619.908-4146.306001 s, 254511 values -->
![elapsedTime](signal-150-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 3619.908-4146.306001 s.
```

<!-- signal: id, 3619.908-4146.306001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 3619.908-4146.306001 s.
```

<!-- signal: pid, 3619.908-4146.306001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 3619.908-4146.306001 s.
```

<!-- signal: serviceName, 3619.908-4146.306001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 3619.908-4146.306001 s.
```

<!-- signal: success, 3619.908-4146.306001 s, 254511 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 3619.908-4146.306001 s.
```

<!-- signal: traceId, 3619.908-4146.306001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 3619.908-4146.306001 s.
```

```text
        Source: part 00014
```

<!-- signal: callType, 4146.307-4153.554001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 4146.307-4153.554001 s.
```

<!-- signal: cmdb_id, 4146.307-4153.554001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 4146.307-4153.554001 s.
```

<!-- signal: dsName, 4146.307-4153.554001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 4146.307-4153.554001 s.
```

<!-- signal: elapsedTime, 4146.307-4153.554001 s, 7633 values -->
![elapsedTime](signal-159-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 4146.307-4153.554001 s.
```

<!-- signal: id, 4146.307-4153.554001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 4146.307-4153.554001 s.
```

<!-- signal: pid, 4146.307-4153.554001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 4146.307-4153.554001 s.
```

<!-- signal: serviceName, 4146.307-4153.554001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 4146.307-4153.554001 s.
```

<!-- signal: success, 4146.307-4153.554001 s, 7633 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 4146.307-4153.554001 s.
```

<!-- signal: traceId, 4146.307-4153.554001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 4146.307-4153.554001 s.
```

```text
        Source: part 00015
```

<!-- signal: callType, 4153.555-4645.694001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 4153.555-4645.694001 s.
```

<!-- signal: cmdb_id, 4153.555-4645.694001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 4153.555-4645.694001 s.
```

<!-- signal: dsName, 4153.555-4645.694001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 4153.555-4645.694001 s.
```

<!-- signal: elapsedTime, 4153.555-4645.694001 s, 254511 values -->
![elapsedTime](signal-168-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 4153.555-4645.694001 s.
```

<!-- signal: id, 4153.555-4645.694001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 4153.555-4645.694001 s.
```

<!-- signal: pid, 4153.555-4645.694001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 4153.555-4645.694001 s.
```

<!-- signal: serviceName, 4153.555-4645.694001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 4153.555-4645.694001 s.
```

<!-- signal: success, 4153.555-4645.694001 s, 254511 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 4153.555-4645.694001 s.
```

<!-- signal: traceId, 4153.555-4645.694001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 4153.555-4645.694001 s.
```

```text
        Source: part 00016
```

<!-- signal: callType, 4645.694-4652.819001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 4645.694-4652.819001 s.
```

<!-- signal: cmdb_id, 4645.694-4652.819001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 4645.694-4652.819001 s.
```

<!-- signal: dsName, 4645.694-4652.819001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 4645.694-4652.819001 s.
```

<!-- signal: elapsedTime, 4645.694-4652.819001 s, 7633 values -->
![elapsedTime](signal-177-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 4645.694-4652.819001 s.
```

<!-- signal: id, 4645.694-4652.819001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 4645.694-4652.819001 s.
```

<!-- signal: pid, 4645.694-4652.819001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 4645.694-4652.819001 s.
```

<!-- signal: serviceName, 4645.694-4652.819001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 4645.694-4652.819001 s.
```

<!-- signal: success, 4645.694-4652.819001 s, 7633 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 4645.694-4652.819001 s.
```

<!-- signal: traceId, 4645.694-4652.819001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 4645.694-4652.819001 s.
```

```text
        Source: part 00017
```

<!-- signal: callType, 4652.82-5170.395001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 4652.82-5170.395001 s.
```

<!-- signal: cmdb_id, 4652.82-5170.395001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 4652.82-5170.395001 s.
```

<!-- signal: dsName, 4652.82-5170.395001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 4652.82-5170.395001 s.
```

<!-- signal: elapsedTime, 4652.82-5170.395001 s, 254510 values -->
![elapsedTime](signal-186-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 4652.82-5170.395001 s.
```

<!-- signal: id, 4652.82-5170.395001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 4652.82-5170.395001 s.
```

<!-- signal: pid, 4652.82-5170.395001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 4652.82-5170.395001 s.
```

<!-- signal: serviceName, 4652.82-5170.395001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 4652.82-5170.395001 s.
```

<!-- signal: success, 4652.82-5170.395001 s, 254510 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 4652.82-5170.395001 s.
```

<!-- signal: traceId, 4652.82-5170.395001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 4652.82-5170.395001 s.
```

```text
        Source: part 00018
```

<!-- signal: callType, 5170.396-5177.296001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 5170.396-5177.296001 s.
```

<!-- signal: cmdb_id, 5170.396-5177.296001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 5170.396-5177.296001 s.
```

<!-- signal: dsName, 5170.396-5177.296001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 5170.396-5177.296001 s.
```

<!-- signal: elapsedTime, 5170.396-5177.296001 s, 7634 values -->
![elapsedTime](signal-195-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 5170.396-5177.296001 s.
```

<!-- signal: id, 5170.396-5177.296001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 5170.396-5177.296001 s.
```

<!-- signal: pid, 5170.396-5177.296001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 5170.396-5177.296001 s.
```

<!-- signal: serviceName, 5170.396-5177.296001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 5170.396-5177.296001 s.
```

<!-- signal: success, 5170.396-5177.296001 s, 7634 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 5170.396-5177.296001 s.
```

<!-- signal: traceId, 5170.396-5177.296001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 5170.396-5177.296001 s.
```

```text
        Source: part 00019
```

<!-- signal: callType, 5177.296-5671.065001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 5177.296-5671.065001 s.
```

<!-- signal: cmdb_id, 5177.296-5671.065001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 5177.296-5671.065001 s.
```

<!-- signal: dsName, 5177.296-5671.065001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 5177.296-5671.065001 s.
```

<!-- signal: elapsedTime, 5177.296-5671.065001 s, 254511 values -->
![elapsedTime](signal-204-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 5177.296-5671.065001 s.
```

<!-- signal: id, 5177.296-5671.065001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 5177.296-5671.065001 s.
```

<!-- signal: pid, 5177.296-5671.065001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 5177.296-5671.065001 s.
```

<!-- signal: serviceName, 5177.296-5671.065001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 5177.296-5671.065001 s.
```

<!-- signal: success, 5177.296-5671.065001 s, 254511 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 5177.296-5671.065001 s.
```

<!-- signal: traceId, 5177.296-5671.065001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 5177.296-5671.065001 s.
```

```text
        Source: part 00020
```

<!-- signal: callType, 5671.066-5710.950001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 5671.066-5710.950001 s.
```

<!-- signal: cmdb_id, 5671.066-5710.950001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 5671.066-5710.950001 s.
```

<!-- signal: dsName, 5671.066-5710.950001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 5671.066-5710.950001 s.
```

<!-- signal: elapsedTime, 5671.066-5710.950001 s, 7633 values -->
![elapsedTime](signal-213-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 5671.066-5710.950001 s.
```

<!-- signal: id, 5671.066-5710.950001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 5671.066-5710.950001 s.
```

<!-- signal: pid, 5671.066-5710.950001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 5671.066-5710.950001 s.
```

<!-- signal: serviceName, 5671.066-5710.950001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 5671.066-5710.950001 s.
```

<!-- signal: success, 5671.066-5710.950001 s, 7633 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 5671.066-5710.950001 s.
```

<!-- signal: traceId, 5671.066-5710.950001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 5671.066-5710.950001 s.
```

```text
        Source: part 00021
```

<!-- signal: callType, 5710.951-6194.495001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 5710.951-6194.495001 s.
```

<!-- signal: cmdb_id, 5710.951-6194.495001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 5710.951-6194.495001 s.
```

<!-- signal: dsName, 5710.951-6194.495001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 5710.951-6194.495001 s.
```

<!-- signal: elapsedTime, 5710.951-6194.495001 s, 254511 values -->
![elapsedTime](signal-222-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 5710.951-6194.495001 s.
```

<!-- signal: id, 5710.951-6194.495001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 5710.951-6194.495001 s.
```

<!-- signal: pid, 5710.951-6194.495001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 5710.951-6194.495001 s.
```

<!-- signal: serviceName, 5710.951-6194.495001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 5710.951-6194.495001 s.
```

<!-- signal: success, 5710.951-6194.495001 s, 254511 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 5710.951-6194.495001 s.
```

<!-- signal: traceId, 5710.951-6194.495001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 5710.951-6194.495001 s.
```

```text
        Source: part 00022
```

<!-- signal: callType, 6194.496-6203.330001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 6194.496-6203.330001 s.
```

<!-- signal: cmdb_id, 6194.496-6203.330001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 6194.496-6203.330001 s.
```

<!-- signal: dsName, 6194.496-6203.330001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 6194.496-6203.330001 s.
```

<!-- signal: elapsedTime, 6194.496-6203.330001 s, 7633 values -->
![elapsedTime](signal-231-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 6194.496-6203.330001 s.
```

<!-- signal: id, 6194.496-6203.330001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 6194.496-6203.330001 s.
```

<!-- signal: pid, 6194.496-6203.330001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 6194.496-6203.330001 s.
```

<!-- signal: serviceName, 6194.496-6203.330001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 6194.496-6203.330001 s.
```

<!-- signal: success, 6194.496-6203.330001 s, 7633 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 6194.496-6203.330001 s.
```

<!-- signal: traceId, 6194.496-6203.330001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 6194.496-6203.330001 s.
```

```text
        Source: part 00023
```

<!-- signal: callType, 6203.331-6692.219001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 6203.331-6692.219001 s.
```

<!-- signal: cmdb_id, 6203.331-6692.219001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 6203.331-6692.219001 s.
```

<!-- signal: dsName, 6203.331-6692.219001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 6203.331-6692.219001 s.
```

<!-- signal: elapsedTime, 6203.331-6692.219001 s, 254511 values -->
![elapsedTime](signal-240-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 6203.331-6692.219001 s.
```

<!-- signal: id, 6203.331-6692.219001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 6203.331-6692.219001 s.
```

<!-- signal: pid, 6203.331-6692.219001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 6203.331-6692.219001 s.
```

<!-- signal: serviceName, 6203.331-6692.219001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 6203.331-6692.219001 s.
```

<!-- signal: success, 6203.331-6692.219001 s, 254511 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 6203.331-6692.219001 s.
```

<!-- signal: traceId, 6203.331-6692.219001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 6203.331-6692.219001 s.
```

```text
        Source: part 00024
```

<!-- signal: callType, 6692.22-6728.048001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 6692.22-6728.048001 s.
```

<!-- signal: cmdb_id, 6692.22-6728.048001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 6692.22-6728.048001 s.
```

<!-- signal: dsName, 6692.22-6728.048001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 6692.22-6728.048001 s.
```

<!-- signal: elapsedTime, 6692.22-6728.048001 s, 7633 values -->
![elapsedTime](signal-249-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 6692.22-6728.048001 s.
```

<!-- signal: id, 6692.22-6728.048001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 6692.22-6728.048001 s.
```

<!-- signal: pid, 6692.22-6728.048001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 6692.22-6728.048001 s.
```

<!-- signal: serviceName, 6692.22-6728.048001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 6692.22-6728.048001 s.
```

<!-- signal: success, 6692.22-6728.048001 s, 7633 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 6692.22-6728.048001 s.
```

<!-- signal: traceId, 6692.22-6728.048001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 6692.22-6728.048001 s.
```

```text
        Source: part 00025
```

<!-- signal: callType, 6728.048-7212.160001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 6728.048-7212.160001 s.
```

<!-- signal: cmdb_id, 6728.048-7212.160001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 6728.048-7212.160001 s.
```

<!-- signal: dsName, 6728.048-7212.160001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 6728.048-7212.160001 s.
```

<!-- signal: elapsedTime, 6728.048-7212.160001 s, 254510 values -->
![elapsedTime](signal-258-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 6728.048-7212.160001 s.
```

<!-- signal: id, 6728.048-7212.160001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 6728.048-7212.160001 s.
```

<!-- signal: pid, 6728.048-7212.160001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 6728.048-7212.160001 s.
```

<!-- signal: serviceName, 6728.048-7212.160001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 6728.048-7212.160001 s.
```

<!-- signal: success, 6728.048-7212.160001 s, 254510 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 6728.048-7212.160001 s.
```

<!-- signal: traceId, 6728.048-7212.160001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 6728.048-7212.160001 s.
```

```text
        Source: part 00026
```

<!-- signal: callType, 7212.162-7212.162001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 7212.162-7212.162001 s.
```

<!-- signal: cmdb_id, 7212.162-7212.162001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 7212.162-7212.162001 s.
```

<!-- signal: dsName, 7212.162-7212.162001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 7212.162-7212.162001 s.
```

<!-- signal: elapsedTime, 7212.162-7212.162001 s, 1 values -->
![elapsedTime](signal-267-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 7212.162-7212.162001 s.
```

<!-- signal: id, 7212.162-7212.162001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 7212.162-7212.162001 s.
```

<!-- signal: pid, 7212.162-7212.162001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 7212.162-7212.162001 s.
```

<!-- signal: serviceName, 7212.162-7212.162001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 7212.162-7212.162001 s.
```

<!-- signal: success, 7212.162-7212.162001 s, 1 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 7212.162-7212.162001 s.
```

<!-- signal: traceId, 7212.162-7212.162001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 7212.162-7212.162001 s.
```

```text
        Source: part 00027
```

<!-- signal: callType, 7212.162-7219.360001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 7212.162-7219.360001 s.
```

<!-- signal: cmdb_id, 7212.162-7219.360001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 7212.162-7219.360001 s.
```

<!-- signal: dsName, 7212.162-7219.360001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 7212.162-7219.360001 s.
```

<!-- signal: elapsedTime, 7212.162-7219.360001 s, 7633 values -->
![elapsedTime](signal-276-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 7212.162-7219.360001 s.
```

<!-- signal: id, 7212.162-7219.360001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 7212.162-7219.360001 s.
```

<!-- signal: pid, 7212.162-7219.360001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 7212.162-7219.360001 s.
```

<!-- signal: serviceName, 7212.162-7219.360001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 7212.162-7219.360001 s.
```

<!-- signal: success, 7212.162-7219.360001 s, 7633 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 7212.162-7219.360001 s.
```

<!-- signal: traceId, 7212.162-7219.360001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 7212.162-7219.360001 s.
```

```text
        Source: part 00028
```

<!-- signal: callType, 7219.364-7710.686001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 7219.364-7710.686001 s.
```

<!-- signal: cmdb_id, 7219.364-7710.686001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 7219.364-7710.686001 s.
```

<!-- signal: dsName, 7219.364-7710.686001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 7219.364-7710.686001 s.
```

<!-- signal: elapsedTime, 7219.364-7710.686001 s, 254511 values -->
![elapsedTime](signal-285-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 7219.364-7710.686001 s.
```

<!-- signal: id, 7219.364-7710.686001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 7219.364-7710.686001 s.
```

<!-- signal: pid, 7219.364-7710.686001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 7219.364-7710.686001 s.
```

<!-- signal: serviceName, 7219.364-7710.686001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 7219.364-7710.686001 s.
```

<!-- signal: success, 7219.364-7710.686001 s, 254511 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 7219.364-7710.686001 s.
```

<!-- signal: traceId, 7219.364-7710.686001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 7219.364-7710.686001 s.
```

```text
        Source: part 00029
```

<!-- signal: callType, 7710.686-7749.909001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 7710.686-7749.909001 s.
```

<!-- signal: cmdb_id, 7710.686-7749.909001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 7710.686-7749.909001 s.
```

<!-- signal: dsName, 7710.686-7749.909001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 7710.686-7749.909001 s.
```

<!-- signal: elapsedTime, 7710.686-7749.909001 s, 7633 values -->
![elapsedTime](signal-294-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 7710.686-7749.909001 s.
```

<!-- signal: id, 7710.686-7749.909001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 7710.686-7749.909001 s.
```

<!-- signal: pid, 7710.686-7749.909001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 7710.686-7749.909001 s.
```

<!-- signal: serviceName, 7710.686-7749.909001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 7710.686-7749.909001 s.
```

<!-- signal: success, 7710.686-7749.909001 s, 7633 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 7710.686-7749.909001 s.
```

<!-- signal: traceId, 7710.686-7749.909001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 7710.686-7749.909001 s.
```

```text
        Source: part 00030
```

<!-- signal: callType, 7749.911-8235.703001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 7749.911-8235.703001 s.
```

<!-- signal: cmdb_id, 7749.911-8235.703001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 7749.911-8235.703001 s.
```

<!-- signal: dsName, 7749.911-8235.703001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 7749.911-8235.703001 s.
```

<!-- signal: elapsedTime, 7749.911-8235.703001 s, 254510 values -->
![elapsedTime](signal-303-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 7749.911-8235.703001 s.
```

<!-- signal: id, 7749.911-8235.703001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 7749.911-8235.703001 s.
```

<!-- signal: pid, 7749.911-8235.703001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 7749.911-8235.703001 s.
```

<!-- signal: serviceName, 7749.911-8235.703001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 7749.911-8235.703001 s.
```

<!-- signal: success, 7749.911-8235.703001 s, 254510 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 7749.911-8235.703001 s.
```

<!-- signal: traceId, 7749.911-8235.703001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 7749.911-8235.703001 s.
```

```text
        Source: part 00031
```

<!-- signal: callType, 8235.703-8245.559001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 8235.703-8245.559001 s.
```

<!-- signal: cmdb_id, 8235.703-8245.559001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 8235.703-8245.559001 s.
```

<!-- signal: dsName, 8235.703-8245.559001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 8235.703-8245.559001 s.
```

<!-- signal: elapsedTime, 8235.703-8245.559001 s, 7634 values -->
![elapsedTime](signal-312-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 8235.703-8245.559001 s.
```

<!-- signal: id, 8235.703-8245.559001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 8235.703-8245.559001 s.
```

<!-- signal: pid, 8235.703-8245.559001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 8235.703-8245.559001 s.
```

<!-- signal: serviceName, 8235.703-8245.559001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 8235.703-8245.559001 s.
```

<!-- signal: success, 8235.703-8245.559001 s, 7634 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 8235.703-8245.559001 s.
```

<!-- signal: traceId, 8235.703-8245.559001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 8235.703-8245.559001 s.
```

```text
        Source: part 00032
```

<!-- signal: callType, 8245.559-8772.900001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 8245.559-8772.900001 s.
```

<!-- signal: cmdb_id, 8245.559-8772.900001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 8245.559-8772.900001 s.
```

<!-- signal: dsName, 8245.559-8772.900001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 8245.559-8772.900001 s.
```

<!-- signal: elapsedTime, 8245.559-8772.900001 s, 254510 values -->
![elapsedTime](signal-321-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 8245.559-8772.900001 s.
```

<!-- signal: id, 8245.559-8772.900001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 8245.559-8772.900001 s.
```

<!-- signal: pid, 8245.559-8772.900001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 8245.559-8772.900001 s.
```

<!-- signal: serviceName, 8245.559-8772.900001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 8245.559-8772.900001 s.
```

<!-- signal: success, 8245.559-8772.900001 s, 254510 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 8245.559-8772.900001 s.
```

<!-- signal: traceId, 8245.559-8772.900001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 8245.559-8772.900001 s.
```

```text
        Source: part 00033
```

<!-- signal: callType, 8772.901-8772.901001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 8772.901-8772.901001 s.
```

<!-- signal: cmdb_id, 8772.901-8772.901001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 8772.901-8772.901001 s.
```

<!-- signal: dsName, 8772.901-8772.901001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 8772.901-8772.901001 s.
```

<!-- signal: elapsedTime, 8772.901-8772.901001 s, 1 values -->
![elapsedTime](signal-330-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 8772.901-8772.901001 s.
```

<!-- signal: id, 8772.901-8772.901001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 8772.901-8772.901001 s.
```

<!-- signal: pid, 8772.901-8772.901001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 8772.901-8772.901001 s.
```

<!-- signal: serviceName, 8772.901-8772.901001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 8772.901-8772.901001 s.
```

<!-- signal: success, 8772.901-8772.901001 s, 1 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 8772.901-8772.901001 s.
```

<!-- signal: traceId, 8772.901-8772.901001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 8772.901-8772.901001 s.
```

```text
        Source: part 00034
```

<!-- signal: callType, 8772.901-8780.593001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 8772.901-8780.593001 s.
```

<!-- signal: cmdb_id, 8772.901-8780.593001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 8772.901-8780.593001 s.
```

<!-- signal: dsName, 8772.901-8780.593001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 8772.901-8780.593001 s.
```

<!-- signal: elapsedTime, 8772.901-8780.593001 s, 7633 values -->
![elapsedTime](signal-339-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 8772.901-8780.593001 s.
```

<!-- signal: id, 8772.901-8780.593001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 8772.901-8780.593001 s.
```

<!-- signal: pid, 8772.901-8780.593001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 8772.901-8780.593001 s.
```

<!-- signal: serviceName, 8772.901-8780.593001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 8772.901-8780.593001 s.
```

<!-- signal: success, 8772.901-8780.593001 s, 7633 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 8772.901-8780.593001 s.
```

<!-- signal: traceId, 8772.901-8780.593001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 8772.901-8780.593001 s.
```

```text
        Source: part 00035
```

<!-- signal: callType, 8780.593-9313.648001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 8780.593-9313.648001 s.
```

<!-- signal: cmdb_id, 8780.593-9313.648001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 8780.593-9313.648001 s.
```

<!-- signal: dsName, 8780.593-9313.648001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 8780.593-9313.648001 s.
```

<!-- signal: elapsedTime, 8780.593-9313.648001 s, 254511 values -->
![elapsedTime](signal-348-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 8780.593-9313.648001 s.
```

<!-- signal: id, 8780.593-9313.648001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 8780.593-9313.648001 s.
```

<!-- signal: pid, 8780.593-9313.648001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 8780.593-9313.648001 s.
```

<!-- signal: serviceName, 8780.593-9313.648001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 8780.593-9313.648001 s.
```

<!-- signal: success, 8780.593-9313.648001 s, 254511 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 8780.593-9313.648001 s.
```

<!-- signal: traceId, 8780.593-9313.648001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 8780.593-9313.648001 s.
```

```text
        Source: part 00036
```

<!-- signal: callType, 9313.649-9321.182001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 9313.649-9321.182001 s.
```

<!-- signal: cmdb_id, 9313.649-9321.182001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 9313.649-9321.182001 s.
```

<!-- signal: dsName, 9313.649-9321.182001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 9313.649-9321.182001 s.
```

<!-- signal: elapsedTime, 9313.649-9321.182001 s, 7633 values -->
![elapsedTime](signal-357-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 9313.649-9321.182001 s.
```

<!-- signal: id, 9313.649-9321.182001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 9313.649-9321.182001 s.
```

<!-- signal: pid, 9313.649-9321.182001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 9313.649-9321.182001 s.
```

<!-- signal: serviceName, 9313.649-9321.182001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 9313.649-9321.182001 s.
```

<!-- signal: success, 9313.649-9321.182001 s, 7633 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 9313.649-9321.182001 s.
```

<!-- signal: traceId, 9313.649-9321.182001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 9313.649-9321.182001 s.
```

```text
        Source: part 00037
```

<!-- signal: callType, 9321.183-10036.007001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 9321.183-10036.007001 s.
```

<!-- signal: cmdb_id, 9321.183-10036.007001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 9321.183-10036.007001 s.
```

<!-- signal: dsName, 9321.183-10036.007001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 9321.183-10036.007001 s.
```

<!-- signal: elapsedTime, 9321.183-10036.007001 s, 254509 values -->
![elapsedTime](signal-366-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 9321.183-10036.007001 s.
```

<!-- signal: id, 9321.183-10036.007001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 9321.183-10036.007001 s.
```

<!-- signal: pid, 9321.183-10036.007001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 9321.183-10036.007001 s.
```

<!-- signal: serviceName, 9321.183-10036.007001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 9321.183-10036.007001 s.
```

<!-- signal: success, 9321.183-10036.007001 s, 254509 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 9321.183-10036.007001 s.
```

<!-- signal: traceId, 9321.183-10036.007001 s, 254509 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 9321.183-10036.007001 s.
```

```text
        Source: part 00038
```

<!-- signal: callType, 10036.008-10045.806001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 10036.008-10045.806001 s.
```

<!-- signal: cmdb_id, 10036.008-10045.806001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 10036.008-10045.806001 s.
```

<!-- signal: dsName, 10036.008-10045.806001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 10036.008-10045.806001 s.
```

<!-- signal: elapsedTime, 10036.008-10045.806001 s, 7635 values -->
![elapsedTime](signal-375-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 10036.008-10045.806001 s.
```

<!-- signal: id, 10036.008-10045.806001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 10036.008-10045.806001 s.
```

<!-- signal: pid, 10036.008-10045.806001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 10036.008-10045.806001 s.
```

<!-- signal: serviceName, 10036.008-10045.806001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 10036.008-10045.806001 s.
```

<!-- signal: success, 10036.008-10045.806001 s, 7635 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 10036.008-10045.806001 s.
```

<!-- signal: traceId, 10036.008-10045.806001 s, 7635 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 10036.008-10045.806001 s.
```

```text
        Source: part 00039
```

<!-- signal: callType, 10045.808-10687.265001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 10045.808-10687.265001 s.
```

<!-- signal: cmdb_id, 10045.808-10687.265001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 10045.808-10687.265001 s.
```

<!-- signal: dsName, 10045.808-10687.265001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 10045.808-10687.265001 s.
```

<!-- signal: elapsedTime, 10045.808-10687.265001 s, 254510 values -->
![elapsedTime](signal-384-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 10045.808-10687.265001 s.
```

<!-- signal: id, 10045.808-10687.265001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 10045.808-10687.265001 s.
```

<!-- signal: pid, 10045.808-10687.265001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 10045.808-10687.265001 s.
```

<!-- signal: serviceName, 10045.808-10687.265001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 10045.808-10687.265001 s.
```

<!-- signal: success, 10045.808-10687.265001 s, 254510 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 10045.808-10687.265001 s.
```

<!-- signal: traceId, 10045.808-10687.265001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 10045.808-10687.265001 s.
```

```text
        Source: part 00040
```

<!-- signal: callType, 10687.266-10694.896001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 10687.266-10694.896001 s.
```

<!-- signal: cmdb_id, 10687.266-10694.896001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 10687.266-10694.896001 s.
```

<!-- signal: dsName, 10687.266-10694.896001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 10687.266-10694.896001 s.
```

<!-- signal: elapsedTime, 10687.266-10694.896001 s, 7634 values -->
![elapsedTime](signal-393-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 10687.266-10694.896001 s.
```

<!-- signal: id, 10687.266-10694.896001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 10687.266-10694.896001 s.
```

<!-- signal: pid, 10687.266-10694.896001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 10687.266-10694.896001 s.
```

<!-- signal: serviceName, 10687.266-10694.896001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 10687.266-10694.896001 s.
```

<!-- signal: success, 10687.266-10694.896001 s, 7634 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 10687.266-10694.896001 s.
```

<!-- signal: traceId, 10687.266-10694.896001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 10687.266-10694.896001 s.
```

```text
        Source: part 00041
```

<!-- signal: callType, 10694.897-11352.905001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 10694.897-11352.905001 s.
```

<!-- signal: cmdb_id, 10694.897-11352.905001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 10694.897-11352.905001 s.
```

<!-- signal: dsName, 10694.897-11352.905001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 10694.897-11352.905001 s.
```

<!-- signal: elapsedTime, 10694.897-11352.905001 s, 254512 values -->
![elapsedTime](signal-402-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 10694.897-11352.905001 s.
```

<!-- signal: id, 10694.897-11352.905001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 10694.897-11352.905001 s.
```

<!-- signal: pid, 10694.897-11352.905001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 10694.897-11352.905001 s.
```

<!-- signal: serviceName, 10694.897-11352.905001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 10694.897-11352.905001 s.
```

<!-- signal: success, 10694.897-11352.905001 s, 254512 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 10694.897-11352.905001 s.
```

<!-- signal: traceId, 10694.897-11352.905001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 10694.897-11352.905001 s.
```

```text
        Source: part 00042
```

<!-- signal: callType, 11352.905-11361.446001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 11352.905-11361.446001 s.
```

<!-- signal: cmdb_id, 11352.905-11361.446001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 11352.905-11361.446001 s.
```

<!-- signal: dsName, 11352.905-11361.446001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 11352.905-11361.446001 s.
```

<!-- signal: elapsedTime, 11352.905-11361.446001 s, 7632 values -->
![elapsedTime](signal-411-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 11352.905-11361.446001 s.
```

<!-- signal: id, 11352.905-11361.446001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 11352.905-11361.446001 s.
```

<!-- signal: pid, 11352.905-11361.446001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 11352.905-11361.446001 s.
```

<!-- signal: serviceName, 11352.905-11361.446001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 11352.905-11361.446001 s.
```

<!-- signal: success, 11352.905-11361.446001 s, 7632 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 11352.905-11361.446001 s.
```

<!-- signal: traceId, 11352.905-11361.446001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 11352.905-11361.446001 s.
```

```text
        Source: part 00043
```

<!-- signal: callType, 11361.446-12264.029001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 11361.446-12264.029001 s.
```

<!-- signal: cmdb_id, 11361.446-12264.029001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 11361.446-12264.029001 s.
```

<!-- signal: dsName, 11361.446-12264.029001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 11361.446-12264.029001 s.
```

<!-- signal: elapsedTime, 11361.446-12264.029001 s, 254510 values -->
![elapsedTime](signal-420-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 11361.446-12264.029001 s.
```

<!-- signal: id, 11361.446-12264.029001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 11361.446-12264.029001 s.
```

<!-- signal: pid, 11361.446-12264.029001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 11361.446-12264.029001 s.
```

<!-- signal: serviceName, 11361.446-12264.029001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 11361.446-12264.029001 s.
```

<!-- signal: success, 11361.446-12264.029001 s, 254510 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 11361.446-12264.029001 s.
```

<!-- signal: traceId, 11361.446-12264.029001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 11361.446-12264.029001 s.
```

```text
        Source: part 00044
```

<!-- signal: callType, 12264.03-12307.673001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 12264.03-12307.673001 s.
```

<!-- signal: cmdb_id, 12264.03-12307.673001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 12264.03-12307.673001 s.
```

<!-- signal: dsName, 12264.03-12307.673001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 12264.03-12307.673001 s.
```

<!-- signal: elapsedTime, 12264.03-12307.673001 s, 7634 values -->
![elapsedTime](signal-429-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 12264.03-12307.673001 s.
```

<!-- signal: id, 12264.03-12307.673001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 12264.03-12307.673001 s.
```

<!-- signal: pid, 12264.03-12307.673001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 12264.03-12307.673001 s.
```

<!-- signal: serviceName, 12264.03-12307.673001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 12264.03-12307.673001 s.
```

<!-- signal: success, 12264.03-12307.673001 s, 7634 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 12264.03-12307.673001 s.
```

<!-- signal: traceId, 12264.03-12307.673001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 12264.03-12307.673001 s.
```

```text
        Source: part 00045
```

<!-- signal: callType, 12307.673-12970.008001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 12307.673-12970.008001 s.
```

<!-- signal: cmdb_id, 12307.673-12970.008001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 12307.673-12970.008001 s.
```

<!-- signal: dsName, 12307.673-12970.008001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 12307.673-12970.008001 s.
```

<!-- signal: elapsedTime, 12307.673-12970.008001 s, 254511 values -->
![elapsedTime](signal-438-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 12307.673-12970.008001 s.
```

<!-- signal: id, 12307.673-12970.008001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 12307.673-12970.008001 s.
```

<!-- signal: pid, 12307.673-12970.008001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 12307.673-12970.008001 s.
```

<!-- signal: serviceName, 12307.673-12970.008001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 12307.673-12970.008001 s.
```

<!-- signal: success, 12307.673-12970.008001 s, 254511 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 12307.673-12970.008001 s.
```

<!-- signal: traceId, 12307.673-12970.008001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 12307.673-12970.008001 s.
```

```text
        Source: part 00046
```

<!-- signal: callType, 12970.009-12975.475001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 12970.009-12975.475001 s.
```

<!-- signal: cmdb_id, 12970.009-12975.475001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 12970.009-12975.475001 s.
```

<!-- signal: dsName, 12970.009-12975.475001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 12970.009-12975.475001 s.
```

<!-- signal: elapsedTime, 12970.009-12975.475001 s, 7633 values -->
![elapsedTime](signal-447-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 12970.009-12975.475001 s.
```

<!-- signal: id, 12970.009-12975.475001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 12970.009-12975.475001 s.
```

<!-- signal: pid, 12970.009-12975.475001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 12970.009-12975.475001 s.
```

<!-- signal: serviceName, 12970.009-12975.475001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 12970.009-12975.475001 s.
```

<!-- signal: success, 12970.009-12975.475001 s, 7633 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 12970.009-12975.475001 s.
```

<!-- signal: traceId, 12970.009-12975.475001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 12970.009-12975.475001 s.
```

```text
        Source: part 00047
```

<!-- signal: callType, 12975.476-13759.447001 s, 254513 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 12975.476-13759.447001 s.
```

<!-- signal: cmdb_id, 12975.476-13759.447001 s, 254513 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 12975.476-13759.447001 s.
```

<!-- signal: dsName, 12975.476-13759.447001 s, 254513 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 12975.476-13759.447001 s.
```

<!-- signal: elapsedTime, 12975.476-13759.447001 s, 254513 values -->
![elapsedTime](signal-456-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 12975.476-13759.447001 s.
```

<!-- signal: id, 12975.476-13759.447001 s, 254513 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 12975.476-13759.447001 s.
```

<!-- signal: pid, 12975.476-13759.447001 s, 254513 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 12975.476-13759.447001 s.
```

<!-- signal: serviceName, 12975.476-13759.447001 s, 254513 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 12975.476-13759.447001 s.
```

<!-- signal: success, 12975.476-13759.447001 s, 254513 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 12975.476-13759.447001 s.
```

<!-- signal: traceId, 12975.476-13759.447001 s, 254513 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 12975.476-13759.447001 s.
```

```text
        Source: part 00048
```

<!-- signal: callType, 13759.447-13800.950001 s, 7631 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 13759.447-13800.950001 s.
```

<!-- signal: cmdb_id, 13759.447-13800.950001 s, 7631 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 13759.447-13800.950001 s.
```

<!-- signal: dsName, 13759.447-13800.950001 s, 7631 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 13759.447-13800.950001 s.
```

<!-- signal: elapsedTime, 13759.447-13800.950001 s, 7631 values -->
![elapsedTime](signal-465-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 13759.447-13800.950001 s.
```

<!-- signal: id, 13759.447-13800.950001 s, 7631 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 13759.447-13800.950001 s.
```

<!-- signal: pid, 13759.447-13800.950001 s, 7631 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 13759.447-13800.950001 s.
```

<!-- signal: serviceName, 13759.447-13800.950001 s, 7631 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 13759.447-13800.950001 s.
```

<!-- signal: success, 13759.447-13800.950001 s, 7631 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 13759.447-13800.950001 s.
```

<!-- signal: traceId, 13759.447-13800.950001 s, 7631 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 13759.447-13800.950001 s.
```

```text
        Source: part 00049
```

<!-- signal: callType, 13800.951-14418.439001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 13800.951-14418.439001 s.
```

<!-- signal: cmdb_id, 13800.951-14418.439001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 13800.951-14418.439001 s.
```

<!-- signal: dsName, 13800.951-14418.439001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 13800.951-14418.439001 s.
```

<!-- signal: elapsedTime, 13800.951-14418.439001 s, 254512 values -->
![elapsedTime](signal-474-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 13800.951-14418.439001 s.
```

<!-- signal: id, 13800.951-14418.439001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 13800.951-14418.439001 s.
```

<!-- signal: pid, 13800.951-14418.439001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 13800.951-14418.439001 s.
```

<!-- signal: serviceName, 13800.951-14418.439001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 13800.951-14418.439001 s.
```

<!-- signal: success, 13800.951-14418.439001 s, 254512 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 13800.951-14418.439001 s.
```

<!-- signal: traceId, 13800.951-14418.439001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 13800.951-14418.439001 s.
```

```text
        Source: part 00050
```

<!-- signal: callType, 14418.44-14418.440001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 14418.44-14418.440001 s.
```

<!-- signal: cmdb_id, 14418.44-14418.440001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 14418.44-14418.440001 s.
```

<!-- signal: dsName, 14418.44-14418.440001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 14418.44-14418.440001 s.
```

<!-- signal: elapsedTime, 14418.44-14418.440001 s, 1 values -->
![elapsedTime](signal-483-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 14418.44-14418.440001 s.
```

<!-- signal: id, 14418.44-14418.440001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 14418.44-14418.440001 s.
```

<!-- signal: pid, 14418.44-14418.440001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 14418.44-14418.440001 s.
```

<!-- signal: serviceName, 14418.44-14418.440001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 14418.44-14418.440001 s.
```

<!-- signal: success, 14418.44-14418.440001 s, 1 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 14418.44-14418.440001 s.
```

<!-- signal: traceId, 14418.44-14418.440001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 14418.44-14418.440001 s.
```

```text
        Source: part 00051
```

<!-- signal: callType, 14418.441-14426.103001 s, 7631 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 14418.441-14426.103001 s.
```

<!-- signal: cmdb_id, 14418.441-14426.103001 s, 7631 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 14418.441-14426.103001 s.
```

<!-- signal: dsName, 14418.441-14426.103001 s, 7631 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 14418.441-14426.103001 s.
```

<!-- signal: elapsedTime, 14418.441-14426.103001 s, 7631 values -->
![elapsedTime](signal-492-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 14418.441-14426.103001 s.
```

<!-- signal: id, 14418.441-14426.103001 s, 7631 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 14418.441-14426.103001 s.
```

<!-- signal: pid, 14418.441-14426.103001 s, 7631 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 14418.441-14426.103001 s.
```

<!-- signal: serviceName, 14418.441-14426.103001 s, 7631 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 14418.441-14426.103001 s.
```

<!-- signal: success, 14418.441-14426.103001 s, 7631 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 14418.441-14426.103001 s.
```

<!-- signal: traceId, 14418.441-14426.103001 s, 7631 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 14418.441-14426.103001 s.
```

```text
        Source: part 00052
```

<!-- signal: callType, 14426.103-15020.262001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 14426.103-15020.262001 s.
```

<!-- signal: cmdb_id, 14426.103-15020.262001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 14426.103-15020.262001 s.
```

<!-- signal: dsName, 14426.103-15020.262001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 14426.103-15020.262001 s.
```

<!-- signal: elapsedTime, 14426.103-15020.262001 s, 254511 values -->
![elapsedTime](signal-501-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 14426.103-15020.262001 s.
```

<!-- signal: id, 14426.103-15020.262001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 14426.103-15020.262001 s.
```

<!-- signal: pid, 14426.103-15020.262001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 14426.103-15020.262001 s.
```

<!-- signal: serviceName, 14426.103-15020.262001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 14426.103-15020.262001 s.
```

<!-- signal: success, 14426.103-15020.262001 s, 254511 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 14426.103-15020.262001 s.
```

<!-- signal: traceId, 14426.103-15020.262001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 14426.103-15020.262001 s.
```

```text
        Source: part 00053
```

<!-- signal: callType, 15020.263-15027.554001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 15020.263-15027.554001 s.
```

<!-- signal: cmdb_id, 15020.263-15027.554001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 15020.263-15027.554001 s.
```

<!-- signal: dsName, 15020.263-15027.554001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 15020.263-15027.554001 s.
```

<!-- signal: elapsedTime, 15020.263-15027.554001 s, 7633 values -->
![elapsedTime](signal-510-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 15020.263-15027.554001 s.
```

<!-- signal: id, 15020.263-15027.554001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 15020.263-15027.554001 s.
```

<!-- signal: pid, 15020.263-15027.554001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 15020.263-15027.554001 s.
```

<!-- signal: serviceName, 15020.263-15027.554001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 15020.263-15027.554001 s.
```

<!-- signal: success, 15020.263-15027.554001 s, 7633 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 15020.263-15027.554001 s.
```

<!-- signal: traceId, 15020.263-15027.554001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 15020.263-15027.554001 s.
```

```text
        Source: part 00054
```

<!-- signal: callType, 15027.554-15852.984001 s, 254524 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 15027.554-15852.984001 s.
```

<!-- signal: cmdb_id, 15027.554-15852.984001 s, 254524 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 15027.554-15852.984001 s.
```

<!-- signal: dsName, 15027.554-15852.984001 s, 254524 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 15027.554-15852.984001 s.
```

<!-- signal: elapsedTime, 15027.554-15852.984001 s, 254524 values -->
![elapsedTime](signal-519-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 15027.554-15852.984001 s.
```

<!-- signal: id, 15027.554-15852.984001 s, 254524 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 15027.554-15852.984001 s.
```

<!-- signal: pid, 15027.554-15852.984001 s, 254524 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 15027.554-15852.984001 s.
```

<!-- signal: serviceName, 15027.554-15852.984001 s, 254524 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 15027.554-15852.984001 s.
```

<!-- signal: success, 15027.554-15852.984001 s, 254524 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 15027.554-15852.984001 s.
```

<!-- signal: traceId, 15027.554-15852.984001 s, 254524 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 15027.554-15852.984001 s.
```

```text
        Source: part 00055
```

<!-- signal: callType, 15852.988-15860.635001 s, 7620 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 15852.988-15860.635001 s.
```

<!-- signal: cmdb_id, 15852.988-15860.635001 s, 7620 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 15852.988-15860.635001 s.
```

<!-- signal: dsName, 15852.988-15860.635001 s, 7620 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 15852.988-15860.635001 s.
```

<!-- signal: elapsedTime, 15852.988-15860.635001 s, 7620 values -->
![elapsedTime](signal-528-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 15852.988-15860.635001 s.
```

<!-- signal: id, 15852.988-15860.635001 s, 7620 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 15852.988-15860.635001 s.
```

<!-- signal: pid, 15852.988-15860.635001 s, 7620 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 15852.988-15860.635001 s.
```

<!-- signal: serviceName, 15852.988-15860.635001 s, 7620 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 15852.988-15860.635001 s.
```

<!-- signal: success, 15852.988-15860.635001 s, 7620 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 15852.988-15860.635001 s.
```

<!-- signal: traceId, 15852.988-15860.635001 s, 7620 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 15852.988-15860.635001 s.
```

```text
        Source: part 00056
```

<!-- signal: callType, 15860.635-16400.093001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 15860.635-16400.093001 s.
```

<!-- signal: cmdb_id, 15860.635-16400.093001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 15860.635-16400.093001 s.
```

<!-- signal: dsName, 15860.635-16400.093001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 15860.635-16400.093001 s.
```

<!-- signal: elapsedTime, 15860.635-16400.093001 s, 254512 values -->
![elapsedTime](signal-537-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 15860.635-16400.093001 s.
```

<!-- signal: id, 15860.635-16400.093001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 15860.635-16400.093001 s.
```

<!-- signal: pid, 15860.635-16400.093001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 15860.635-16400.093001 s.
```

<!-- signal: serviceName, 15860.635-16400.093001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 15860.635-16400.093001 s.
```

<!-- signal: success, 15860.635-16400.093001 s, 254512 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 15860.635-16400.093001 s.
```

<!-- signal: traceId, 15860.635-16400.093001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 15860.635-16400.093001 s.
```

```text
        Source: part 00057
```

<!-- signal: callType, 16400.093-16407.847001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 16400.093-16407.847001 s.
```

<!-- signal: cmdb_id, 16400.093-16407.847001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 16400.093-16407.847001 s.
```

<!-- signal: dsName, 16400.093-16407.847001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 16400.093-16407.847001 s.
```

<!-- signal: elapsedTime, 16400.093-16407.847001 s, 7632 values -->
![elapsedTime](signal-546-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 16400.093-16407.847001 s.
```

<!-- signal: id, 16400.093-16407.847001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 16400.093-16407.847001 s.
```

<!-- signal: pid, 16400.093-16407.847001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 16400.093-16407.847001 s.
```

<!-- signal: serviceName, 16400.093-16407.847001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 16400.093-16407.847001 s.
```

<!-- signal: success, 16400.093-16407.847001 s, 7632 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 16400.093-16407.847001 s.
```

<!-- signal: traceId, 16400.093-16407.847001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 16400.093-16407.847001 s.
```

```text
        Source: part 00058
```

<!-- signal: callType, 16407.847-16943.008001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 16407.847-16943.008001 s.
```

<!-- signal: cmdb_id, 16407.847-16943.008001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 16407.847-16943.008001 s.
```

<!-- signal: dsName, 16407.847-16943.008001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 16407.847-16943.008001 s.
```

<!-- signal: elapsedTime, 16407.847-16943.008001 s, 254510 values -->
![elapsedTime](signal-555-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 16407.847-16943.008001 s.
```

<!-- signal: id, 16407.847-16943.008001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 16407.847-16943.008001 s.
```

<!-- signal: pid, 16407.847-16943.008001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 16407.847-16943.008001 s.
```

<!-- signal: serviceName, 16407.847-16943.008001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 16407.847-16943.008001 s.
```

<!-- signal: success, 16407.847-16943.008001 s, 254510 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 16407.847-16943.008001 s.
```

<!-- signal: traceId, 16407.847-16943.008001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 16407.847-16943.008001 s.
```

```text
        Source: part 00059
```

<!-- signal: callType, 16943.01-16987.247001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 16943.01-16987.247001 s.
```

<!-- signal: cmdb_id, 16943.01-16987.247001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 16943.01-16987.247001 s.
```

<!-- signal: dsName, 16943.01-16987.247001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 16943.01-16987.247001 s.
```

<!-- signal: elapsedTime, 16943.01-16987.247001 s, 7634 values -->
![elapsedTime](signal-564-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 16943.01-16987.247001 s.
```

<!-- signal: id, 16943.01-16987.247001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 16943.01-16987.247001 s.
```

<!-- signal: pid, 16943.01-16987.247001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 16943.01-16987.247001 s.
```

<!-- signal: serviceName, 16943.01-16987.247001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 16943.01-16987.247001 s.
```

<!-- signal: success, 16943.01-16987.247001 s, 7634 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 16943.01-16987.247001 s.
```

<!-- signal: traceId, 16943.01-16987.247001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 16943.01-16987.247001 s.
```

```text
        Source: part 00060
```

<!-- signal: callType, 16987.251-17719.758001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 16987.251-17719.758001 s.
```

<!-- signal: cmdb_id, 16987.251-17719.758001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 16987.251-17719.758001 s.
```

<!-- signal: dsName, 16987.251-17719.758001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 16987.251-17719.758001 s.
```

<!-- signal: elapsedTime, 16987.251-17719.758001 s, 254512 values -->
![elapsedTime](signal-573-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 16987.251-17719.758001 s.
```

<!-- signal: id, 16987.251-17719.758001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 16987.251-17719.758001 s.
```

<!-- signal: pid, 16987.251-17719.758001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 16987.251-17719.758001 s.
```

<!-- signal: serviceName, 16987.251-17719.758001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 16987.251-17719.758001 s.
```

<!-- signal: success, 16987.251-17719.758001 s, 254512 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 16987.251-17719.758001 s.
```

<!-- signal: traceId, 16987.251-17719.758001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 16987.251-17719.758001 s.
```

```text
        Source: part 00061
```

<!-- signal: callType, 17719.759-17727.184001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 17719.759-17727.184001 s.
```

<!-- signal: cmdb_id, 17719.759-17727.184001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 17719.759-17727.184001 s.
```

<!-- signal: dsName, 17719.759-17727.184001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 17719.759-17727.184001 s.
```

<!-- signal: elapsedTime, 17719.759-17727.184001 s, 7632 values -->
![elapsedTime](signal-582-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 17719.759-17727.184001 s.
```

<!-- signal: id, 17719.759-17727.184001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 17719.759-17727.184001 s.
```

<!-- signal: pid, 17719.759-17727.184001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 17719.759-17727.184001 s.
```

<!-- signal: serviceName, 17719.759-17727.184001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 17719.759-17727.184001 s.
```

<!-- signal: success, 17719.759-17727.184001 s, 7632 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 17719.759-17727.184001 s.
```

<!-- signal: traceId, 17719.759-17727.184001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 17719.759-17727.184001 s.
```

```text
        Source: part 00062
```

<!-- signal: callType, 17727.185-18210.306001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 17727.185-18210.306001 s.
```

<!-- signal: cmdb_id, 17727.185-18210.306001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 17727.185-18210.306001 s.
```

<!-- signal: dsName, 17727.185-18210.306001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 17727.185-18210.306001 s.
```

<!-- signal: elapsedTime, 17727.185-18210.306001 s, 254510 values -->
![elapsedTime](signal-591-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 17727.185-18210.306001 s.
```

<!-- signal: id, 17727.185-18210.306001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 17727.185-18210.306001 s.
```

<!-- signal: pid, 17727.185-18210.306001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 17727.185-18210.306001 s.
```

<!-- signal: serviceName, 17727.185-18210.306001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 17727.185-18210.306001 s.
```

<!-- signal: success, 17727.185-18210.306001 s, 254510 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 17727.185-18210.306001 s.
```

<!-- signal: traceId, 17727.185-18210.306001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 17727.185-18210.306001 s.
```

```text
        Source: part 00063
```

<!-- signal: callType, 18210.306-18244.499001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 18210.306-18244.499001 s.
```

<!-- signal: cmdb_id, 18210.306-18244.499001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 18210.306-18244.499001 s.
```

<!-- signal: dsName, 18210.306-18244.499001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 18210.306-18244.499001 s.
```

<!-- signal: elapsedTime, 18210.306-18244.499001 s, 7634 values -->
![elapsedTime](signal-600-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 18210.306-18244.499001 s.
```

<!-- signal: id, 18210.306-18244.499001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 18210.306-18244.499001 s.
```

<!-- signal: pid, 18210.306-18244.499001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 18210.306-18244.499001 s.
```

<!-- signal: serviceName, 18210.306-18244.499001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 18210.306-18244.499001 s.
```

<!-- signal: success, 18210.306-18244.499001 s, 7634 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 18210.306-18244.499001 s.
```

<!-- signal: traceId, 18210.306-18244.499001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 18210.306-18244.499001 s.
```

```text
        Source: part 00064
```

<!-- signal: callType, 18244.502-18725.909001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 18244.502-18725.909001 s.
```

<!-- signal: cmdb_id, 18244.502-18725.909001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 18244.502-18725.909001 s.
```

<!-- signal: dsName, 18244.502-18725.909001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 18244.502-18725.909001 s.
```

<!-- signal: elapsedTime, 18244.502-18725.909001 s, 254510 values -->
![elapsedTime](signal-609-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 18244.502-18725.909001 s.
```

<!-- signal: id, 18244.502-18725.909001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 18244.502-18725.909001 s.
```

<!-- signal: pid, 18244.502-18725.909001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 18244.502-18725.909001 s.
```

<!-- signal: serviceName, 18244.502-18725.909001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 18244.502-18725.909001 s.
```

<!-- signal: success, 18244.502-18725.909001 s, 254510 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 18244.502-18725.909001 s.
```

<!-- signal: traceId, 18244.502-18725.909001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 18244.502-18725.909001 s.
```

```text
        Source: part 00065
```

<!-- signal: callType, 18725.91-18733.906001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 18725.91-18733.906001 s.
```

<!-- signal: cmdb_id, 18725.91-18733.906001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 18725.91-18733.906001 s.
```

<!-- signal: dsName, 18725.91-18733.906001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 18725.91-18733.906001 s.
```

<!-- signal: elapsedTime, 18725.91-18733.906001 s, 7634 values -->
![elapsedTime](signal-618-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 18725.91-18733.906001 s.
```

<!-- signal: id, 18725.91-18733.906001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 18725.91-18733.906001 s.
```

<!-- signal: pid, 18725.91-18733.906001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 18725.91-18733.906001 s.
```

<!-- signal: serviceName, 18725.91-18733.906001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 18725.91-18733.906001 s.
```

<!-- signal: success, 18725.91-18733.906001 s, 7634 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 18725.91-18733.906001 s.
```

<!-- signal: traceId, 18725.91-18733.906001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 18725.91-18733.906001 s.
```

```text
        Source: part 00066
```

<!-- signal: callType, 18733.906-19440.113001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 18733.906-19440.113001 s.
```

<!-- signal: cmdb_id, 18733.906-19440.113001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 18733.906-19440.113001 s.
```

<!-- signal: dsName, 18733.906-19440.113001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 18733.906-19440.113001 s.
```

<!-- signal: elapsedTime, 18733.906-19440.113001 s, 254511 values -->
![elapsedTime](signal-627-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 18733.906-19440.113001 s.
```

<!-- signal: id, 18733.906-19440.113001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 18733.906-19440.113001 s.
```

<!-- signal: pid, 18733.906-19440.113001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 18733.906-19440.113001 s.
```

<!-- signal: serviceName, 18733.906-19440.113001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 18733.906-19440.113001 s.
```

<!-- signal: success, 18733.906-19440.113001 s, 254511 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 18733.906-19440.113001 s.
```

<!-- signal: traceId, 18733.906-19440.113001 s, 254511 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 18733.906-19440.113001 s.
```

```text
        Source: part 00067
```

<!-- signal: callType, 19440.114-19451.863001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 19440.114-19451.863001 s.
```

<!-- signal: cmdb_id, 19440.114-19451.863001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 19440.114-19451.863001 s.
```

<!-- signal: dsName, 19440.114-19451.863001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 19440.114-19451.863001 s.
```

<!-- signal: elapsedTime, 19440.114-19451.863001 s, 7633 values -->
![elapsedTime](signal-636-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 19440.114-19451.863001 s.
```

<!-- signal: id, 19440.114-19451.863001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 19440.114-19451.863001 s.
```

<!-- signal: pid, 19440.114-19451.863001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 19440.114-19451.863001 s.
```

<!-- signal: serviceName, 19440.114-19451.863001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 19440.114-19451.863001 s.
```

<!-- signal: success, 19440.114-19451.863001 s, 7633 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 19440.114-19451.863001 s.
```

<!-- signal: traceId, 19440.114-19451.863001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 19440.114-19451.863001 s.
```

```text
        Source: part 00068
```

<!-- signal: callType, 19451.863-19879.437001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 19451.863-19879.437001 s.
```

<!-- signal: cmdb_id, 19451.863-19879.437001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 19451.863-19879.437001 s.
```

<!-- signal: dsName, 19451.863-19879.437001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 19451.863-19879.437001 s.
```

<!-- signal: elapsedTime, 19451.863-19879.437001 s, 254510 values -->
![elapsedTime](signal-645-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 19451.863-19879.437001 s.
```

<!-- signal: id, 19451.863-19879.437001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 19451.863-19879.437001 s.
```

<!-- signal: pid, 19451.863-19879.437001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 19451.863-19879.437001 s.
```

<!-- signal: serviceName, 19451.863-19879.437001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 19451.863-19879.437001 s.
```

<!-- signal: success, 19451.863-19879.437001 s, 254510 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 19451.863-19879.437001 s.
```

<!-- signal: traceId, 19451.863-19879.437001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 19451.863-19879.437001 s.
```

```text
        Source: part 00069
```

<!-- signal: callType, 19879.437-19879.437001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 19879.437-19879.437001 s.
```

<!-- signal: cmdb_id, 19879.437-19879.437001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 19879.437-19879.437001 s.
```

<!-- signal: dsName, 19879.437-19879.437001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 19879.437-19879.437001 s.
```

<!-- signal: elapsedTime, 19879.437-19879.437001 s, 1 values -->
![elapsedTime](signal-654-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 19879.437-19879.437001 s.
```

<!-- signal: id, 19879.437-19879.437001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 19879.437-19879.437001 s.
```

<!-- signal: pid, 19879.437-19879.437001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 19879.437-19879.437001 s.
```

<!-- signal: serviceName, 19879.437-19879.437001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 19879.437-19879.437001 s.
```

<!-- signal: success, 19879.437-19879.437001 s, 1 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 19879.437-19879.437001 s.
```

<!-- signal: traceId, 19879.437-19879.437001 s, 1 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 19879.437-19879.437001 s.
```

```text
        Source: part 00070
```

<!-- signal: callType, 19879.438-19887.815001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 19879.438-19887.815001 s.
```

<!-- signal: cmdb_id, 19879.438-19887.815001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 19879.438-19887.815001 s.
```

<!-- signal: dsName, 19879.438-19887.815001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 19879.438-19887.815001 s.
```

<!-- signal: elapsedTime, 19879.438-19887.815001 s, 7633 values -->
![elapsedTime](signal-663-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 19879.438-19887.815001 s.
```

<!-- signal: id, 19879.438-19887.815001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 19879.438-19887.815001 s.
```

<!-- signal: pid, 19879.438-19887.815001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 19879.438-19887.815001 s.
```

<!-- signal: serviceName, 19879.438-19887.815001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 19879.438-19887.815001 s.
```

<!-- signal: success, 19879.438-19887.815001 s, 7633 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 19879.438-19887.815001 s.
```

<!-- signal: traceId, 19879.438-19887.815001 s, 7633 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 19879.438-19887.815001 s.
```

```text
        Source: part 00071
```

<!-- signal: callType, 19887.816-20351.853001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 19887.816-20351.853001 s.
```

<!-- signal: cmdb_id, 19887.816-20351.853001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 19887.816-20351.853001 s.
```

<!-- signal: dsName, 19887.816-20351.853001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 19887.816-20351.853001 s.
```

<!-- signal: elapsedTime, 19887.816-20351.853001 s, 254510 values -->
![elapsedTime](signal-672-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 19887.816-20351.853001 s.
```

<!-- signal: id, 19887.816-20351.853001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 19887.816-20351.853001 s.
```

<!-- signal: pid, 19887.816-20351.853001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 19887.816-20351.853001 s.
```

<!-- signal: serviceName, 19887.816-20351.853001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 19887.816-20351.853001 s.
```

<!-- signal: success, 19887.816-20351.853001 s, 254510 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 19887.816-20351.853001 s.
```

<!-- signal: traceId, 19887.816-20351.853001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 19887.816-20351.853001 s.
```

```text
        Source: part 00072
```

<!-- signal: callType, 20351.853-20358.726001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 20351.853-20358.726001 s.
```

<!-- signal: cmdb_id, 20351.853-20358.726001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 20351.853-20358.726001 s.
```

<!-- signal: dsName, 20351.853-20358.726001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 20351.853-20358.726001 s.
```

<!-- signal: elapsedTime, 20351.853-20358.726001 s, 7634 values -->
![elapsedTime](signal-681-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 20351.853-20358.726001 s.
```

<!-- signal: id, 20351.853-20358.726001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 20351.853-20358.726001 s.
```

<!-- signal: pid, 20351.853-20358.726001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 20351.853-20358.726001 s.
```

<!-- signal: serviceName, 20351.853-20358.726001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 20351.853-20358.726001 s.
```

<!-- signal: success, 20351.853-20358.726001 s, 7634 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 20351.853-20358.726001 s.
```

<!-- signal: traceId, 20351.853-20358.726001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 20351.853-20358.726001 s.
```

```text
        Source: part 00073
```

<!-- signal: callType, 20358.726-20794.700001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 20358.726-20794.700001 s.
```

<!-- signal: cmdb_id, 20358.726-20794.700001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 20358.726-20794.700001 s.
```

<!-- signal: dsName, 20358.726-20794.700001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 20358.726-20794.700001 s.
```

<!-- signal: elapsedTime, 20358.726-20794.700001 s, 254512 values -->
![elapsedTime](signal-690-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 20358.726-20794.700001 s.
```

<!-- signal: id, 20358.726-20794.700001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 20358.726-20794.700001 s.
```

<!-- signal: pid, 20358.726-20794.700001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 20358.726-20794.700001 s.
```

<!-- signal: serviceName, 20358.726-20794.700001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 20358.726-20794.700001 s.
```

<!-- signal: success, 20358.726-20794.700001 s, 254512 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 20358.726-20794.700001 s.
```

<!-- signal: traceId, 20358.726-20794.700001 s, 254512 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 20358.726-20794.700001 s.
```

```text
        Source: part 00074
```

<!-- signal: callType, 20794.701-20829.323001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 20794.701-20829.323001 s.
```

<!-- signal: cmdb_id, 20794.701-20829.323001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 20794.701-20829.323001 s.
```

<!-- signal: dsName, 20794.701-20829.323001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 20794.701-20829.323001 s.
```

<!-- signal: elapsedTime, 20794.701-20829.323001 s, 7632 values -->
![elapsedTime](signal-699-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 20794.701-20829.323001 s.
```

<!-- signal: id, 20794.701-20829.323001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 20794.701-20829.323001 s.
```

<!-- signal: pid, 20794.701-20829.323001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 20794.701-20829.323001 s.
```

<!-- signal: serviceName, 20794.701-20829.323001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 20794.701-20829.323001 s.
```

<!-- signal: success, 20794.701-20829.323001 s, 7632 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 20794.701-20829.323001 s.
```

<!-- signal: traceId, 20794.701-20829.323001 s, 7632 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 20794.701-20829.323001 s.
```

```text
        Source: part 00075
```

<!-- signal: callType, 20829.324-21266.051001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 20829.324-21266.051001 s.
```

<!-- signal: cmdb_id, 20829.324-21266.051001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 20829.324-21266.051001 s.
```

<!-- signal: dsName, 20829.324-21266.051001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 20829.324-21266.051001 s.
```

<!-- signal: elapsedTime, 20829.324-21266.051001 s, 254510 values -->
![elapsedTime](signal-708-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 20829.324-21266.051001 s.
```

<!-- signal: id, 20829.324-21266.051001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 20829.324-21266.051001 s.
```

<!-- signal: pid, 20829.324-21266.051001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 20829.324-21266.051001 s.
```

<!-- signal: serviceName, 20829.324-21266.051001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 20829.324-21266.051001 s.
```

<!-- signal: success, 20829.324-21266.051001 s, 254510 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 20829.324-21266.051001 s.
```

<!-- signal: traceId, 20829.324-21266.051001 s, 254510 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 20829.324-21266.051001 s.
```

```text
        Source: part 00076
```

<!-- signal: callType, 21266.051-21271.900001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 21266.051-21271.900001 s.
```

<!-- signal: cmdb_id, 21266.051-21271.900001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 21266.051-21271.900001 s.
```

<!-- signal: dsName, 21266.051-21271.900001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 21266.051-21271.900001 s.
```

<!-- signal: elapsedTime, 21266.051-21271.900001 s, 7634 values -->
![elapsedTime](signal-717-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 21266.051-21271.900001 s.
```

<!-- signal: id, 21266.051-21271.900001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 21266.051-21271.900001 s.
```

<!-- signal: pid, 21266.051-21271.900001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 21266.051-21271.900001 s.
```

<!-- signal: serviceName, 21266.051-21271.900001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 21266.051-21271.900001 s.
```

<!-- signal: success, 21266.051-21271.900001 s, 7634 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 21266.051-21271.900001 s.
```

<!-- signal: traceId, 21266.051-21271.900001 s, 7634 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 21266.051-21271.900001 s.
```

```text
        Source: part 00077
```

<!-- signal: callType, 21271.901-21575.948001 s, 179162 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel callType: OpenRCA trace_span callType, 21271.901-21575.948001 s.
```

<!-- signal: cmdb_id, 21271.901-21575.948001 s, 179162 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel cmdb_id: OpenRCA trace_span cmdb_id, 21271.901-21575.948001 s.
```

<!-- signal: dsName, 21271.901-21575.948001 s, 179162 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel dsName: OpenRCA trace_span dsName, 21271.901-21575.948001 s.
```

<!-- signal: elapsedTime, 21271.901-21575.948001 s, 179162 values -->
![elapsedTime](signal-726-elapsedTime.svg)

```text
          Channel elapsedTime: OpenRCA trace_span elapsedTime, 21271.901-21575.948001 s.
```

<!-- signal: id, 21271.901-21575.948001 s, 179162 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel id: OpenRCA trace_span id, 21271.901-21575.948001 s.
```

<!-- signal: pid, 21271.901-21575.948001 s, 179162 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel pid: OpenRCA trace_span pid, 21271.901-21575.948001 s.
```

<!-- signal: serviceName, 21271.901-21575.948001 s, 179162 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel serviceName: OpenRCA trace_span serviceName, 21271.901-21575.948001 s.
```

<!-- signal: success, 21271.901-21575.948001 s, 179162 values -->
*Not plotted: dtype bool, value shape ().*

```text
          Channel success: OpenRCA trace_span success, 21271.901-21575.948001 s.
```

<!-- signal: traceId, 21271.901-21575.948001 s, 179162 values -->
*Not plotted: dtype str, value shape ().*

```text
          Channel traceId: OpenRCA trace_span traceId, 21271.901-21575.948001 s.
```

```text
During the time range of May 26, 2020, from 02:00 to 02:30, the system experienced one failure. The exact time when the root cause occurred and the reason for this failure are currently unknown. Please identify the root cause occurrence datetime and the root cause reason.
```

## Target

```text
{"1":{"root cause occurrence datetime":"2020-05-26 02:09:00","root cause reason":"db connection limit"}}
```
