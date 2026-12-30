"""Build signal questions and answers from the SLIP pretraining corpus.

Each question asks about the channels and intervals described in the original caption.
The child dataset references the parent's samples and leaves all four captions in the parent.
"""

from collections.abc import Mapping, Sequence
from dataclasses import dataclass
import logging
from pathlib import Path

from timenet.connectors import BaseConnector
from timenet.connectors.context import BuildContext
from timenet.dataset import Record, TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.types import AnswerTask, Split, read_value
from timenet.types.ids import EntityId
from timenet.types.reference_keys import ParentAlias
from timenet_connectors.datasets.timenet.slip_captions.captions import Claim, read_reliable_claims_by_channel


_LOGGER = logging.getLogger(__name__)
_BATCH_SIZE = 32_768
_EXPECTED_TASKS = 459_376
_EXPECTED_EXCLUSIONS = 53_903
_CAPTION_KEYS = frozenset({"caption0", "caption1", "caption2", "caption3"})


@dataclass(frozen=True, slots=True)
class _QuestionAndAnswer:
    question: str
    answer: str


def _write_question_and_answer(names: Sequence[str], claims: Mapping[str, Sequence[Claim]]) -> _QuestionAndAnswer:
    questions = {channel: " ".join(claim.question() for claim in items) for channel, items in claims.items()}
    answers = {channel: " ".join(claim.answer() for claim in items) for channel, items in claims.items()}
    if len(names) == 1:
        (name,) = names
        return _QuestionAndAnswer(f"{questions[name]} Sample positions start at zero.", answers[name])
    # The basic renderer does not show the names of the signals, so the question lists them.
    introduction = (
        f"The channels in order are {', '.join(names)}. "
        "Answer the questions about each channel below. Sample positions start at zero."
    )
    return _QuestionAndAnswer(
        "\n".join([introduction, *(f"{channel}: {text}" for channel, text in questions.items())]),
        "\n".join(f"{channel}: {text}" for channel, text in answers.items()),
    )


def _read_question_and_answer(record: Record) -> _QuestionAndAnswer | None:
    """Create a question and answer for a window, or return ``None`` if no claims survive filtering."""
    location = str(record.metadata["source_record_id"])
    for item in record.annotations:
        if item.key == "caption0":
            caption = str(read_value(item.value))
            break
    else:
        raise TimeNetConnectorError(f"{location}: missing caption0")
    signals = {signal.name: signal for signal in record.signals}
    claims = read_reliable_claims_by_channel(caption, signals, location)
    # The renderers show the signals in alphabetical order.
    return _write_question_and_answer(sorted(signals), claims) if claims else None


class SlipCaptionsConnector(BaseConnector[None]):
    """Derive training tasks about channel statistics and linear trends from SLIP captions."""

    def download(self, cache_dir: Path) -> None:
        """Skip downloads because the parent supplies the signals and captions."""

    # ruff: ignore[unused-method-argument] (all inputs are supplied by the parent)
    def compose(self, source: None, context: BuildContext) -> TimeFDataset:
        """Build one training task per SLIP window with at least one retained claim.

        Returns:
            Training tasks with the parent's signals.

        Raises:
            TimeNetConnectorError: If the captions or task counts differ from the pinned release.
        """
        parent = context.parents[ParentAlias("corpus")]
        parent_ids = parent.record_ids()
        dataset = TimeFDataset(metadata=self.metadata())
        texts: dict[EntityId, _QuestionAndAnswer] = {}
        # The parent is read in batches, so that only one batch of captions is held in memory.
        for start in range(0, len(parent_ids), _BATCH_SIZE):
            batch: dict[EntityId, _QuestionAndAnswer] = {}
            for record in parent.get_many(Record, parent_ids[start : start + _BATCH_SIZE]):
                text = _read_question_and_answer(record)
                if text is not None:
                    batch[record.id] = text
            for parent_id, record in dataset.import_from(parent, records=batch).records.items():
                record.annotations = [item for item in record.annotations if item.key not in _CAPTION_KEYS]
                texts[record.id] = batch[parent_id]
        excluded = len(parent_ids) - len(texts)
        if len(texts) != _EXPECTED_TASKS or excluded != _EXPECTED_EXCLUSIONS:
            raise TimeNetConnectorError(
                f"Expected {_EXPECTED_TASKS} SLIP tasks and {_EXPECTED_EXCLUSIONS} excluded windows, "
                f"got {len(texts)} tasks and {excluded} excluded windows"
            )
        _LOGGER.warning(
            "SLIP captions: %d windows get a task. %d windows have no reliable claim in their caption",
            len(texts),
            excluded,
        )
        records = dataset.records
        dataset.set_task_stream(
            [AnswerTask],
            lambda: (
                AnswerTask(
                    inputs=(record,),
                    prompt=texts[record.id].question,
                    targets=texts[record.id].answer,
                    split=Split.TRAIN,
                )
                for record in records
            ),
        )
        return dataset


CONNECTOR = SlipCaptionsConnector
