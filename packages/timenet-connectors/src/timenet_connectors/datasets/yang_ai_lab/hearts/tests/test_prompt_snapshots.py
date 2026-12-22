from timenet.prompts import BasicPromptRenderer
from timenet_connectors.datasets.yang_ai_lab.hearts import HeartsPromptRenderer
from timenet_connectors.prompt_snapshots import PromptSnapshot


# The benchmark renderer adds the answer format of the original benchmark and writes the reply as JSON.
_BENCHMARK = HeartsPromptRenderer(signal_renderer=BasicPromptRenderer())


def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        [
            # CGMacros
            PromptSnapshot(
                task_id=15,
                description="Check the glucose classification options and the parent signal window.",
            ),
            PromptSnapshot(
                task_id=15,
                description="The same task with the basic renderer, which lists the options after the question.",
                renderer=BasicPromptRenderer(),
            ),
            PromptSnapshot(
                task_id=15,
                description=(
                    "The same task with the answer format of the benchmark. The reply is the JSON object that "
                    "the benchmark asks for."
                ),
                renderer=_BENCHMARK,
            ),
            PromptSnapshot(
                task_id=395,
                description="An hour of glucose history is followed by thirty held-out readings in the reply.",
            ),
            PromptSnapshot(
                task_id=395,
                description=(
                    "The same forecast with the basic renderer. The meal annotation is written as its key "
                    "alone, without the time. The reply is the signal of the thirty readings."
                ),
                renderer=BasicPromptRenderer(),
            ),
            PromptSnapshot(
                task_id=395,
                description=(
                    "The same forecast for the benchmark, which asks for a list. The reply lists the thirty readings."
                ),
                renderer=_BENCHMARK,
            ),
            # Coswara
            PromptSnapshot(
                task_id=684,
                description="Check the audio type choices and the selected mono recording.",
            ),
            PromptSnapshot(
                task_id=684,
                description=(
                    "The same task with the basic renderer. The options follow the categories that the "
                    "question describes."
                ),
                renderer=BasicPromptRenderer(),
            ),
            PromptSnapshot(
                task_id=684,
                description="The same task with the answer format of the benchmark, whose JSON key is 'prediction'.",
                renderer=_BENCHMARK,
            ),
            # COUGHVID
            PromptSnapshot(
                task_id=934,
                description="Check the cough waveform, binary options and detection label.",
            ),
            PromptSnapshot(
                task_id=934,
                description="The same task with the basic renderer, with the options true and false.",
                renderer=BasicPromptRenderer(),
            ),
            PromptSnapshot(
                task_id=934,
                description="The same task with the answer format of the benchmark. The label becomes a JSON boolean.",
                renderer=_BENCHMARK,
            ),
            # HARESPOD
            PromptSnapshot(
                task_id=1299,
                description=(
                    "The altitude ranking follows three oxygen saturation windows, which the annotation "
                    "'segment' names."
                ),
            ),
            PromptSnapshot(
                task_id=1299,
                description=(
                    "The same ranking with the basic renderer. Each window is followed by its segment name, "
                    "and the reply is text."
                ),
                renderer=BasicPromptRenderer(),
            ),
            PromptSnapshot(
                task_id=1299,
                description=(
                    "The same ranking with the answer format of the benchmark, as a JSON list of the segment names."
                ),
                renderer=_BENCHMARK,
            ),
            # VCTK
            PromptSnapshot(
                task_id=1406,
                description="Check the resampled microphone signal and the requested speech direction.",
            ),
            PromptSnapshot(
                task_id=1406,
                description="The same task with the basic renderer, which lists the two directions as options.",
                renderer=BasicPromptRenderer(),
            ),
            PromptSnapshot(
                task_id=1406,
                description=(
                    "The same task with the answer format of the benchmark. The benchmark also asks for a "
                    "reason, for which the release has no reference."
                ),
                renderer=_BENCHMARK,
            ),
            # The other task types of the benchmark
            PromptSnapshot(
                task_id=70,
                description="The two glucose percentages are given in the requested order below and above range.",
            ),
            PromptSnapshot(
                task_id=70,
                description=(
                    "The same task with the basic renderer. The reply holds the two percentages on separate lines."
                ),
                renderer=BasicPromptRenderer(),
            ),
            PromptSnapshot(
                task_id=70,
                description="The same two percentages under the JSON keys of the benchmark.",
                renderer=_BENCHMARK,
            ),
            PromptSnapshot(
                task_id=261,
                description="The meal location is given in seconds from the start of the glucose window.",
            ),
            PromptSnapshot(
                task_id=261,
                description="The same task with the basic renderer. The reply gives the meal time in seconds.",
                renderer=BasicPromptRenderer(),
            ),
            PromptSnapshot(
                task_id=261,
                description="The same meal location in minutes, as the benchmark asks for it.",
                renderer=_BENCHMARK,
            ),
            PromptSnapshot(
                task_id=309,
                description="The forecast follows the reference days and the visible hour before the meal.",
            ),
            PromptSnapshot(
                task_id=549,
                description="The masked input and the held-out glucose readings appear in separate sections.",
            ),
            PromptSnapshot(
                task_id=790,
                description="Cough audio and selected symptoms are supplied together.",
            ),
            PromptSnapshot(
                task_id=1349,
                description="The candidate signals are visible. Their matches are given only in the reply.",
            ),
            PromptSnapshot(
                task_id=1349,
                description=(
                    "The same pairing with the basic renderer, which numbers the candidates. The reply names "
                    "one candidate for each respiration segment, in the order A, B."
                ),
                renderer=BasicPromptRenderer(),
            ),
            PromptSnapshot(
                task_id=1349,
                description=(
                    "The same pairing with the answer format of the benchmark, which names the inputs A and B "
                    "and the candidates 1 and 2."
                ),
                renderer=_BENCHMARK,
            ),
        ]
    )
