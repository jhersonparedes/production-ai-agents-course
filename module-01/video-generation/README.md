# Image-to-video — The Last Inhabitant

Module 1 · Animate the original Sana storyboard with **Wan2.2-I2V-A14B** on a Nebius endpoint.

Each clip uses its corresponding storyboard image and a motion-focused prompt. The goal is to explore camera movement and visual continuity before editing a complete short film.

## Run configuration

| Parameter | Value |
| --- | --- |
| Model | `Wan-AI/Wan2.2-I2V-A14B-Diffusers` |
| Resolution | 832 × 480 |
| Frames / FPS | 160 / 16 |
| Clip duration | 10 s |
| Inference steps | 20 |
| Seed | 7 |
| GPU rate used for estimates | USD 2.40/h |

## Results

| Metric | Value |
| --- | ---: |
| Clips generated | 10 |
| Median generation time | 157.985 s |
| Approximate observed run cost (logs) | USD 1.37 |
| Approximate average observed cost per clip | USD 0.137 |
| Projected marginal cost per clip | USD 0.105323 |

The clips total 100 seconds of nominal playback before editing. The observed costs are approximate; the marginal estimate does not include startup or model loading. A projection at 1,000 clips was not calculated because startup duration is unknown.

## Generated clips

| Scene | Motion direction | Video |
| --- | --- | --- |
| 01 | Raises his head; gentle camera push-in | [Watch](videos/scene_01.mp4) |
| 02 | Looks out at the empty avenue | [Watch](videos/scene_02.mp4) |
| 03 | Takes a cautious step forward | [Watch](videos/scene_03.mp4) |
| 04 | Looks around; slow city pan | [Watch](videos/scene_04.mp4) |
| 05 | Walks past shelves; tracking shot | [Watch](videos/scene_05.mp4) |
| 06 | Turns toward a corridor | [Watch](videos/scene_06.mp4) |
| 07 | Studies monitors; subtle screen flicker | [Watch](videos/scene_07.mp4) |
| 08 | Hoodie moves in the breeze; skyline reveal | [Watch](videos/scene_08.mp4) |
| 09 | Looks at his phone; slow close-up | [Watch](videos/scene_09.mp4) |
| 10 | Stares at a distant window | [Watch](videos/scene_10.mp4) |

These clips document the original storyboard experiment; they have not yet been edited into the revised short-film narrative.

## Experiment files

- [Notebook](notebooks/the-last-inhabitant-videos.ipynb) and [video generation helper](notebooks/video.py)
- [Run data and motion prompts](metrics/run_data.json) and [summary metrics](metrics/metrics-videos.json)
- [Source storyboard images](../image-generation/images/)

To repeat the experiment, run the notebook from `notebooks/` with Python, `requests`, the helper script and a compatible Wan endpoint. Provide the endpoint URL and token locally when prompted. Stop or delete the GPU endpoint when finished; new runs incur cloud costs.
