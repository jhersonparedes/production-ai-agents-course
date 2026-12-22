# Module 3 — Batch media generation at scale

**The Last Inhabitant** · Homework 3 — Factory Scale Challenge

A cinematic illustration pipeline that combines Nebius Spot GPU Jobs, persistent execution state, interruption recovery and independent visual quality control. The objective was to prepare 200 orders and generate them within a predefined budget, deadline and acceptance threshold.

[Homework notebook](notebooks/Homework-3.ipynb) · [Production summary](results/summary.json) · [Official homework](https://github.com/DataTalksClub/production-ai-agents-for-media-generation/blob/main/cohorts/2026/homework/03-batch-media-generation-at-scale/homework.md)

## Project · The Last Inhabitant

A teenager explores an intact but unexpectedly deserted city. The film's storyboard is organized into cinematic scenes, shot descriptions and composition variations. The original course order IDs are retained, with a personalized greeting and a visual prompt for each record.

| Original illustration · k01 | Recovered illustration · k12 |
| --- | --- |
| ![Original illustration k01](assets/illustrations/batch-01/k01.png) | ![Recovered illustration k12](assets/illustrations/batch-01-resume/k12.png) |
| RETRY · quality judge | PASS · quality judge |

Both accepted and rejected illustrations are retained as experimental evidence. A saved image is not necessarily an accepted image.

[Original five illustrations](assets/illustrations/batch-01/) · [Twenty recovered illustrations](assets/illustrations/batch-01-resume/) · [All production orders](data/orders.csv)

## Architecture

```mermaid
flowchart TD
    A[200 orders / 8 batches of 25] --> B[Budget, deadline and job admission]
    B --> C[Sana on one H100 Spot GPU]
    C --> D[Save text and complete PNGs in Object Storage]
    D --> E[Pause and cancel after five images]
    E --> F[Snapshot complete PNGs and SHA-256 fingerprints]
    F --> G[Replacement Job: missing IDs only]
    G --> H[Compare generation timings and original fingerprints]
    H --> I[Gemma 3: evaluate all 25 illustrations]
    I --> J{Cumulative acceptance at least 60%?}
    J -->|Yes| K[Eligible for next batch if other limits permit]
    J -->|No| L[Stop production]
    L --> M[Export summary and Q1-Q4]
```

The diagram describes the intended control flow and the recorded first-batch experiment. The remaining seven batches were prepared but never submitted; the quality gate stopped the run before further generation.

## Production configuration

| Parameter | Recorded setting |
| --- | --- |
| Generator | Sana 1.6B (`Efficient-Large-Model/Sana_1600M_1024px_diffusers`) |
| Quality judge | Google Gemma 3 27B IT (`google/gemma-3-27b-it`) |
| GPU | NVIDIA H100 80 GB, Spot / preemptible |
| Region | `eu-north1` |
| Resolution | 1024 × 576 (16:9) |
| Seed / inference steps / guidance | 7 / 20 / 4.5 |
| Orders / batch size | 200 / 25 |
| Maximum parallel Jobs | 1 |
| Budget / global deadline | USD 10 / 90 min |
| Minimum cumulative acceptance | 60% |

See the [production manifest](results/manifest.json) and [film configuration](data/film_config.json) for the saved experiment parameters.

## Homework results

| Question | Recorded result |
| --- | ---: |
| Q1 · Actual wall time (minutes) | 23.704362 |
| Q2 · Peak parallel Spot Jobs | 1 |
| Q3 · Total estimated cost (USD) | 0.491042570 |
| Q4 · Previously saved pictures redrawn during recovery | 0 |

| Production metric | Result |
| --- | ---: |
| Orders prepared | 200 |
| Complete illustrations | 25 / 200 (12.5%) |
| Illustrations reviewed | 25 |
| Accepted / rejected | 6 / 19 |
| Cumulative acceptance | 24% |
| Minimum acceptance | 60% |
| Estimated budget used | 4.91% |
| Outcome | `acceptance_rate_below_minimum` |

### Controlled stop

The first batch was fully recovered, but only 6 of its 25 images passed the independent quality judge. The controller stopped the production at 24% acceptance, below the predefined 60% minimum. The remaining 175 illustrations were not generated. The official homework permits reporting partial progress when a run limit is reached; the threshold was not lowered to make the result pass.

The result demonstrates a working interruption/recovery experiment and an enforced quality gate, not a completed 200-image production or a general estimate of model quality.

### Interruption and recovery

| Evidence | Result |
| --- | --- |
| First Job | Cancelled after five complete illustrations (`k01`–`k05`) |
| Replacement Job | Completed twenty missing illustrations (`k06`–`k25`) |
| Complete records in the recovered batch | 25 / 25 |
| Previously completed records redrawn | 0 |
| Original fingerprints unchanged | True |

Complete PNGs were checked for format, resolution, readability and the PNG end marker before saving SHA-256 fingerprints. The replacement CSV excluded completed IDs. Q4 was calculated by intersecting the original saved IDs with the IDs actually present in the replacement worker's illustration timings, rather than just counting its input rows.

[Original fingerprints](results/before-resume.json) · [Replacement worker metrics](results/resume_metrics.json) · [Recovery verification](results/recovery_verification.json)

### Performance and cost

| Replacement worker metric | Recorded value |
| --- | ---: |
| Illustrations generated | 20 |
| Model load time | 169.278 s |
| Median illustration latency | 0.869 s |
| Worker runtime | 193.215 s |

Worker runtime and median inference latency are not the same as Q1, which measures wall time from the first Job submission through the final outcome, including recovery and evaluation.

The Q3 estimate adds the recorded submission-to-terminal durations for both Jobs at the reference H100 Spot rate of USD 1.94/h and the recorded Gemma token fees (USD 0.10 per million input tokens and USD 0.30 per million output tokens). These are the notebook's reference rates dated December 21, 2026, not guaranteed current prices. The total is a run-specific estimate, not an invoice; storage/transfer charges, unrecorded failed review requests and earlier independent runs are not included.

## Quality evaluation and next improvements

The notebook adapts the course's picture-review workflow to Windows and the 16:9 cinematic output. The Gemma client uses a structured PASS/RETRY response and a shot-specific brief. Saved reviews are cached using a hash of the image, brief, model and instructions, with shorter filenames to reduce Windows path-length issues.

A future experiment could route rejected illustrations to Qwen-Image or revise their prompts and evaluate them again. Quality-related rework is separate from Q4's interruption-related duplicate generation. No Qwen fallback or additional generation was performed in this recorded run.

## Repository layout

```text
module-03/
├── notebooks/
│   └── Homework-3.ipynb
├── src/
│   ├── film_worker.py
│   └── film_pause_worker.py
├── data/
│   ├── orders.csv
│   └── film_config.json
├── assets/illustrations/
│   ├── batch-01/          # k01-k05
│   └── batch-01-resume/   # k06-k25
└── results/
    ├── manifest.json
    ├── before-resume.json
    ├── resume_metrics.json
    ├── recovery_verification.json
    └── summary.json
```

## Reproducing the experiment

The public notebook is a saved execution record with private resource identifiers anonymized. It preserves its original course-workspace assumptions; a full rerun from the portfolio layout has not been validated.

1. Use the official [course repository](https://github.com/DataTalksClub/production-ai-agents-for-media-generation) and [Module 3 setup](https://github.com/DataTalksClub/production-ai-agents-for-media-generation/tree/main/03-batch-media-generation-at-scale) to prepare the Python environment and course helpers.
2. Place a copy of the notebook in the local course code workspace or adapt its `CODE` and `PROJECT_ROOT` discovery. The notebook expects `batch_jobs.py`, `pause_worker.py`, `module2.py`, the upstream `examples/mediafactory/data/kids.csv`, and the Module 1 `batch_inference.py` helper. The two custom worker scripts are included here.
3. Configure your local `.env` with `NEBIUS_PROJECT`, `NEBIUS_IAM_TOKEN`, `NEBIUS_API_KEY` and `BUCKET`, and configure the Object Storage credentials separately. Never commit actual credentials.
4. For a new billable experiment, choose a fresh run ID and verify Spot quota, rates, budget and deadline before submitting Jobs. Do not rerun the saved production prefix or overwrite the original evidence.
5. Confirm that cloud Jobs are terminal and unused billable resources are stopped after the experiment.

The public [summary.json](results/summary.json) retains all reported metrics, with the real Job IDs replaced by descriptive aliases.

## Attribution and license

The course materials, worker utilities and order fixtures originate from [DataTalks.Club and Nebius](https://github.com/DataTalksClub/production-ai-agents-for-media-generation). The project adapts these materials for a cinematic use case. The upstream [MIT license](https://github.com/DataTalksClub/production-ai-agents-for-media-generation/blob/main/LICENSE) applies to reused course software.

<details>
<summary>Upstream MIT license notice</summary>

```text
The MIT License (MIT)

Copyright (c) 2026 Nebius and DataTalks.Club

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

</details>
