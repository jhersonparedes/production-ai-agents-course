# Production AI Agents for Generative Media

Learning portfolio for the [DataTalks.Club course](https://github.com/DataTalksClub/production-ai-agents-for-media-generation), exploring serverless GPU inference, autonomous media agents, quality evaluation and reliable production workflows.

## Featured project · The Last Inhabitant

A cinematic mystery about a teenager exploring an intact but unexpectedly deserted city. The project is evolving from an image storyboard and individual video clips into a short film intended for social media.

[Original storyboard](module-01/image-generation/images/storyboard.png) · [Video clips](module-01/video-generation/videos/) · [Multi-agent experiment](module-02/README.md#personal-project--the-last-inhabitant) · [Batch production and recovery](module-03/README.md)

![The Deserted City — cinematic establishing shot](module-02/assets/personal-project/qwen_20261214-171151_321.png)

## Course progress

| Module | Focus | Work |
| --- | --- | --- |
| 01 | Consistent media generation on serverless GPUs | [Image and video experiments](module-01/README.md) |
| 02 | Multi-agent media workflows | [Homework 2 and personal project](module-02/README.md) |
| 03 | Batch media generation at scale | [Homework 3 · Recovery and quality control](module-03/README.md) |
| 04 | Evaluation, observability and production | [Workspace](module-04/) |

## Selected experimental results

| Experiment | Result |
| --- | --- |
| Module 1 · Image generation | 10 images; median 3.37045885 s per image |
| Module 1 · Projected image cost (1,000 images) | USD 0.000798536 per image |
| Module 1 · Image-to-video | 10 clips, 10 s each; median generation time 157.99 s per clip |
| Module 1 · Approximate video run cost | USD 1.37 total, based on run logs |
| Module 2 · GPU Job generation | 6 registered outputs; 3 unique saved paths due to a collision |
| Module 2 · Estimated cost per registered image | USD 0.042456 |
| Module 2 · Judge consistency | 15/15 reference verdicts matched in the recorded experiment |
| Module 2 · Personal keyframes | 2/2 approved by an independent judge |
| Module 3 · Batch production | 25 of 200 illustrations completed; 6/25 approved (24%); stopped below the 60% quality threshold |
| Module 3 · Interruption recovery | 5 original illustrations preserved; 20 recovered; 0 redundant regenerations |
| Module 3 · Recorded run | 23.704362 min; peak of 1 Spot Job; estimated total cost USD 0.491042570 |

These are experiment-specific measurements and estimates, not general performance guarantees. Details and limitations are documented in each module.

## Notebooks

- [Module 1 · Image generation](module-01/image-generation/notebooks/homework-1-images.ipynb)
- [Module 1 · Video generation](module-01/video-generation/notebooks/the-last-inhabitant-videos.ipynb)
- [Module 2 · Multi-agent media workflows](module-02/notebooks/homework-2.ipynb)
- [Module 3 · Factory Scale Challenge](module-03/notebooks/Homework-3.ipynb) · [Production summary](module-03/results/summary.json)

## Acknowledgments

Course materials and adapted utilities originate from [DataTalks.Club and Nebius](https://github.com/DataTalksClub/production-ai-agents-for-media-generation). See the [upstream MIT license](https://github.com/DataTalksClub/production-ai-agents-for-media-generation/blob/main/LICENSE) and the [Module 2 attribution](module-02/README.md#attribution-and-license) and [Module 3 attribution](module-03/README.md#attribution-and-license). Personal experiments and generated assets are documented separately from the course fixtures.
