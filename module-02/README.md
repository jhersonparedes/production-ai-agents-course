# Module 2 — Multi-agent media workflows

From manual media generation to autonomous GPU tools, structured visual evaluation and bounded review loops.

[Homework notebook](notebooks/homework-2.ipynb) · [Official module](https://github.com/DataTalksClub/production-ai-agents-for-media-generation/tree/main/02-multi-agent-media-workflows)

## Architecture

```mermaid
flowchart TD
    A[Creative brief] --> B[Media agent]
    B --> C[GPU Endpoint or Job]
    C --> D[Generated keyframes]
    D --> E[Independent image judge]
    E -->|PASS| F[Eligible for video generation]
    E -->|RETRY| G{Batch budget remaining?}
    G -->|Yes| B
    G -->|No| H[Stop without video]
```

This diagram summarizes the module's patterns. The homework review loop uses replay fixtures, whereas the personal experiment generates and evaluates real images. GPU tools handle resource shutdown independently of the judge.

## Homework results

| Experiment | Recorded result |
| --- | --- |
| Q1 · Endpoint tool calls | 3 (start, generate, stop) |
| Q2 · GPU Job output count | 6 registered images; only 3 unique saved paths |
| Q3 · Estimated cost per registered image | USD 0.042456 |
| Q4 · Short-brief judge | 2/3 PASS in the final run (1/3 in an earlier run) |
| Q5 · Full-brief judge consistency | 15/15 reference verdicts matched |
| Q6 · Bounded review loop | 2 reviews; 0 videos generated |

The Q3 estimate uses the course's USD 2.07/h H100 spot rate and recorded elapsed Job durations; it is not an invoice measurement. The Q5 result is limited to three fixtures evaluated five times each and does not establish general accuracy.

### GPU outputs

[Endpoint image](assets/endpoint-results/qwen_20261214-154809_yxz.png) · [Preserved Job images and JSON](assets/job-results/images-20261214-141345/) · [Judge fixtures](assets/judge-fixtures/)

### Concurrency issue and proposed fix

The Job agent initially requested six prompts, exceeded the four-prompt tool limit, and then split the work into two batches. Concurrent calls received the same second-resolution output name, causing local and object-storage path collisions. The recorded options list contained six entries, but only three distinct paths survived.

The notebook now adds a random UUID suffix to each Job output name:

```python
from uuid import uuid4

name = f"images-{datetime.now():%Y%m%d-%H%M%S}-{uuid4().hex[:8]}"
```

The saved Job files and JSON are the remaining artifacts, not a complete record of both original batches. The proposed fix has not been validated in a new GPU run, and the retained outputs describe the pre-fix experiment.

## Personal project — The Last Inhabitant

A cinematic mystery short film about a teenager who searches for answers in an intact yet deserted city. This experiment revisits Scene 4, **The Deserted City**, with an agent that creates two complementary shot prompts and a separate judge that checks project-specific visual requirements.

| Wide establishing shot | Medium emotional shot |
| --- | --- |
| ![Wide establishing shot](assets/personal-project/qwen_20261214-171151_321.png) | ![Medium emotional shot](assets/personal-project/qwen_20261214-171155_zog.png) |
| PASS — urban isolation | PASS — character and emotional tension |

| Metric | Result |
| --- | ---: |
| Image model | Sana 1.6B |
| Judge | GLM-5.3-Flash |
| Keyframes generated / reviewed | 2 / 2 |
| Approved | 2 |
| Time to endpoint RUNNING | 158.3 s |
| Endpoint shutdown time | 43.2 s |

The agent's review summary noted that the gray backpack could blend into the green hoodie under the muted teal grading. Both images passed the individual criteria, but a dedicated cross-frame identity check and temporal video evaluation are still future work. No new video was generated in this personal experiment.

## Repository layout

```text
module-02/
├── notebooks/   # Homework with saved execution outputs
├── src/         # Generation, agent, storage and Job helpers
└── assets/
    ├── endpoint-results/
    ├── job-results/
    ├── judge-fixtures/
    └── personal-project/
```

## Reproducing the experiment

The notebook is an experimental record with saved outputs. The folder paths were adapted for this repository; a full rerun after that change has not been verified.

1. Set up the Python environment using the official [environment lesson](https://github.com/DataTalksClub/production-ai-agents-for-media-generation/blob/main/02-multi-agent-media-workflows/01-environment-preparation.md), [pyproject.toml](https://github.com/DataTalksClub/production-ai-agents-for-media-generation/blob/main/pyproject.toml) and [uv.lock](https://github.com/DataTalksClub/production-ai-agents-for-media-generation/blob/main/uv.lock).
2. Ensure the notebook kernel uses that environment. The recorded local setup also required `pandas` and, on Windows, `python-certifi-win32`.
3. Create a local `module-02/.env` using the [upstream example](https://github.com/DataTalksClub/production-ai-agents-for-media-generation/blob/main/02-multi-agent-media-workflows/code/.env.example) as a starting point. This notebook uses `IMAGE_ENDPOINT`, `VIDEO_ENDPOINT`, `TOKEN_IMAGE`, `TOKEN_VIDEO`, `NEBIUS_API_KEY`, `BUCKET` and `NEBIUS_PROJECT`; configure Nebius IAM and AWS CLI/Object Storage credentials locally as needed. Never commit real credentials.
4. Run from `module-02/notebooks/`. The helper scripts are under `../src/` and the reference assets under `../assets/judge-fixtures/`.
5. A new run may incur GPU and model-inference costs. Verify that temporary endpoints and unfinished Jobs are stopped or removed when done. Preserve any resources needed for other projects.

## Attribution and license

The original lesson utilities and course fixtures are from [DataTalks.Club and Nebius](https://github.com/DataTalksClub/production-ai-agents-for-media-generation). The following upstream MIT notice applies to the reused course software; it does not assert a new license for unrelated assets.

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
