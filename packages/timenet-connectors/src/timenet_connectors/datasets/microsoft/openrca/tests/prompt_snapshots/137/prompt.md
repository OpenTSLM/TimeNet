# Market · Component and reason

`microsoft/openrca@2.0.0` · `OpenRCAPromptRenderer()`

## Input

```text
Investigate the incident using the daily recording.
deployment: Market/cloudbed-1
timezone: Asia/Shanghai
Use iter_telemetry(record, table) for daily baselines and add window=incident_window for the incident, including its final second.
The tool yields Arrow tables. Filter a metric by passing its identifiers as keyword arguments. Times in unix_us are Unix microseconds.
Available tables: log/log_proxy.csv, log/log_service.csv, metric/metric_container.csv, metric/metric_mesh.csv, metric/metric_node.csv, metric/metric_runtime.csv, metric/metric_service.csv, trace/trace_span.csv

system_notes:
1. The system is an e-commerce platform made of microservices, with a failover mechanism.
2. Components are nodes such as node-1, pods such as frontend-0, or services such as frontend. A pod is the same as a container.
3. Each service runs in four pods, such as frontend-0, frontend-1, frontend-2 and frontend2-0. They can run on different nodes.
4. If all pods of a service are faulty, the root cause is the service itself. The metrics of the service are then clearly affected, and the fault can spread to other services through the call chain.
5. If a single pod is faulty, the root cause is that pod. The metrics of its service may be barely affected.
6. metric/metric_service.csv has the measurements rr, sr, mrt and count for each service and protocol, such as adservice-grpc.
7. The other metric tables have many different metrics. Their names are in the kpi_name column.
8. In metric/metric_container.csv, cmdb_id joins the node and the pod, such as node-5.adservice-2. In metric/metric_node.csv, it is the node.
9. In metric/metric_mesh.csv, cmdb_id is a connection between services, such as cartservice-1.source.cartservice.redis-cart. In metric/metric_runtime.csv, it is an application and its port, such as adservice.ts:8088.
10. In log and trace tables, cmdb_id is the pod.

Allowed components:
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
Allowed reasons:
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

The cloud service system, cloudbed-1, experienced one failure within the time range of March 20, 2022, from 09:00 to 09:30. The specific component responsible for this failure and the underlying reason are currently unknown. You are tasked with identifying the root cause component and the root cause reason.

Return only a JSON object with one entry per root cause, numbered "1", "2" and so on.
Each entry must be an object. Include only the requested keys in this order:
"root cause occurrence datetime" (local YYYY-MM-DD HH:MM:SS),
"root cause component" (an allowed component),
"root cause reason" (an allowed reason).
```

## Target

```text
{"1":{"root cause component":"shippingservice-1","root cause reason":"container read I/O load"}}
```
