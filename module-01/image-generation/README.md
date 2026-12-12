# Image generation — The Last Inhabitant

[Homework 1 notebook](notebooks/homework-1-images.ipynb) · [Module 1 results](../README.md#storyboard-results) · [Full-resolution storyboard](images/storyboard.png)

![Ten scenes of a teenager exploring an empty city, from waking up to the final window scene](images/storyboard.png)

## Published files

| Path | Contents |
| --- | --- |
| [images/](images/) | Ten 1024 × 576 PNGs, `scene_01.png` through `scene_10.png`, and the storyboard |
| [metrics/run_data.json](metrics/run_data.json) | Model, configuration, prompts, request times and SHA-256 hashes for the ten frames |
| [metrics/metrics-homework-1.json](metrics/metrics-homework-1.json) | Median latency, startup and load times, hourly rate and projected costs |

## Review the saved run

Open the notebook to see the saved outputs. No GPU is needed to inspect them.

To recalculate the results from a clone, open Jupyter in `module-01/image-generation/notebooks/`. In the first code cell of Step 6, replace the local `run_dir` assignment with the following line.

```python
run_dir = Path("..") / "metrics"
```

Run Steps 6–8 in order. Step 6 reads the full-precision measurements from the published run record. Step 7 includes the three recorded timestamps, so the raw log is optional. The last cell of Step 8 writes the metrics JSON. Stop at the summary table to keep the file unchanged.

## Generate a new batch

Step 4 sends ten requests to a live endpoint after you enter the GPU name. It can incur charges. Use the [Module 1 Python files](https://github.com/DataTalksClub/production-ai-agents-for-media-generation/tree/main/01-consistent-media-generation-on-serverless-gpus/code) and keep the local `.env` private. Stop the endpoint once the images are saved.

When continuing from Step 4 in the same session, replace the two fixed assignments for `RUN_ID` and `run_dir` in Step 6 with `RUN_ID = run_dir.name`. This keeps the new batch folder active. In Step 7, update `events`, `log_file` and `hourly_rate` for that batch before exporting its results.
