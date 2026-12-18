# Connector review

Each dataset has its own stack. Open a dataset to inspect the sampled Markdown prompts and plots, or open its top PR to review the code. [All 527 samples](README.md) use seed `20261218`.

## Independent conversions

| Dataset and sample index | Top PR | Stack base | Samples |
| --- | --- | --- | ---: |
| [leochen085/slip@1.0.0](leochen085/slip/README.md) | [#614](https://linear.review/OpenTSLM/TimeNet/pull/614) | `main` | 32 |
| [seqml/verbalts@1.0.0](seqml/verbalts/README.md) | [#616](https://linear.review/OpenTSLM/TimeNet/pull/616) | [#953](https://linear.review/OpenTSLM/TimeNet/pull/953) | 32 |
| [microsoft/openrca@1.0.0](microsoft/openrca/README.md) | [#619](https://linear.review/OpenTSLM/TimeNet/pull/619) | `main` | 32 |
| [chattsrepo/chatts-training-dataset@1.0.0](chattsrepo/chatts-training-dataset/README.md) | [#620](https://linear.review/OpenTSLM/TimeNet/pull/620) | `main` | 32 |
| [bash-lab/opensqa@1.1.0](bash-lab/opensqa/README.md) | [#635](https://linear.review/OpenTSLM/TimeNet/pull/635) | `main` | 32 |
| [time-mqa/tsqa@1.0.0](time-mqa/tsqa/README.md) | [#723](https://linear.review/OpenTSLM/TimeNet/pull/723) | `main` | 32 |

OpenSQA keeps the caption fix above [#621](https://linear.review/OpenTSLM/TimeNet/pull/621). Time-MQA retains the five layers from [#719](https://linear.review/OpenTSLM/TimeNet/pull/719) through [#723](https://linear.review/OpenTSLM/TimeNet/pull/723). The renderer in [#953](https://linear.review/OpenTSLM/TimeNet/pull/953) keeps expected series separate from input signals.

## HEARTS

The [combined benchmark](yang-ai-lab/hearts/README.md) in [#617](https://linear.review/OpenTSLM/TimeNet/pull/617) uses the renderer in [#953](https://linear.review/OpenTSLM/TimeNet/pull/953). It imports 1,455 tasks and 2,305 records from the five pinned HEARTS datasets. The stored aggregate references their signal payloads. All five parent releases are required to read it.

| Dataset and sample index | Top PR | Stack base | Samples |
| --- | --- | --- | ---: |
| [yang-ai-lab/hearts@1.1.0](yang-ai-lab/hearts/README.md) | [#617](https://linear.review/OpenTSLM/TimeNet/pull/617) | [#953](https://linear.review/OpenTSLM/TimeNet/pull/953) | 32 |

The shared helpers in [#434](https://linear.review/OpenTSLM/TimeNet/pull/434) use the source recording snapshots from [#954](https://linear.review/OpenTSLM/TimeNet/pull/954). Each source below has a separate stack. Its HEARTS child is based on that source alone. The five pairs can be reviewed in parallel.

| Dataset and sample index | Top PR | Stack base | Samples |
| --- | --- | --- | ---: |
| [physionet/cgmacros@1.0.0](physionet/cgmacros/README.md) | [#433](https://linear.review/OpenTSLM/TimeNet/pull/433) | [#434](https://linear.review/OpenTSLM/TimeNet/pull/434) | 32 |
| [yang-ai-lab/hearts-cgmacros@1.0.0](yang-ai-lab/hearts-cgmacros/README.md) | [#435](https://linear.review/OpenTSLM/TimeNet/pull/435) | [#433](https://linear.review/OpenTSLM/TimeNet/pull/433) | 32 |
| [iiscleap/coswara@1.0.0](iiscleap/coswara/README.md) | [#436](https://linear.review/OpenTSLM/TimeNet/pull/436) | [#434](https://linear.review/OpenTSLM/TimeNet/pull/434) | 32 |
| [yang-ai-lab/hearts-coswara@1.0.0](yang-ai-lab/hearts-coswara/README.md) | [#437](https://linear.review/OpenTSLM/TimeNet/pull/437) | [#436](https://linear.review/OpenTSLM/TimeNet/pull/436) | 32 |
| [epfl/coughvid@1.0.0](epfl/coughvid/README.md) | [#438](https://linear.review/OpenTSLM/TimeNet/pull/438) | [#434](https://linear.review/OpenTSLM/TimeNet/pull/434) | 32 |
| [yang-ai-lab/hearts-coughvid@1.0.0](yang-ai-lab/hearts-coughvid/README.md) | [#439](https://linear.review/OpenTSLM/TimeNet/pull/439) | [#438](https://linear.review/OpenTSLM/TimeNet/pull/438) | 32 |
| [oca-john/harespod@1.0.0](oca-john/harespod/README.md) | [#440](https://linear.review/OpenTSLM/TimeNet/pull/440) | [#434](https://linear.review/OpenTSLM/TimeNet/pull/434) | 15 |
| [yang-ai-lab/hearts-harespod@1.0.0](yang-ai-lab/hearts-harespod/README.md) | [#441](https://linear.review/OpenTSLM/TimeNet/pull/441) | [#440](https://linear.review/OpenTSLM/TimeNet/pull/440) | 32 |
| [cstr/vctk@1.0.0](cstr/vctk/README.md) | [#442](https://linear.review/OpenTSLM/TimeNet/pull/442) | [#434](https://linear.review/OpenTSLM/TimeNet/pull/434) | 32 |
| [yang-ai-lab/hearts-vctk@1.0.0](yang-ai-lab/hearts-vctk/README.md) | [#443](https://linear.review/OpenTSLM/TimeNet/pull/443) | [#442](https://linear.review/OpenTSLM/TimeNet/pull/442) | 32 |
