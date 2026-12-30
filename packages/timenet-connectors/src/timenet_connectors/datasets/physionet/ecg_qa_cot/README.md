# ECG-QA CoT

ECG-QA CoT pairs 12-lead ECG recordings from PTB-XL with 231,543 clinical questions. Each question has a
short answer. Most also have a rationale, a text that explains the answer. OpenTSLM generated the
rationales with a language model.

The recordings, and the age and sex of each patient, come from the parent dataset `physionet/ptb-xl`.

## Data fixes

The rationales of the source name the wrong sex for the patient. All 132,335
rationales that describe the patient as male or female state the opposite of the sex in PTB-XL. PTB-XL writes 0 for male and 1 for female,
and 52% of its recordings are from male patients, as its documentation states.

| | Train | Validation | Test | Total |
| --- | ---: | ---: | ---: | ---: |
| Corrected | 87,677 | 17,511 | 23,420 | 128,608 |
| Removed | 3,686 | 752 | 904 | 5,342 |
| Unchanged | 67,950 | 12,874 | 16,769 | 97,593 |

The questions, the answers and the splits do not change.

### Corrected rationales

Most rationales only describe the patient. The connector replaces the words for the patient with the
words for the sex in PTB-XL. For example, for a female patient:

- Source: "The ECG recording of this 81-year-old male patient shows the presence of a pacemaker"
- Corrected: "The ECG recording of this 81-year-old female patient shows the presence of a pacemaker"

Statements about both sexes stay as they are, for example "exceeds 28 mm in men or 20 mm in women".

### Removed rationales

Some rationales use the sex in their reasoning. For example, this is a rationale for a female patient:

> In a 66-year-old male, the normal QTc range is generally considered to be up to 450 milliseconds.

The limit for women is different, so another word does not make this reasoning correct. The connector
removes the rationale and keeps the question and its answer. It removes a rationale if one of these is
true:

- It names sex or gender as a factor.
- It states a fact for one sex only.
- It compares the sexes and also names the sex of the patient.
- It names the sex of the patient in the same sentence as a normal limit or range.

The original rationales are in the source archive (`ECG_QA_COT_URL` in `connector.py`) and in version
1.2.1 of this dataset.
