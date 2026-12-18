# Connector review

Open a dataset for the sampled Markdown prompts and plots. The HEARTS releases share one review stack. [All 527 samples](README.md) use seed `20261218`.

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

All examples below use the built-in verbose renderer. A task shows its original question and the
typed TimeNet reply. For example, a question can request JSON with a time in minutes while the
reply displays the stored location in seconds. A match gives the candidate number for each input
in order. These samples show the data available to a model and the values used to check its reply.

Open the [top PR, #617](https://linear.review/OpenTSLM/TimeNet/pull/617) for the full stack. Review from the first row down. Each PR targets the preceding branch. Each source is followed by its HEARTS conversion.

| Order | Change or sample index | PR | PR base | Samples |
| ---: | --- | --- | --- | ---: |
| 1 | Render typed replies for all eight task classes | [#953](https://linear.review/OpenTSLM/TimeNet/pull/953) | `main` | — |
| 2 | Add prompt snapshots for recordings without tasks | [#954](https://linear.review/OpenTSLM/TimeNet/pull/954) | [#953](https://linear.review/OpenTSLM/TimeNet/pull/953) | — |
| 3 | Share HEARTS case parsing and signal checks | [#434](https://linear.review/OpenTSLM/TimeNet/pull/434) | [#954](https://linear.review/OpenTSLM/TimeNet/pull/954) | — |
| 4 | [physionet/cgmacros@1.0.0](physionet/cgmacros/README.md) | [#433](https://linear.review/OpenTSLM/TimeNet/pull/433) | [#434](https://linear.review/OpenTSLM/TimeNet/pull/434) | 32 |
| 5 | [yang-ai-lab/hearts-cgmacros@1.0.0](yang-ai-lab/hearts-cgmacros/README.md) | [#435](https://linear.review/OpenTSLM/TimeNet/pull/435) | [#433](https://linear.review/OpenTSLM/TimeNet/pull/433) | 32 |
| 6 | [iiscleap/coswara@1.0.0](iiscleap/coswara/README.md) | [#436](https://linear.review/OpenTSLM/TimeNet/pull/436) | [#435](https://linear.review/OpenTSLM/TimeNet/pull/435) | 32 |
| 7 | [yang-ai-lab/hearts-coswara@1.0.0](yang-ai-lab/hearts-coswara/README.md) | [#437](https://linear.review/OpenTSLM/TimeNet/pull/437) | [#436](https://linear.review/OpenTSLM/TimeNet/pull/436) | 32 |
| 8 | [epfl/coughvid@1.0.0](epfl/coughvid/README.md) | [#438](https://linear.review/OpenTSLM/TimeNet/pull/438) | [#437](https://linear.review/OpenTSLM/TimeNet/pull/437) | 32 |
| 9 | [yang-ai-lab/hearts-coughvid@1.0.0](yang-ai-lab/hearts-coughvid/README.md) | [#439](https://linear.review/OpenTSLM/TimeNet/pull/439) | [#438](https://linear.review/OpenTSLM/TimeNet/pull/438) | 32 |
| 10 | [oca-john/harespod@1.0.0](oca-john/harespod/README.md) | [#440](https://linear.review/OpenTSLM/TimeNet/pull/440) | [#439](https://linear.review/OpenTSLM/TimeNet/pull/439) | 15 |
| 11 | [yang-ai-lab/hearts-harespod@1.0.0](yang-ai-lab/hearts-harespod/README.md) | [#441](https://linear.review/OpenTSLM/TimeNet/pull/441) | [#440](https://linear.review/OpenTSLM/TimeNet/pull/440) | 32 |
| 12 | [cstr/vctk@1.0.0](cstr/vctk/README.md) | [#442](https://linear.review/OpenTSLM/TimeNet/pull/442) | [#441](https://linear.review/OpenTSLM/TimeNet/pull/441) | 32 |
| 13 | [yang-ai-lab/hearts-vctk@1.0.0](yang-ai-lab/hearts-vctk/README.md) | [#443](https://linear.review/OpenTSLM/TimeNet/pull/443) | [#442](https://linear.review/OpenTSLM/TimeNet/pull/442) | 32 |
| 14 | [yang-ai-lab/hearts@1.1.0](yang-ai-lab/hearts/README.md) | [#617](https://linear.review/OpenTSLM/TimeNet/pull/617) | [#443](https://linear.review/OpenTSLM/TimeNet/pull/443) | 32 |

The combined benchmark imports 1,455 tasks and 2,305 records from the five pinned HEARTS releases. It reads signal values from those releases. The order above controls code review and merging. Each corpus conversion still reads only its own source data.
