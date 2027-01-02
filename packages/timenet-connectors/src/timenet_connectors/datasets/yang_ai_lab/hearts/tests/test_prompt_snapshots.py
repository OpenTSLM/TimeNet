from timenet.prompts import BasicPromptRenderer
from timenet_connectors.datasets.yang_ai_lab.hearts import HeartsPromptRenderer
from timenet_connectors.prompt_snapshots import PromptSnapshot


_VERBOSE_ONLY = {
    309: "The forecast follows the reference days and the visible hour before the meal.",
    549: "The masked input and the held-out glucose readings appear in separate sections.",
    684: "Check the audio type choices and the selected mono recording.",
    790: "Cough audio and selected symptoms are supplied together.",
    1406: "Check the resampled speech and the requested direction.",
}
# One task for each kind of answer, because the renderers differ in how they ask for the answer.
_ALL_RENDERERS = {
    15: "Check the glucose classification options.",
    70: "The two glucose percentages are given in the requested order below and above range.",
    261: "The meal is located in time from the start of the glucose window.",
    395: "An hour of glucose history is followed by thirty held-out readings in the reply.",
    934: "A yes-or-no question, whose label is a JSON boolean for the benchmark.",
    1299: "The altitude ranking follows three oxygen saturation windows, which the annotation 'segment' names.",
    1349: "The candidate signals are visible. Their matches are given only in the reply.",
}
_BENCHMARK = HeartsPromptRenderer(signal_renderer=BasicPromptRenderer())


def test_prompt_snapshots(check_prompt_snapshots):
    tasks = {**_VERBOSE_ONLY, **_ALL_RENDERERS}
    check_prompt_snapshots(
        [
            *(PromptSnapshot(task_id=task_id, description=text) for task_id, text in tasks.items()),
            *(
                PromptSnapshot(task_id=task_id, description=text, renderer=renderer)
                for task_id, text in _ALL_RENDERERS.items()
                for renderer in (BasicPromptRenderer(), _BENCHMARK)
            ),
        ]
    )
