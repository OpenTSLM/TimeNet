# VerbalTS

`seqml/verbalts@2.0.0` pairs a text prompt with one time-series window. Each prompt
specifies the sample count, cadence or step axis, channel order and scale, followed by the
caption. The target starts at zero. The record's `source_record_id` preserves the
component, original split and zero-based row number, including gaps left by dropped windows.

This version changes source data that is wrong, as [Data fixes](#data-fixes) describes. Scores
are not directly comparable with the [ICML 2025 paper](https://proceedings.mlr.press/v267/gu25a.html).

```bash
uv run timenet-build build seqml/verbalts --keep-cache --auto-build
```

All six components come from the same
[VerbalTS distribution](https://drive.google.com/drive/folders/1N0zxkLdvpdjkwayKA2OZIJYP4nfzhOeF).
The connector checks the 60 file hashes in [files.csv](files.csv) and uses the published splits.
It needs no parent dataset or additional station download. Original data providers have separate
terms of use.

## Retained windows and rendered test examples

Each task ID links to a Markdown snapshot of the input and the complete expected reply.
The snapshot test renders all six tasks from a local fixture without downloading the source data.

| Component | Train | Validation | Test | Steps × channels | Example |
| --- | ---: | ---: | ---: | ---: | --- |
| Synthetic univariate | 24,000 | 4,000 | 4,000 | 128 × 1 | [28001](tests/prompt_snapshots/verbose/28001/prompt.md) |
| Synthetic multivariate | 24,000 | 4,000 | 4,000 | 128 × 2 | [60006](tests/prompt_snapshots/verbose/60006/prompt.md) |
| Jena weather | 10,076 | 1,451 | 1,418 | 36 × 21 | [75528](tests/prompt_snapshots/verbose/75528/prompt.md) |
| BlindWays | 823 | 103 | 103 | 600 × 72 | [77872](tests/prompt_snapshots/verbose/77872/prompt.md) |
| ETTm1 | 12,936 | 1,610 | 1,610 | 120 × 1 | [92521](tests/prompt_snapshots/verbose/92521/prompt.md) |
| Istanbul traffic | 8,163 | 1,008 | 1,008 | 144 × 1 | [103302](tests/prompt_snapshots/verbose/103302/prompt.md) |
| **Total** | **79,998** | **12,172** | **12,139** | | |

## Data fixes

| Fix | Affected windows | Example (component, split, row) |
| --- | ---: | --- |
| [Drop Weather windows with missing readings](#weather-windows-with-missing-readings) | 155 of 13,100 | Weather, train, 3281 |
| [Standardize the other Weather windows again](#weather-scale) | 12,945 | Every retained Weather window |
| [Drop constant ETTm1 windows](#constant-electricity-windows) | 56 of 16,275 | ETTm1, train, 504 |
| [Drop repeated ETTm1 and Istanbul windows](#repeated-electricity-and-traffic-windows) | 108 of 26,499 | Istanbul traffic, train, 2721 |
| [Rewrite the templated captions](#templated-captions) | 90,335 | Every synthetic, ETTm1 and Istanbul window |
| [Restore escaped characters in Weather captions](#escaped-characters-in-weather-captions) | 1,755 of 12,945 | Weather, train, 14 |

The original windows are in the authors' release and in `seqml/verbalts@1.0.0`, which has no
fixes. Use `source_record_id` to find the row of a retained window. Each record also stores the
selected source caption in `metadata["original_caption"]`.

### Weather windows with missing readings

The [Jena roof station archives](https://www.bgc-jena.mpg.de/wetter/weather_data.html)
from the Max Planck Institute for Biogeochemistry contain missing readings encoded as
`-9999`. VerbalTS standardized these readings like measurements. For example, the wind speed
at 07:40 on 20 February 2020 became a z-score of −138.93 in training row 3281.

The five exact encoded values in [source.py](source.py) were checked against the station
files. The pinned release contains 1,223 such readings across wind speed (19), maximum wind
speed (20), carbon dioxide (1,026), maximum photosynthetically active radiation (157) and
shortwave radiation (1). The connector drops each affected window in full, including
116 training, 9 validation and 30 test windows. No readings are interpolated.

### Weather scale

VerbalTS included the missing readings when it calculated the training means and standard
deviations. The inflated standard deviation also compressed the valid wind speeds.
For each channel, the connector calculates the mean and population standard deviation of
the remaining training values. It applies the same transformation to all three splits.
Standardizing the clean values again cancels the original shift and positive scale.
For an upstream value `z = (x - a) / b` with `b > 0`,

```text
(z - mean_train(z)) / std_train(z) = (x - mean_train(x)) / std_train(x)
```

For verification, the 36-sample pressure changes in each retained window were matched to
the station archives. Standardizing the corresponding raw measurements independently
reproduced the stored values across all 21 channels to within 1.4 × 10⁻⁹.

### Constant electricity windows

In 56 ETTm1 training windows, every sample has the same value. Their `trend` attribute is
"downward", and 52 of their captions report one or two seasonal cycles. The connector drops
these windows.

### Repeated electricity and traffic windows

The final window of each variable appears four times in each ETTm1 split and six times in each
Istanbul split. The captions of the copies differ in sentence order and in synonyms. The connector
keeps the first copy. This removes 63 ETTm1 and 45 Istanbul windows.

### Templated captions

The synthetic, electricity and traffic captions are generated from templates. The connector
rewrites the templates in complete sentences and preserves their order. Unknown templates raise
a connector error.

- Synthetic captions use the full trend names from Appendix A.1 of the paper. For example,
  `log` is logistic. The source calls the values 16, 32 and 64 a period, but they count cycles
  across 128 samples. A value of 64 corresponds to roughly two samples per cycle.
- In all 8,021 synthetic windows labelled as a y-axis flip, the two stored signals sum to
  approximately −0.05955 at every step. The captions describe the inversion and the downward
  offset, which the source captions leave out. An x-axis flip means time reversal. Forward shifts
  move samples earlier with wraparound.
- In electricity and traffic captions, `n pi` is the index of a Fourier component. The captions
  now give its cycle count across the window. The low-frequency range is bins 1 through 9.
  Across all 26,335 retained windows the label matches the strongest component in that range.
  Six electricity windows have a stronger component at a higher frequency.
- Overall and local trends describe fitted lines over the window and its thirds. The source
  strength labels are retained. The end value can be lower than the start even when the
  fitted slope is positive.

### Escaped characters in weather captions

Some weather captions contain the code of a character in place of the character. For example,
training row 14 has a temperature of `-1\u00b0C`. The connector replaces `\u00b0` with `°` in 1,748
captions and `\u2019` with `’` in seven others. The rest of the text does not change.

## Other source conventions

These choices do not correct source data.

- The [reference loader](https://github.com/seqml/VerbalTS/blob/62a4a001a3bebaea5c728a2d769851204a2ae931/data/data.py#L45-L57)
  randomly selects one of three captions per Weather window. The connector always uses the
  first, so each target has the same weight and repeated builds give the same prompts.
  Forecast captions and their attributes can differ from actual station measurements. Their
  wording is kept, as is that of the BlindWays descriptions.
- BlindWays uses 600 frames at 60 Hz. The 24 coordinate triples follow the
  [Xsens order in the authors' visualizer](https://github.com/blindways/BlindWays_vizualisation/blob/main/visualize_blindways.py).
  The last triple describes the prop. The flattened channel order was checked against
  [the original recording](https://drive.google.com/file/d/1R7Nntw1Ku_Tw0ivh3xLdC8hB5vyi-C0r/view)
  corresponding to VerbalTS training row 207.
- Other overlapping ETTm1 and Istanbul windows and the original split boundaries remain,
  including the shared boundary sample. Relative axes start at zero so the model does not have
  to predict a source offset from the caption.
- Each synthetic validation and test split contains 4,000 windows in the files, although
  the paper reports 2,400.
- Source attributes are decoded as record annotations. They are excluded from model inputs.
  `season_cycles` is the number of cycles per window in every component. The ETTm1 and Istanbul
  files store this number minus one.
