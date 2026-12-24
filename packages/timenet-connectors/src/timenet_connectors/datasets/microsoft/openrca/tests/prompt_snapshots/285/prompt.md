# Telecom · Reason with deployment map

`microsoft/openrca@2.0.0` · `OpenRCAPromptRenderer()`

## Input

```text
Investigate the incident using the daily recording.
deployment: Telecom
timezone: Asia/Shanghai
Use iter_telemetry(record, table) for daily baselines and add window=incident_window for the incident, including its final second.
The tool yields Arrow tables. Filter a metric by passing its identifiers as keyword arguments. Times in unix_us are Unix microseconds.
Available tables: metric/metric_app.csv, metric/metric_container.csv, metric/metric_middleware.csv, metric/metric_node.csv, metric/metric_service.csv, trace/trace_span.csv

system_notes:
1. The system is a telecom database system.
2. Components are nodes such as os_001, pods such as docker_001, or database services such as db_001. A pod is the same as a container.
3. metric/metric_app.csv has the measurements avg_time, num, succee_num and succee_rate for each service in the serviceName column.
4. The other metric tables have many different metrics. Their names are in the name column.

Allowed components:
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
Allowed reasons:
1. CPU fault
2. network delay
3. network loss
4. db connection limit
5. db close

topology:
1. Type | Number | Host | Name | From (containers)
2. OSB | 1 |  | osb_001 |
3. CSF | 5 |  | csf_001 | container_001
4. CSF | 5 |  | csf_002 | container_002
5. CSF | 5 |  | csf_003 | container_002
6. CSF | 5 |  | csf_004 | container_002
7. CSF | 5 |  | csf_005 | container_002
8. oracle_11G | 13 |  | db_001 |
9. oracle_11G | 13 |  | db_002 |
10. oracle_11G | 13 |  | db_003 |
11. oracle_11G | 13 |  | db_004 |
12. oracle_11G | 13 |  | db_005 |
13. oracle_11G | 13 |  | db_006 |
14. oracle_11G | 13 |  | db_007 |
15. oracle_11G | 13 |  | db_008 |
16. oracle_11G | 13 |  | db_009 |
17. oracle_11G | 13 |  | db_010 |
18. oracle_11G | 13 |  | db_011 |
19. oracle_11G | 13 |  | db_012 |
20. oracle_11G | 13 |  | db_013 |
21. redis | 12 | os_003 | redis_001 |
22. redis | 12 | os_003 | redis_002 |
23. redis | 12 | os_003 | redis_003 |
24. redis | 12 | os_003 | redis_004 |
25. redis | 12 | os_004 | redis_005 |
26. redis | 12 | os_004 | redis_006 |
27. redis | 12 | os_004 | redis_007 |
28. redis | 12 | os_004 | redis_008 |
29. redis | 12 | os_005 | redis_009 |
30. redis | 12 | os_005 | redis_010 |
31. redis | 12 | os_005 | redis_011 |
32. redis | 12 | os_005 | redis_012 |
33. container_001 | 4 | os_017 | docker_001 |
34. container_001 | 4 | os_018 | docker_002 |
35. container_001 | 4 | os_019 | docker_003 |
36. container_001 | 4 | os_020 | docker_004 |
37. container_002 | 4 | os_017 | docker_005 |
38. container_002 | 4 | os_018 | docker_006 |
39. container_002 | 4 | os_019 | docker_007 |
40. container_002 | 4 | os_020 | docker_008 |
41. Virtual Machine | 22 |  | os_001 |
42. Virtual Machine | 22 |  | os_002 |
43. Virtual Machine | 22 |  | os_006 |
44. Virtual Machine | 22 |  | os_007 |
45. Virtual Machine | 22 |  | os_008 |
46. Virtual Machine | 22 |  | os_009 |
47. Virtual Machine | 22 |  | os_010 |
48. Virtual Machine | 22 |  | os_003 |
49. Virtual Machine | 22 |  | os_004 |
50. Virtual Machine | 22 |  | os_005 |
51. Virtual Machine | 22 |  | os_011 |
52. Virtual Machine | 22 |  | os_012 |
53. Virtual Machine | 22 |  | os_013 |
54. Virtual Machine | 22 |  | os_014 |
55. Virtual Machine | 22 |  | os_015 |
56. Virtual Machine | 22 |  | os_016 |
57. Virtual Machine | 22 |  | os_017 |
58. Virtual Machine | 22 |  | os_018 |
59. Virtual Machine | 22 |  | os_019 |
60. Virtual Machine | 22 |  | os_020 |
61. Virtual Machine | 22 |  | os_021 |
62. Virtual Machine | 22 |  | os_022 |

During the specified time range of April 11, 2020, from 00:00 to 00:30, there was one failure reported. The exact reason for this failure is currently unknown. Your task is to identify the root cause reason for the failure during this period.

Return only a JSON object with one entry per root cause, numbered "1", "2" and so on.
Each entry must be an object. Include only the requested keys in this order:
"root cause occurrence datetime" (local YYYY-MM-DD HH:MM:SS),
"root cause component" (an allowed component),
"root cause reason" (an allowed reason).
```

## Target

```text
{"1":{"root cause reason":"CPU fault"}}
```
