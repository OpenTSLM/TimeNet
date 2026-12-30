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
| Corrected | 91,255 | 18,252 | 24,300 | 133,807 |
| Removed | 17 | 1 | 2 | 20 |
| Unchanged | 68,041 | 12,884 | 16,791 | 97,716 |

The questions, the answers and the splits do not change.

### Words for the patient

The connector replaces the words for the sex with those for the sex in PTB-XL. For example, for a female
patient:

- Source: "The ECG recording of this 81-year-old male patient shows the presence of a pacemaker"
- Corrected: "The ECG recording of this 81-year-old female patient shows the presence of a pacemaker"

Statements about both sexes stay as they are, for example "exceeds 28 mm in men or 20 mm in women".

### Normal limits

Some rationales apply a normal limit that depends on the sex. They use the limit for the wrong sex, so
the connector replaces the limit in 2,569 of the corrected rationales. For example, for a female patient:

- Source: "In a 66-year-old male, the normal QTc range is generally considered to be up to 450 milliseconds."
- Corrected: "In a 66-year-old female, the normal QTc range is generally considered to be up to 460
  milliseconds."

| Limit | Men | Women | Rationales |
| --- | --- | --- | ---: |
| Upper limit of the corrected QT interval (QTc) | 450 ms | 460 ms | 2,332 |
| Cornell criterion for left ventricular hypertrophy | 28 mm | 20 mm | 237 |

The lower end of a QTc range becomes 350 ms for men and 360 ms for women. The borderline QTc range is
430-450 ms for men and 450-470 ms for women. A limit in the source that is also in use for the correct
sex stays, for example 440 ms for a man. The replaced numbers are all normal limits. None is a
measurement of the patient.

### Removed rationales

The connector removes 20 rationales and keeps their questions and answers. They make a statement about one
sex that is not a normal limit, for example "commonly seen in young males", or they give two limits that
would become the same number.

The original rationales are in the source archive (`ECG_QA_COT_URL` in `connector.py`) and in version
1.2.1 of this dataset.
