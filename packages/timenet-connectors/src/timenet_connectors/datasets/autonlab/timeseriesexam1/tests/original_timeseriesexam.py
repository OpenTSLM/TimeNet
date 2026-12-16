"""Generate the expected prompts using the original TimeSeriesExam authors' code.

We copied this class from lines 35-98 of evaluate/evaluation_utils.py in the original
TimeSeriesExam repository. We kept the authors' class name, TimeSeriesQADataset,
even though the class is specific to TimeSeriesExam.

The published exam stores each question, its answer options and its formatting instructions
separately. The original TimeSeriesExam authors used TimeSeriesQADataset to combine those fields
with a worked example into the exact prompt shown to the model.

In test_verify_against_original_tse_implementation.py, we run this class on the original JSON
and compare each prompt with the one TimeNet renders after converting and reopening the dataset.
If this class reused TimeNet's formatting code, the same mistake could appear on both sides
and the test would pass.

The test reads one question at a time from a Python list and disables optional concept explanations.
That lets us use object in place of PyTorch's Dataset and leave CONCEPTS empty. We escape trailing
spaces in the prompt strings so editors cannot accidentally strip them.

https://github.com/moment-timeseries-foundation-model/TimeSeriesExam/blob/384cf50864860c65e962b441eaa4c201857a06f8/evaluate/evaluation_utils.py#L35-L98
Copyright (c) 2024 moment-timeseries-foundation-model (MIT).
"""

Dataset = object
CONCEPTS: dict = {}


class TimeSeriesQADataset(Dataset):
    def __init__(self, data, add_concepts, add_question_hint, add_examples, max_concepts=3):
        self.data = data
        self.add_concepts = add_concepts
        self.add_question_hint = add_question_hint
        self.add_examples = add_examples
        self.max_concepts = max_concepts

    def __len__(self):
        return len(self.data)

    def __getitem__(self, idx):
        sample = self.data[idx]
        question = sample["question"]
        options = sample["options"]
        sample["examples"] = None

        # add letter to each option and join them with \n
        options_string = "\n".join([f"{chr(65 + i)}) {option}" for i, option in enumerate(options)])
        prompt = f"""{question}
       \x20
        Choose From Following Options:\x20
       \x20
        {options_string}\n"""

        if self.add_concepts:
            concepts_strings = []
            concepts_examples = []
            for idx, concept in enumerate(sample["relevant_concepts"][: self.max_concepts]):  # ruff: ignore[redefined-argument-from-local] - keep the original class intact
                concept_name, concept_description = (
                    CONCEPTS[concept].concept_name,
                    CONCEPTS[concept].concept_description,
                )

                if self.add_examples:
                    concepts_strings.append(
                        f"{concept_name}: {concept_description}. {CONCEPTS[concept].concept_example_string}, marked as example {idx + 1}."
                    )
                    concepts_examples.append(CONCEPTS[concept].concept_example)
                else:
                    concepts_strings.append(f"{concept_name}: {concept_description}.")

            concepts_string = "\n".join(concepts_strings)
            if self.add_examples:
                sample["examples"] = concepts_examples
            prompt += f"""Here are some relevant concepts:\x20
            {concepts_string}\n"""

        if self.add_question_hint:
            prompt += f"""Here is a hint that might help you: {sample["question_hint"]}."""

        prompt += f"""{sample["format_hint"]}.\x20

        Here is an example question answer pair to help you understand the format better:

        EXAMPLE QUESTION:\x20
       \x20
        What is the most likely autocorrelation at lag 1 for the given time series?\n        \n        Choose From Following Options: \n        \n        A) High positive autocorrelation\nB) No autocorrelation\nC) Negative autocorrelation\nNow, answer the question.

        EXAMPLE RESPONSE:\x20
       \x20
        Based on the given time series, the data points appear to fluctuate randomly around the mean with no clear pattern of persistence or trend. This suggests that the time series does not exhibit a strong relationship between consecutive data points.\n\nGiven the options:\n\nA) High positive autocorrelation\nB) No autocorrelation\nC) Negative autocorrelation\n\nThe most likely autocorrelation at lag 1 for the given time series is:\n\nB) No autocorrelation
       \x20
        Now, answer the given question and also explain your thought process: """

        sample["query"] = prompt

        return sample
