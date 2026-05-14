#!/usr/bin/env python3

from __future__ import annotations

import os
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parent
LAB_ROOT = ROOT.parent
MEDIA_DIR = LAB_ROOT / "media"
FRESH_DIR = ROOT / "fresh"
RENDER_DIR = ROOT / "render"
OUTPUT_FILE = LAB_ROOT / "lab1-camunda-demo.mp4"


SLIDES = [
    {
        "image": FRESH_DIR / "00-title-slide.png",
        "caption": "",
        "duration": 6,
    },
    {
        "image": FRESH_DIR / "05-environment-slide.png",
        "caption": "",
        "duration": 7,
    },
    {
        "image": MEDIA_DIR / "step-01-login-page.png",
        "caption": "Đăng nhập Camunda Tasklist bằng tài khoản demo/demo.",
        "duration": 4,
    },
    {
        "image": MEDIA_DIR / "step-03-tasklist-clean.png",
        "caption": "Tasklist được dọn sạch để bắt đầu demo đúng từ đầu quy trình.",
        "duration": 4,
    },
    {
        "image": FRESH_DIR / "02-start-process-dialog.png",
        "caption": "Mở Start process và chọn quy trình xử lý đơn thuốc OTC đa kênh.",
        "duration": 5,
    },
    {
        "image": FRESH_DIR / "03-start-form.png",
        "caption": "Hoàn tất form Tiếp nhận đơn OTC để khởi tạo case thật trên quy trình version 9.",
        "duration": 5,
    },
    {
        "image": FRESH_DIR / "09-ai-agent-decision-slide.png",
        "caption": "",
        "duration": 8,
    },
    {
        "image": FRESH_DIR / "08-cockpit-ai-agent-runtime.png",
        "caption": "Cockpit runtime của version 9 hiển thị đúng các node BPMN và vết chạy của case AI trên server.",
        "duration": 7,
    },
    {
        "image": FRESH_DIR / "06-worker-logs-slide.png",
        "caption": "",
        "duration": 8,
    },
    {
        "image": FRESH_DIR / "10-ai-email-slide.png",
        "caption": "",
        "duration": 8,
    },
    {
        "image": FRESH_DIR / "07-completed-proof-slide.png",
        "caption": "",
        "duration": 7,
    },
]


def build_filter(duration: int, caption: str) -> str:
    filters = [
        "scale=1920:1080:force_original_aspect_ratio=decrease",
        "pad=1920:1080:(ow-iw)/2:(oh-ih)/2:color=#020617",
    ]

    filters.extend(
        [
            "fade=t=in:st=0:d=0.5",
            f"fade=t=out:st={max(duration - 0.5, 0)}:d=0.5",
        ]
    )

    return ",".join(filters)


def run_ffmpeg(args: list[str]) -> None:
    subprocess.run(args, check=True)


def main() -> None:
    RENDER_DIR.mkdir(parents=True, exist_ok=True)

    segment_paths: list[Path] = []

    for index, slide in enumerate(SLIDES, start=1):
        image_path = Path(slide["image"])
        if not image_path.exists():
            raise FileNotFoundError(f"Missing slide image: {image_path}")

        duration = int(slide["duration"])
        caption = str(slide["caption"])
        segment_path = RENDER_DIR / f"segment-{index:02d}.mp4"
        filter_chain = build_filter(duration, caption)

        run_ffmpeg(
            [
                "ffmpeg",
                "-y",
                "-loop",
                "1",
                "-t",
                str(duration),
                "-i",
                str(image_path),
                "-vf",
                filter_chain,
                "-an",
                "-c:v",
                "libx264",
                "-pix_fmt",
                "yuv420p",
                "-preset",
                "medium",
                "-crf",
                "20",
                str(segment_path),
            ]
        )
        segment_paths.append(segment_path)

    concat_path = RENDER_DIR / "segments.txt"
    concat_path.write_text(
        "".join(f"file '{segment_path.as_posix()}'\n" for segment_path in segment_paths),
        encoding="utf-8",
    )

    run_ffmpeg(
        [
            "ffmpeg",
            "-y",
            "-f",
            "concat",
            "-safe",
            "0",
            "-i",
            str(concat_path),
            "-c",
            "copy",
            str(OUTPUT_FILE),
        ]
    )

    print(OUTPUT_FILE)


if __name__ == "__main__":
    main()
