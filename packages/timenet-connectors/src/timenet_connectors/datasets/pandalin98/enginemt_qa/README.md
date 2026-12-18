# EngineMT-QA

EngineMT-QA asks questions about simulated aero-engine flights from NASA's N-CMAPSS simulator. Each
question is about one 600-step row of 33 signals, or about a group of 60-step windows from 10 rows.
The authors define four tasks, one per stage: Understanding, Perception, Reasoning and
Decision-Making. The dataset comes with the ITFormer paper (Wang et al., ICML 2025).
The paper is [arXiv 2506.20093](https://arxiv.org/abs/2506.20093).
The authors' code is [ITFormer-ICML25](https://github.com/Pandalin98/ITFormer-ICML25).

The connector builds one task per labelled question-answer pair. It leaves out the train lines that
copy a test line. A single-row question reads the Record of its row. A multi-row question reads
one joined Record: the first 60 steps of each of its 10 rows. The authors' code gives its model the
same input. `connector.py` builds the dataset. It uses `questions.py` to parse the question files
and `signals.py` to read the signals file.

## The source data

The release is the Hub dataset
[pandalin98/EngineMT-QA](https://huggingface.co/datasets/pandalin98/EngineMT-QA). It holds three
files:

| File | Holds |
| --- | --- |
| `time_series_data.h5` | `seq_data`, float64 shaped (118,921, 600, 33), and `data_ID`, the ids 1 to 118,921 |
| `train_qa.jsonl` | 13,291 lines, 101,565 QA pairs |
| `test_qa.jsonl` | 5,539 lines, 42,477 QA pairs |

The Hub metadata declares the MIT license.

### Signals

All signal values are in the one HDF5 file. The file holds two arrays at its top level:

- `seq_data` is a 3-D array of float64 with the shape (118,921, 600, 33): rows, then steps, then
  channels.
- `data_ID` is a 1-D array of integers with 118,921 entries, one id per row of `seq_data`.

The HDF5 file has no attributes and names no channel.
The source data author's repository contains a channel audit
([`docs/ISSUE_23_CHANNEL_AUDIT.md`](https://github.com/Pandalin98/ITFormer-ICML25/blob/b80142f/docs/ISSUE_23_CHANNEL_AUDIT.md))
which recommends not to name the 33 channels without a mapping, so the connector does not.

The release does not say what a row is. The paper and N-CMAPSS state these facts:

- A row is a "10-minute (600 points) time-series segment" (paper, Section 5.2). So the rate is 1 Hz,
  the rate at which N-CMAPSS records its flights (Arias Chao et al., 2021).
- A single-row question is about "single-flight data" (paper, Appendix A). A row is 10 minutes long,
  so it is a window of one flight, not a whole flight.

We measured the following in the file. The full-file numbers come from the first and last real step
of each of the 118,921 rows. The other numbers come from 171 consecutive rows (ids 66150 to 66320)
that we read in full:

- Some rows end in steps whose 33 values are all exactly zero, up to the end of the row. 6,380 rows
  end this way.
- If a row does not end in zeros, its last step and the first step of the next row differ by a
  median of 0.007. After a row that ends in zeros, they differ by a median of 3.4.
- Channel 32 has the same value at the first and the last real step of every row, and at every step
  of the 171 rows. Its value changes 72 times between consecutive rows. 64 of the changes come after
  a row that ends in zeros. It takes 46 distinct values, so some values return in a later run.

Our reading of these measurements, which the release does not confirm:

- Consecutive rows continue one recording, and a row that ends in zeros is the last row of a flight.
  The release fills the rest of that row with zeros. Counted from one such row to the next, a flight
  is a median of 16 rows long.
- A flight that ends exactly at the end of a row leaves no sign. Some flights in this count are up
  to 146 rows long, and 8 changes of channel 32 come after a row without zeros.
- The values are standardized, with statistics that the release does not give.
- Each run of equal values in channel 32 is one engine unit: 73 runs of 34 to 359 flights each. The
  values that return in a later run do not fit a unit id, so channel 32 can be a property that
  several units share.

The QA files name only 7,755 of the 118,921 rows. The single-row lines name 5,945 rows. The 8,845
distinct lists of the multi-row lines use 1,900 rows, and 90 rows occur in both. No question names
the other rows.

### QA

Each line has an `id`, a `name` and a `conversations` list of `human` questions. A `gpt` answer
follows each question. A pair is one question and its answer. Each question has a `stage`, 1 to 4,
and an `attribute`, `open` or `close`. A line has one of two shapes:

| Line | `id` | Pairs |
| --- | --- | --- |
| Single-row | one row id | 8 Understanding, then 7 Perception |
| Multi-row | a list of 10 row ids | 2 Reasoning, then 1 Decision-Making |

The `id` names the rows by their `data_ID`, as a string such as `"633"`. So id `n` is row `n - 1` of
`seq_data`, which is how the authors' `TsQaDataset` reads it. The `name` repeats each id as a file
name, such as `"633.csv"`, but the release has no such files.

Every question holds one `<ts>` marker where the series goes.

### Train and test files

The train file is the paper's training set, followed by copies of most test lines. The copies are
one block at the end of the train file. A labelled pair is a pair whose answer is not empty (see
[Empty answers](#empty-answers)). Line numbers count from 1:

| Part | Lines | Pairs | Labelled pairs |
| --- | --- | --- | --- |
| `train_qa.jsonl` lines 1 to 9,252: the paper's training set | 9,252 | 73,248 | 72,341 |
| `train_qa.jsonl` lines 9,253 to 13,291: copies of test lines | 4,039 | 28,317 | 27,955 |
| `test_qa.jsonl`, lines that the train file copies | 4,039 | 28,317 | 27,955 |
| `test_qa.jsonl`, lines only in the test file | 1,500 | 14,160 | 14,022 |

The copies are not a random sample of the test file. They hold 2,689 of the 3,384 multi-row test
lines and 1,350 of the 2,155 single-row test lines. [Train and test overlap](#train-and-test-overlap)
gives the counts per stage, compares them with the paper, and says which pairs the connector leaves
out.

### The four tasks

The paper defines the tasks in Section 5.1 and Appendix C:

| Stage | Task | Input | Format | Authors' metric |
| --- | --- | --- | --- | --- |
| 1 | Understanding | 1 row | open | BLEU, ROUGE |
| 2 | Perception | 1 row | multiple choice | accuracy, F1 |
| 3 | Reasoning | 10 rows | multiple choice | accuracy, F1 |
| 4 | Decision-Making | 10 rows | open | BLEU, ROUGE |

Understanding asks what a change in one named signal means, such as the altitude or the total
temperature at the LPT outlet. The closed questions use fixed wording. There are nine, and the
release prints each one with one option list:

| Stage | Question | Options |
| --- | --- | --- |
| 2 | Health status of the fan, LPC, HPC, HPT, LPT (5 questions) | a: Health, b: Fault |
| 2 | Fault cause | a to f: HPT, LPT, Fan efficiency modifier, then HPT, LPT, Fan flow modifier |
| 2 | Potential health state | a: Operating Normally, b: Abnormal Degradation, c: Imminent Failure |
| 3 | Qualitative condition of the engine | a to e: Good, Moderate, Poor, Bad, Extremely Poor Condition |
| 3 | Probability range of engine failure | a to e: 1%-10%, 10%-30%, 30%-50%, 50%-70%, 70%-100% |

An answer is one letter. The fault cause is the exception. It can hold several letters joined by
`", "`, such as `a, b, e`.

### The multi-row questions

The paper says that Reasoning and Decision-Making look at "10 consecutive cycles" to judge the
long-term health of the engine. In N-CMAPSS, a cycle is a flight. A list of 10 rows takes about one
window from each of 10 consecutive flights, at a random place in the flight:

- 8,194 of the 8,845 distinct lists stay within one run of channel 32. Their ids ascend. Two
  successive rows come from the same flight or from flights at most 2 apart. A list covers 1 to 11
  flights.
- 651 lists mix two adjacent runs of channel 32, which we read as two engine units. In 186 of them,
  the ids of the two runs interleave.

The authors' code does not give the model the 10 whole rows. It takes the first 60 steps of each row
and joins them into one (600, 33) array. The paper does not describe this cut. It describes encoding each segment separately.

The three answers of a multi-row line carry about one label. The condition grade sets it. Grade e
never occurs. The failure probability follows the grade: a goes with a or b, b with b, c with c or e,
and d with d. The Decision-Making answer is maintenance advice in varied wording. Its content
follows the grade: preventive maintenance at grade a, urgent repair or replacement at grade d.

## The TimeNet dataset

### Records

The dataset holds two kinds of Record. Both have one Source, `N-CMAPSS engine`, with 33 float64
signals, `channel_00` to `channel_32`, in `seq_data` column order. The values are the published
values, unchanged. They have no unit.

- A row Record holds one row that a labelled single-row pair names: 5,945 of the 118,921 rows. Its
  signals hold all 600 steps on a regular 1 Hz axis. If the flight ended inside the row, the steps
  after the last real step are null, with the missing-value reason `alignment_padding`. In the pinned
  release, 317 row Records end in padding, with fewer than 500 null steps each. The metadata holds
  `row_id`, the row's `data_ID`.
- A joined Record holds the input of one multi-row question: the first 60 steps of each of its 10
  rows, in published order, 600 steps in all. There is one for each distinct list of 10 ids, 8,845
  in all. The 10 blocks are not one continuous recording, so the signals use an ordinal axis: the
  steps have an order but no clock. If a flight ended within the first 60 steps of a row, the padded
  steps are null, with the missing-value reason `alignment_padding`. In the pinned release, no
  joined Record has a null. The metadata holds `row_ids` and `steps_per_row`, which is 60.

A row that both files or several lines name is one Record, and their tasks share it. To get the
authors' array back, fill the nulls with zeros.

### Tasks

Each published QA pair with a label becomes one task of its stage, with one input Record. A train line
that copies a test line is the exception. Its pairs get no task, see
[Train and test overlap](#train-and-test-overlap). The split of a task is the split of its file:
`train_qa.jsonl` is train and `test_qa.jsonl` is test. The tasks come in file
order, train file first.

| Stage | TimeNet type | Input | Targets |
| --- | --- | --- | --- |
| Understanding | `AnswerTask` | row Record | the published answer |
| Perception | `ClassificationTask` | row Record | the options of the published letters |
| Reasoning | `ClassificationTask` | joined Record | the option of the published letter |
| Decision-Making | `AnswerTask` | joined Record | the published answer |

That gives 114,318 tasks: 72,341 train and 41,977 test.

The prompt of an open question is the published question, unchanged, with its `<ts>` marker. A
closed question prints its options after its `?`. Its prompt keeps the text up to the `?` and the
`<ts>` marker, and it leaves out the options, because the label set holds them. A renderer then lists
the options once. The connector adds no wording. The line that `source_file`, `source_line` and
`qa_offset` name holds the published text.

A closed question is a classification over its options. It always offers the same options in the
same order, so a letter has one meaning per question. Each closed task has a label set with one label
per option, named by the option text, in published order. The published letter of a label is its
place in the label set: `a` for the first. The targets are the options of the published letters, in
published order. For example, the fault cause `a, b, e` gives the targets `("HPT efficiency
modifier", "LPT efficiency modifier", "LPT flow modifier")`.

The authors' model answers with the letters, and their `closed_question_metrics` scores the set of
letters. A letter is a choice of the renderer. For example, `VerbosePromptRenderer` can mark the
options with `OptionMarker.LOWER_LETTERS` and ask for the letter with `OptionReplyFormat.MARKER`.

A `name` annotation names each label set. The five health-status questions share the
label set `component_health`. The other label sets are `fault_cause`, `health_state`,
`engine_condition` and `failure_probability`. Only `fault_cause` is multi-label. The
states of `health_state`, the grades of `engine_condition` and the ranges of
`failure_probability` are ordinal, so their label sets are ordered.

### Task metadata

| Key | Value |
| --- | --- |
| `source_file`, `source_line`, `qa_offset` | where the pair is published. The line and offset are 0-based, as in the authors' evaluation |
| `stage` | the published stage, 1 to 4 |
| `closed_question` | the closed question, such as `hpc_health` or `fault_cause`. Closed tasks only |

Error messages count lines from 1, as editors do. `source_line` counts from 0, as the authors do.

### Dataset annotations

Two annotations list what gets no task. Each one holds a count. The metadata `pairs` of
`unlabelled_pairs` lists the place of each pair, and the metadata `source_lines` of
`test_lines_in_train` lists the zero-based train line numbers:

| Annotation | Lists | Count |
| --- | --- | --- |
| `unlabelled_pairs` | closed pairs with an empty answer, outside the copied lines. See [Empty answers](#empty-answers) | 1,407 |
| `test_lines_in_train` | train lines that copy a test line. See [Train and test overlap](#train-and-test-overlap) | 4,039 |

## Train and test overlap

4,039 of the 5,539 test lines are byte copies of a train line. The test file matches the per-stage
counts in the paper's Fig. 8 exactly. The train file holds the paper's train counts plus those 4,039
copied lines:

| Stage | Train file | Copied from test | Paper's train (Fig. 8) |
| --- | --- | --- | --- |
| 1 Understanding | 41,128 | 10,800 | 30,328 |
| 2 Perception | 35,987 | 9,450 | 26,537 |
| 3 Reasoning | 16,300 | 5,378 | 10,922 |
| 4 Decision-Making | 8,150 | 2,689 | 5,461 |

These counts include the empty answers. So the release adds test lines to the paper's training set.
The paper does not mention the copies. With the released train file, a model reaches a Reasoning
test accuracy of 99.3% to 99.8%, as the authors' issue
[#34](https://github.com/Pandalin98/ITFormer-ICML25/issues/34) reports.

The connector keeps every labelled test pair. It leaves out the 4,039 copied lines, with their 27,955
labelled pairs. The train split is then the paper's training set: 72,341 tasks.

One line of the paper's training set still repeats test pairs. Train line 2,003 and test line 1,765
both name row 40034, and they ask the same 6 Perception questions with the same answers. Their
Understanding answers have other wording, so the lines are not copies, and the connector keeps both.

The two files still share rows. Row 40034 is the only row that a single-row line of each file names.
The multi-row lines of both files draw on the same 1,900 rows, in other combinations. No list of 10
rows is in both files.

These shared rows still give away every Reasoning test answer. We measured this on the pinned files,
after the connector leaves out the copied lines:

- Every row of the 3,384 test lists also occurs in a train list.
- In the train lists, each of the 1,900 rows always comes with the same condition grade and the
  same failure probability.
- So a lookup of the first row of a test list in the train split answers all 6,768 Reasoning test
  questions correctly. The most common answer alone is right for 43.1% of the condition questions
  and 32.0% of the probability questions.
- Each test list shares 7 or 8 of its 10 rows, in the same positions, with one train list: 8 rows
  for 2,821 lists and 7 rows for 563 lists.

The Decision-Making advice follows the condition grade (see
[The multi-row questions](#the-multi-row-questions)), so the same lookup also predicts its content.
Channel 32 gives away most fault-cause test answers. It holds one value per row, which we read as a
property of the engine unit (see [Signals](#signals)). We measured a lookup of that value in the
train split, which returns the most common train answer for the value:

- It answers 1,653 of the 1,733 labelled fault-cause test questions (95.4%). The most common answer
  alone is right for 495 (28.6%).
- For the five component health questions, it is right 16 to 22 points more often than the most
  common answer.
- For the health state, it does no better than the most common answer.

The connector keeps the authors' split, so that test results stay comparable with the paper. A high
Reasoning or fault-cause test score therefore does not show that a model reads the signals.

## Empty answers

1,769 closed answers are empty: the fault cause 1,054 times in train and 422 times in test, the
health state 215 times in train and 78 times in test. The connector treats an empty answer as a
missing label, and the pair gets no task. The authors' current metric raises an error on an empty
reference answer (`utils/metrics.py` at `b80142f`). Outside the copied train lines, 1,407 empty
answers remain: the fault cause 747 times in train and 422 times in test, the health state 160 times
in train and 78 times in test.

An empty fault cause does not mean "no fault". The single-row ids fall into 12 contiguous blocks. In
each block, every row has the same fault cause, whether its components are answered healthy or not.
The blocks with an empty fault cause are those where only HPC, or LPC and HPC, are answered `b:
Fault`. None of the six options names an HPC or LPC modifier, so these rows have no correct option.
The empty health states have no such pattern.

The answers also disagree in one place. In the blocks whose fault cause is `b, e` (LPT efficiency and
flow), the component answered `b: Fault` is the LPC, never the LPT. The connector keeps both answers
as published.

## What the connector checks

If the content is wrong, conversion fails with `TimeNetConnectorError`. For a QA line, the message
names the file and the line. Conversion fails in these cases:

- The signals file does not hold exactly the HDF5 datasets `seq_data` and `data_ID`, with `seq_data`
  as float64 shaped (rows, 600, 33) and `data_ID` as the integers 1 to the number of rows.
- A QA file has another number of lines, pairs per stage or empty answers per question than the
  pinned release. This catches a truncated or empty file.
- A QA line is not one JSON object with exactly the keys `id`, `name` and `conversations`, or a turn
  has other keys, values or roles than the release uses.
- A `name` does not repeat its `id`, an id is not a row of the file, or a list does not hold 10
  distinct ids.
- The conversation does not alternate a `human` question and a `gpt` answer.
- The stage, the `open` or `close` attribute and the number of rows disagree, or a question does not
  hold one `<ts>` marker.
- A closed question is not one of the nine, or prints other text after its `?` than its `<ts>`
  marker and the options of its label set, in order. Other options change what a letter means.
- A line does not ask the questions of the release in their order. A single-row line asks 8
  Understanding questions, then the 7 Perception questions. A multi-row line asks the 2 Reasoning
  questions, then a Decision-Making question. A repeated question would otherwise hide a missing one.
- A closed answer holds a letter that has no option, repeats a letter, or holds several letters for a
  single-label question.
- An open answer is empty.
- A row that ends in zeros holds only zeros, or a step of 33 zeros before its last real step.
  Padding is only at the end of a row.

Conversion reads the last step of each named row. If all 33 values are zero, it reads the whole row to
find where the padding starts. The other values stay in the HDF5 file until the writer reads them.
When a signal reads its rows, it can fail with `TimeNetConnectorError`:

- The file cannot be opened, or a row cannot be read.
- A row holds a NaN or an infinite value, or a step of 33 zeros before its last real step.

A joined Record reads only the first 60 steps of each row. So for a row that no single-row question
names, the connector checks only those 60 steps.

## How the connector follows the authors

| The authors (code at `b80142f`) | The connector |
| --- | --- |
| `_build_index` flattens each line into one sample per pair | one task per labelled pair |
| `seq_data[int(id) - 1]` | the row Record of row id `id` |
| first 60 steps of each of 10 rows, joined | the joined Record of the 10 ids |
| SFT target: the published answer | the target: the answer, or the options of its letters |
| `closed_question_metrics`: the set of letters a to f | a `ClassificationTask` over a label set of the options |
| train on `train_qa.jsonl`, evaluate on `test_qa.jsonl` | `Split.TRAIN` without the copied test lines, `Split.TEST` |
| `source_line`, `qa_offset` | `source_line`, `qa_offset` in task metadata |

The connector differs from the authors in four ways. It does not store the padding zeros: a Record
has nulls where the authors' array has zeros.
It leaves out the train lines that copy a test line. The prompt of a closed question leaves out the
options, and a target is the option text, not its letter.

## Comparing with the paper and the card

- Channels: the arXiv preprint says 32 channels. The ICML version (Section 5.2 and Appendix D) and
  the release have 33. The connector keeps all 33.
- Pairs: the paper gives both 11k and 110k pairs, and the Hub card gives 87k train and 25k test
  pairs. The files hold 101,565 train and 42,477 test pairs. See
  [Train and test overlap](#train-and-test-overlap) for how they relate to Fig. 8.
- Reasoning: the paper says Reasoning predicts "the probability of future failures and the remaining
  useful life" (Section 5.1). The release has no remaining-useful-life question. Reasoning asks for
  the condition and the failure probability.
- Cycles: the paper calls a row a "cycle" and also a "10-minute (600 points)" segment. In N-CMAPSS,
  a cycle is a flight, and a row is a 10-minute window of a flight. A multi-row list takes about one
  window from each of 10 consecutive flights. 651 lists mix two runs of channel 32. See
  [The multi-row questions](#the-multi-row-questions).
- Multi-row input: the paper encodes each segment separately. The code joins the first 60 steps of
  each row. The connector follows the code.

## Data limitations

- The released train file holds copies of most test lines. The connector leaves them out, but the
  multi-row lines of both splits still draw on the same rows, and each row always carries the same
  Reasoning answers. A lookup in the train split answers every Reasoning test question. See
  [Train and test overlap](#train-and-test-overlap).
- Channel 32 holds one value per row. A lookup of that value in the train split answers 95.4% of
  the fault-cause test questions. See [Train and test overlap](#train-and-test-overlap).
- 651 multi-row lists mix two runs of channel 32, which can be two engine units. The connector keeps
  them.
- The signals come from a simulator, are scaled, and have no channel names. The questions name
  signals such as altitude, but no Record says which channel is which.
- The paper says an LLM rewrote the questions and answers, and experts reviewed them (Appendix A). The
  Understanding and Decision-Making answers vary in wording for the same content.
- The fault cause describes the fault mode of a whole block of rows, not of one row. See
  [Empty answers](#empty-answers).
- The paper does not say how the authors derived the closed answers from the N-CMAPSS health labels.

## Open questions

- Channel names: which N-CMAPSS variable each of the 33 channels holds, and which one the paper's 32
  leaves out. The authors promise a mapping in issue
  [#9](https://github.com/Pandalin98/ITFormer-ICML25/issues/9).
- Engine units: we read each run of channel 32 as one engine unit. The release does not mark where a
  flight or an engine unit starts.

## Local build

```bash
uv run timenet-build build pandalin98/enginemt-qa --local-registry .timenet-registry
```

The build downloads 18.8 GB. After the download, it takes about two minutes and writes 1.47 GB.
