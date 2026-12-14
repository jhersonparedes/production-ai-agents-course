# Module 1 — Consistent media generation on serverless GPUs

**The Last Inhabitant** — image storyboard and image-to-video experiments using Nebius serverless endpoints.

## Storyboard results

| Metric | Result |
| --- | --- |
| Model | Sana 1.6B |
| Endpoint | NVIDIA L40S on Nebius |
| Images | 10 at 1024 × 576 px |
| Q6 · Median time per image | **3.37045885 s** |
| Q7 · Projected cost per image at 1,000 images | **USD 0.000798536** |

The image cost projection uses USD 0.81/h.

[Storyboard](image-generation/images/storyboard.png) · [Notebook](image-generation/notebooks/homework-1-images.ipynb) · [Metrics](image-generation/metrics/metrics-homework-1.json) · [Run data](image-generation/metrics/run_data.json)

![The Last Inhabitant — original ten-scene storyboard](image-generation/images/storyboard.png)

## Image-to-video results

The ten storyboard images were animated using Wan2.2-I2V-A14B. Motion prompts describe character movement and camera direction while using the existing images as visual references.

| Metric | Result |
| --- | ---: |
| Generated clips | 10 |
| Configuration | 832 × 480, 16 fps, 160 frames |
| Duration per clip | 10 s |
| Median generation time | 157.99 s |
| Approximate total cost from run logs | USD 1.37 |
| Approximate average cost per clip | USD 0.137 |
| Projected marginal cost per clip | USD 0.105323 |

The marginal estimate uses USD 2.40/h and excludes startup and model-load overhead, which was not measured separately. The clips are individual assets, not a completed film.

[Video experiment details](video-generation/README.md) · [Notebook](video-generation/notebooks/the-last-inhabitant-videos.ipynb) · [Clips](video-generation/videos/) · [Metrics](video-generation/metrics/metrics-videos.json)

## Next step

[Module 2](../module-02/README.md) extends the project with autonomous GPU management and independent visual quality evaluation.
