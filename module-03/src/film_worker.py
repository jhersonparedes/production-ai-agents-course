import sys

sys.path.insert(0, "/app")

import batch_inference as worker

worker.SANA = worker.SANA.with_overrides(
    width=1024,
    height=576,
    seed=7,
    num_inference_steps=20,
    guidance_scale=4.5,
    negative_prompt='blurry, low quality, distorted anatomy, extra limbs, duplicate protagonist, crowds, zombies, monsters, destroyed buildings, rural landscapes, dense forest, text, subtitles, watermark, logo'
)

if __name__ == "__main__":
    worker.app()
