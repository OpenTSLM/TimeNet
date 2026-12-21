from collections.abc import Callable
from datetime import datetime
from fractions import Fraction
import gzip
import json
import math
from pathlib import Path
import re

import pytest

from timenet.dataset import RegularAxis, TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.reader import TimeFReader
from timenet.registry import open_local_version
from timenet.types import ClassificationTask, ForecastingTask, MissingReason, Split, read_value, ureg
from timenet_connectors.datasets.melady.temporalbench import TemporalBenchConnector


# The 12 rows of three windows of the labeled file, one window per source. See fixtures/README.md.
_FIXTURE = Path(__file__).parent / "fixtures" / "rows.jsonl.gz"
_MAIN_SERIES = {"PSML": "load_power", "causal_chambers": "pressure_downwind", "freshretailnet": "sales_censored"}


def _source_rows() -> list[dict]:
    with gzip.open(_FIXTURE, "rt", encoding="utf-8") as handle:
        return [json.loads(line) for line in handle]


def _convert(tmp_path: Path, rows: list[dict] | None = None) -> TimeFDataset:
    path = tmp_path / "rows.jsonl"
    path.write_text("".join(json.dumps(row) + "\n" for row in rows or _source_rows()), encoding="utf-8")
    return TemporalBenchConnector().convert({"labeled": path})


def _row(rows: list[dict], source: str, tier: str) -> dict:
    return next(row for row in rows if row["source_dataset"] == source and row["tier"] == tier)


def _tasks(dataset: TimeFDataset, source: str, tier: str) -> list:
    return [
        task for task in dataset.tasks if task.metadata["source_dataset"] == source and task.metadata["tier"] == tier
    ]


def _records_by_role(dataset: TimeFDataset, sample_id: str) -> dict:
    return {record.metadata["role"]: record for record in dataset.records if record.metadata["sample_id"] == sample_id}


def test_each_question_is_a_task_and_t2_and_t4_also_forecast(tmp_path):
    rows = _source_rows()
    dataset = _convert(tmp_path, rows)

    questions = sum(len(row["labels"] or row["mcq"] or row["pack"]) for row in rows)
    assert len(dataset.tasks_of(ClassificationTask)) == questions
    assert len(dataset.tasks_of(ForecastingTask)) == sum(row["tier"] in {"T2", "T4"} for row in rows)
    assert {task.split for task in dataset.tasks} == {Split.TEST}
    t4 = _row(rows, "freshretailnet", "T4")
    first = next(task for task in _tasks(dataset, "freshretailnet", "T4") if task.metadata["kind"] == "mcq")
    assert first.prompt.read() == t4["mcq"]["future_vs_history"]["question"]
    assert first.label_set.names == tuple(t4["mcq"]["future_vs_history"]["options"])
    assert first.targets == (t4["mcq"]["future_vs_history"]["label"],)
    forecast = next(task for task in _tasks(dataset, "freshretailnet", "T4") if task.metadata["kind"] == "forecast")
    assert forecast.targets == (_records_by_role(dataset, t4["sample_id"])["future"],)


def test_a_t1_question_gets_the_task_section_for_one_question_and_its_own_label(tmp_path):
    rows = _source_rows()
    dataset = _convert(tmp_path, rows)
    labels = _row(rows, "freshretailnet", "T1")["labels"]

    tasks = _tasks(dataset, "freshretailnet", "T1")
    instructions = (
        "Task:\n"
        "- Based on the arrays (length=480), answer the multiple-choice question about the main series.\n"
        "- Do not use any external knowledge."
    )
    names = ["Trend", "Volatility", "Seasonality", "Outliers"]
    assert [task.prompt.read() for task in tasks] == [f"{instructions}\n\n{name}" for name in names]
    assert [task.targets for task in tasks] == [(labels[name.lower()],) for name in names]
    assert tasks[0].label_set.names == ("upward", "downward", "constant")


def test_t3_tasks_keep_the_authors_question_ids(tmp_path):
    rows = _source_rows()
    dataset = _convert(tmp_path, rows)
    item = _row(rows, "PSML", "T3")["pack"][0]

    metadata = _tasks(dataset, "PSML", "T3")[0].metadata
    assert metadata["question_key"] == (item.get("task_id") or item["sub_id"])
    assert metadata["question_name"] == item["name"]
    for key in ("family", "task_code", "capabilities"):
        assert metadata.get(key) == item.get(key)


def test_psml_records_hold_the_t2_series_hourly_with_nulls(tmp_path):
    rows = _source_rows()
    dataset = _convert(tmp_path, rows)
    t2 = _row(rows, "PSML", "T2")
    by_role = _records_by_role(dataset, t2["sample_id"])

    history = {signal.name: signal.to_arrow().to_pylist() for signal in by_role["history"].walk_signals()}
    # The release writes PSML's missing hours as NaN. TimeF marks them with a null.
    assert history == {
        channel: [None if math.isnan(value) else value for value in values]
        for channel, values in t2["input"]["history"].items()
    }
    (future,) = by_role["future"].walk_signals()
    assert future.to_arrow().to_pylist() == t2["ground_truth"]["future_main"]
    assert future.time_axis == RegularAxis(period_us=Fraction(3_600_000_000), start_index=len(history["load_power"]))
    # The authors' file paths stay out of the Records.
    assert "source" in t2["meta"]
    assert "source" not in by_role["history"].metadata["source_meta"]


def test_chamber_records_sit_at_their_timestamps_once_a_second(tmp_path):
    rows = _source_rows()
    dataset = _convert(tmp_path, rows)
    t2, t3 = _row(rows, "causal_chambers", "T2"), _row(rows, "causal_chambers", "T3")
    by_role = _records_by_role(dataset, t2["sample_id"])

    def first_second(timestamps: list[str]) -> int:
        return int(datetime.fromisoformat(timestamps[0]).timestamp())

    history_axis = RegularAxis(
        period_us=Fraction(1_000_000), start_index=first_second(t2["input"]["history"]["timestamps"])
    )
    future_axis = RegularAxis(
        period_us=Fraction(1_000_000), start_index=first_second(t2["input"]["future_covariates"]["timestamps"])
    )
    assert {signal.time_axis for signal in by_role["history"].walk_signals()} == {history_axis}
    assert {signal.time_axis for signal in by_role["future"].walk_signals()} == {future_axis}
    # The median-filtered target comes from the T3 prompt and shares the history's axis.
    data_start = t3["prompt"].index("Input (JSON):\n") + len("Input (JSON):\n")
    block, _ = json.JSONDecoder().raw_decode(t3["prompt"], data_start)
    (median,) = by_role["history_median_filter"].walk_signals()
    assert median.to_arrow().to_pylist() == block["history"]["pressure_downwind_median_filter"]
    assert median.time_axis == history_axis
    assert "paths" not in by_role["history"].metadata["source_meta"]


def test_specs_take_units_and_missing_values_from_the_field_meanings(tmp_path):
    dataset = _convert(tmp_path)

    specs = {
        (record.metadata["source_dataset"], signal.name): signal.spec
        for record in dataset.records
        if record.metadata["role"] == "history"
        for signal in record.walk_signals()
    }
    assert specs["PSML", "GHI"].unit_value == ureg.watt / ureg.meter**2
    assert specs["PSML", "load_power"].unit_value == ureg.dimensionless
    # A field meaning without a unit leaves the unit unknown.
    assert specs["causal_chambers", "pressure_downwind"].unit_value is None
    stock_out = specs["freshretailnet", "sales_censored"].missing
    assert stock_out is not None and stock_out.reason == MissingReason.NOT_RECORDED
    assert specs["freshretailnet", "discount"].missing is None


def test_every_task_selects_the_main_series_description(tmp_path):
    dataset = _convert(tmp_path)

    for task in dataset.tasks:
        (marker,) = [
            annotation for annotation in task.input_annotations if read_value(annotation.value) == "The main series."
        ]
        (owner,) = [signal for signal in task.inputs[0].walk_signals() if marker in signal.annotations]
        assert (task.metadata["source_dataset"], owner.name) in _MAIN_SERIES.items()


def test_t2_selects_only_the_record_and_main_series_descriptions_and_t4_the_event(tmp_path):
    dataset = _convert(tmp_path)

    t2 = _tasks(dataset, "freshretailnet", "T2")[0]
    t4 = _tasks(dataset, "freshretailnet", "T4")[0]
    assert [read_value(annotation.value) for annotation in t2.input_annotations] == [
        "The history.",
        "The future covariates for the next 112 steps.",
        "The main series.",
    ]
    assert t2.input_annotations[0] in t2.inputs[0].annotations
    assert t2.input_annotations[1] in t2.inputs[1].annotations
    keys = [annotation.key for annotation in t4.input_annotations]
    assert keys.count("background") == 1 and keys.count("event") == 1
    event = next(annotation for annotation in t4.input_annotations if annotation.key == "event")
    assert event in t4.inputs[1].annotations
    assert read_value(event.value).startswith("- ")


def test_field_meanings_describe_signals_and_drop_fields_without_data(tmp_path):
    dataset = _convert(tmp_path)
    task = _tasks(dataset, "freshretailnet", "T3")[0]

    descriptions = [
        annotation
        for annotation in task.input_annotations
        if annotation.key == "description" and read_value(annotation.value) != "The main series."
    ]
    owners = {
        signal.name
        for signal in task.inputs[0].walk_signals()
        for annotation in signal.annotations
        if annotation in descriptions
    }
    # The prompt also explains stock_flag, a field that no window holds.
    assert owners == {
        "sales_censored",
        "discount",
        "holiday_flag",
        "precipitation",
        "avg_temperature",
        "time_position_in_day",
    }


def test_each_owner_holds_each_context_text_once(tmp_path):
    dataset = _convert(tmp_path)

    signals = [signal for record in dataset.records for signal in record.walk_signals()]
    for owner in [dataset, *dataset.records, *signals]:
        texts = [(annotation.key, read_value(annotation.value)) for annotation in owner.annotations]
        assert len(texts) == len(set(texts))


def test_scope_limits_the_history_to_the_channels_that_the_prompt_shows(tmp_path):
    dataset = _convert(tmp_path)

    scopes = {
        (source, tier): _tasks(dataset, source, tier)[0].scope
        for source, tier in (("PSML", "T1"), ("PSML", "T3"), ("causal_chambers", "T1"), ("freshretailnet", "T1"))
    }
    assert [signal.name for signal in scopes["PSML", "T1"].time_series] == ["load_power", "time_position_in_day"]
    assert len(scopes["PSML", "T3"].time_series) == 6
    assert [signal.name for signal in scopes["causal_chambers", "T1"].time_series] == ["pressure_downwind"]
    assert scopes["freshretailnet", "T1"] is None


def test_source_prompt_keeps_the_prompt_without_its_data(tmp_path):
    rows = _source_rows()
    dataset = _convert(tmp_path, rows)
    task = _tasks(dataset, "causal_chambers", "T2")[0]

    (source_prompt,) = task.annotations
    assert source_prompt.key == "source_prompt"
    text = read_value(source_prompt.value)
    original = _row(rows, "causal_chambers", "T2")["prompt"]
    expected = []
    for line in original.split("\n"):
        if line.startswith(("history = ", "future_covariates = ")):
            expected.append(line.partition(" = ")[0] + " = <input data>")
        else:
            expected.append(line)
    assert text == "\n".join(expected)


def test_a_prompt_whose_data_differ_from_the_series_raises(tmp_path):
    rows = _source_rows()
    for tier in ("T2", "T4"):
        _row(rows, "PSML", tier)["input"]["history"]["load_power"][0] += 1.0

    with pytest.raises(TimeNetConnectorError, match="tsb_000050_T1: the prompt's data differ"):
        _convert(tmp_path, rows)


def _repeat_a_key_in_a_data_block(rows: list[dict]) -> None:
    t1 = _row(rows, "PSML", "T1")
    t1["prompt"] = t1["prompt"].replace('{"load_power":', '{"load_power": [1.0], "load_power":', 1)


def _add_a_field_to_the_chamber_t3_block(rows: list[dict]) -> None:
    t3 = _row(rows, "causal_chambers", "T3")
    t3["prompt"] = t3["prompt"].replace('{"history":', '{"future": [1.0], "history":', 1)


def _make_the_median_filter_miss_a_value(rows: list[dict]) -> None:
    t3 = _row(rows, "causal_chambers", "T3")
    t3["prompt"] = re.sub(r'("pressure_downwind_median_filter": ?\[)[^,\]]+', r"\1NaN", t3["prompt"], count=1)


def _split_the_field_meanings_with_a_blank_line(rows: list[dict]) -> None:
    t3 = _row(rows, "freshretailnet", "T3")
    t3["prompt"] = t3["prompt"].replace('\n- "discount"', '\n\n- "discount"', 1)


def _change_the_t1_task_section(rows: list[dict]) -> None:
    t1 = _row(rows, "PSML", "T1")
    t1["prompt"] = t1["prompt"].replace("Do not use any external knowledge.", "Use what you know.", 1)


def _end_the_psml_window_on_a_half_hour(rows: list[dict]) -> None:
    for row in rows:
        if row["source_dataset"] == "PSML":
            row["meta"]["time_end"] = row["meta"]["time_end"][:-5] + "30:00"


def _move_the_chamber_horizon_into_the_history(rows: list[dict]) -> None:
    t2 = _row(rows, "causal_chambers", "T2")
    history_times = t2["input"]["history"]["timestamps"]
    future_times = t2["input"]["future_covariates"]["timestamps"]
    for row in rows:
        if row["source_dataset"] != "causal_chambers":
            continue
        if row["input"] is not None:
            row["input"]["future_covariates"]["timestamps"] = history_times[: len(future_times)]
        for future_time, history_time in zip(future_times, history_times, strict=False):
            row["prompt"] = row["prompt"].replace(future_time, history_time)


@pytest.mark.parametrize(
    ("change_release", "message"),
    [
        (_repeat_a_key_in_a_data_block, "the key 'load_power' appears twice"),
        (_add_a_field_to_the_chamber_t3_block, "tsb_000098_T3: the prompt's data differ"),
        (_make_the_median_filter_miss_a_value, "pressure_downwind_median_filter has a missing value"),
        (_split_the_field_meanings_with_a_blank_line, "tsb_000190_T3: expected the sections"),
        (_change_the_t1_task_section, "tsb_000050_T1: the task section differs"),
        (_end_the_psml_window_on_a_half_hour, "not a whole number of hours apart"),
        (_move_the_chamber_horizon_into_the_history, "the horizon starts before the history ends"),
    ],
)
def test_a_changed_release_raises(tmp_path, change_release: Callable[[list[dict]], None], message: str):
    rows = _source_rows()
    change_release(rows)

    with pytest.raises(TimeNetConnectorError, match=re.escape(message)):
        _convert(tmp_path, rows)


def test_dataset_annotations_round_trip(tmp_path):
    dataset = _convert(tmp_path)

    with TimeFReader(open_local_version(dataset.write(path=tmp_path / "out"))) as reader:
        stored = reader.read()
    assert sorted(annotation.key for annotation in stored.annotations) == sorted(
        annotation.key for annotation in dataset.annotations
    )
