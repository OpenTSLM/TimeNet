from timenet.prompts import BasicPromptRenderer
from timenet_connectors.datasets.chattsrepo.chatts_training_dataset import ChatTSPromptRenderer
from timenet_connectors.prompt_snapshots import PromptSnapshot


def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        [
            PromptSnapshot(
                task_id=7,
                description="In align_256 line 10 the numbered series is shown with the basic renderer.",
                renderer=BasicPromptRenderer(),
            ),
            PromptSnapshot(
                task_id=81481,
                description="In align_random line 737 the two numbered series are shown with the basic renderer.",
                renderer=BasicPromptRenderer(),
            ),
            PromptSnapshot(
                task_id=81481,
                description="In align_random line 737 the trend of the second of two series is requested.",
                renderer=ChatTSPromptRenderer(),
            ),
            PromptSnapshot(
                task_id=162124,
                description="In sft line 18 the observed trend is compared with an expected increase.",
                renderer=ChatTSPromptRenderer(),
            ),
        ]
    )
