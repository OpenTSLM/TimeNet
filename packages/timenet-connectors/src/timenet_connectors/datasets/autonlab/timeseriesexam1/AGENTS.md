# Verify TimeSeriesExam before submission

When you change the connector, prompt renderer, source revision or their dependencies, run
the full comparison from the TimeNet repository root before submitting the change for review.

```bash
datasets=packages/timenet-connectors/src/timenet_connectors/datasets
exam="$datasets/autonlab/timeseriesexam1"
TIMESERIESEXAM_TEST_CACHE="$HOME/.cache/timeseriesexam" \
  uv run --with-requirements "$exam/requirements.txt" pytest -q "$exam/tests" \
  -k test_published_exam_round_trips_verbatim
```

The original TimeSeriesExam authors score the option letter together with its text. A change
to label ordering during storage can therefore change the correct answer even when every
option is still present.

The check converts the published Parquet file to TimeF, reopens it and compares all 746
questions with prompts generated from the original JSON by the authors' code. It also checks
the option order, references, metadata and signal bytes. Keep the full check local so that
regular CI can run the small offline fixture without contacting Hugging Face.

Report whether the full comparison passed. If it fails, identify the affected question and
what changed. If the source files are unavailable, report that verification is incomplete.
