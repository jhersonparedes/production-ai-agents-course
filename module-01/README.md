# Module 1 — GPU Media Worker

## The Last Inhabitant

I generated ten images in a single Nebius endpoint session. Each scene uses a different prompt, with the same character description, visual style and seed. The green hoodie stays recognizable across the sequence. In scenes 1 and 2, the boy wears his backpack even though the prompts place it beside the bed and on a chair.

[Notebook](image-generation/notebooks/homework-1-images.ipynb) · [Storyboard](image-generation/images/storyboard.png) · [Individual frames](image-generation/images/)

## Storyboard results

These measurements belong to batch `20261211T234125_460664Z`, generated on 11 December 2026 (UTC). The earlier baseline used different settings. The table reports the ten-scene storyboard only.

| Measurement | Value |
| --- | ---: |
| Model | Sana 1.6B |
| Modality and execution | Image · Nebius Endpoint |
| GPU | NVIDIA L40S |
| Images | 10 at 1024 × 576 px |
| Seed / inference steps / guidance scale | 7 / 20 / 4.5 |
| Startup | 130.502262 s |
| Model load | 48.087616 s |
| Total generation time for 10 requests | 37.0838 s |
| **Q6 · Median generation time per image** | **3.37045885 s** |
| **Q7 · Projected cost per image at N = 1,000** | **USD 0.0007985360** |
| Projected cost for all 1,000 images | USD 0.798536 |

The projection uses the notebook setting of **USD 0.81 per GPU-hour**. It spreads one startup and one model load across 1,000 images, uses the median generation time per image and assumes zero idle time. The actual bill can differ.

The [run record](image-generation/metrics/run_data.json) contains the ten prompts, individual timings and file hashes. The [cost report](image-generation/metrics/metrics-homework-1.json) contains the timing events and projections for 10, 100, 1,000 and 10,000 images.

## Experiments

- [Image generation](image-generation/) · Completed. Review the saved results and reproduction notes.
- [Video generation](video-generation/) · Planned. The next experiment will use storyboard frames as inputs and record video timings and costs separately.
