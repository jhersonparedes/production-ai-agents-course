"""Short video generation via Nebius Wan endpoints (sync API).

Designed to sit next to the course's image.py. Requires requests.
No credentials are saved; use a separate endpoint for each model.
"""
from __future__ import annotations

import hashlib
import json
import mimetypes
import time
from pathlib import Path

import requests

WAN_T2V = "Wan-AI/Wan2.1-T2V-1.3B-Diffusers"
WAN_I2V = "Wan-AI/Wan2.2-I2V-A14B-Diffusers"


class VideoGenerator:
    def __init__(self, endpoint: str, token: str, model: str = WAN_T2V):
        self.endpoint = endpoint.strip().rstrip("/").removesuffix("/v1")
        if not self.endpoint.startswith("https://") or not token:
            raise ValueError("Provide the HTTPS endpoint URL and its token")
        if model not in (WAN_T2V, WAN_I2V):
            raise ValueError("Unsupported model for this client")
        self.model = model
        self.headers = {"Authorization": f"Bearer {token}"}
        self.last_s: float | None = None

    def wait_ready(self, deadline_s: int = 900):
        """Check that the requested model is listed before generating."""
        deadline = time.monotonic() + deadline_s
        while (remaining := deadline - time.monotonic()) > 0:
            try:
                response = requests.get(
                    f"{self.endpoint}/v1/models", headers=self.headers,
                    timeout=min(30, remaining),
                )
                if response.status_code not in (429, 502, 503, 504):
                    response.raise_for_status()
                    ids = [m.get("id") for m in response.json().get("data", [])]
                    if self.model in ids:
                        return
                    if ids:
                        raise ValueError(f"Wrong endpoint model: {ids}")
            except (requests.ConnectionError, requests.Timeout):
                pass
            time.sleep(min(5, max(0, deadline - time.monotonic())))
        raise TimeoutError("Model not ready; inspect Nebius logs before retrying")

    def generate_video(
        self, prompt: str, *, out: str | Path = "runs/first-video.mp4",
        input_reference: str | Path | None = None, size: str = "832x480",
        num_frames: int = 17, fps: int = 16, num_inference_steps: int = 20,
        seed: int = 42, timeout: int = 900,
    ) -> Path:
        """Generate a short MP4; use WAN_I2V for an input reference image."""
        self.last_s = None
        if not prompt.strip():
            raise ValueError("Prompt cannot be empty")
        if num_frames < 1 or fps < 1 or num_inference_steps < 1:
            raise ValueError("Frame count, FPS and steps must be positive")
        if (self.model == WAN_I2V) != (input_reference is not None):
            raise ValueError("Only WAN_I2V requires an input reference image")
        path = Path(out)
        if path.suffix.lower() != ".mp4":
            raise ValueError("Output must end in .mp4")
        # Avoid silently replacing a previous, potentially expensive generation.
        if path.exists():
            raise FileExistsError(path)
        fields = dict(model=self.model, prompt=prompt, size=size,
                      num_frames=num_frames, fps=fps,
                      num_inference_steps=num_inference_steps, seed=seed)
        if self.model == WAN_T2V:
            fields.update(guidance_scale=5.0, flow_shift=3.0, boundary_ratio=0.0)
        else:
            fields.update(guidance_scale=1.0, guidance_scale_2=1.0,
                          flow_shift=12.0, boundary_ratio=0.875)
        # requests needs a files argument to encode text fields as multipart.
        parts = {key: (None, str(value)) for key, value in fields.items()}
        if input_reference is not None:
            ref = Path(input_reference)
            mime = mimetypes.guess_type(ref.name)[0]
            if mime not in ("image/png", "image/jpeg"):
                raise ValueError("Use a PNG or JPEG reference image")
            parts["input_reference"] = (ref.name, ref.read_bytes(), mime)
        start = time.perf_counter()
        response = requests.post(f"{self.endpoint}/v1/videos/sync",
                                 headers=self.headers, files=parts,
                                 timeout=timeout)
        self.last_s = time.perf_counter() - start
        response.raise_for_status()
        video = response.content
        # Basic MP4 container signature check; not a complete media validation.
        if len(video) < 12 or video[4:8] != b"ftyp":
            raise ValueError("Expected an MP4 response, not JSON or HTML")
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("xb") as f:
            f.write(video)
        print(f"Generated in {self.last_s:.1f} s | {len(video):,} bytes")
        return path.resolve()


def cached_video(generator: VideoGenerator, folder: str | Path, prompt: str,
                 *, input_reference: str | Path | None = None, **settings) -> Path:
    """Reuse an existing MP4 for the same explicit request settings and image.

    Cache identity does not track server revisions or GPU changes.
    """
    config = dict(size="832x480", num_frames=17, fps=16,
                  num_inference_steps=20, seed=42)
    config.update(settings)
    identity = {"model": generator.model, "endpoint": generator.endpoint,
                "prompt": prompt, "settings": config,
                "reference_sha256": hashlib.sha256(Path(input_reference).read_bytes()).hexdigest()
                if input_reference is not None else None}
    digest = hashlib.sha256(json.dumps(identity, sort_keys=True).encode()).hexdigest()[:20]
    path = Path(folder) / f"video-{digest}.mp4"
    if path.exists():
        with path.open("rb") as f:
            header = f.read(12)
        if len(header) >= 12 and header[4:8] == b"ftyp":
            return path.resolve()
        raise ValueError(f"Invalid cached file; inspect or delete it: {path}")
    return generator.generate_video(prompt, out=path,
                                    input_reference=input_reference, **config)
