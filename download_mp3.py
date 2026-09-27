#!/usr/bin/env python3
"""Download a YouTube video as an MP3 file using yt-dlp + bundled ffmpeg."""

import subprocess
import sys
from pathlib import Path

DEFAULT_OUTPUT_DIR = r"C:\Users\ajelacn\Downloads"


def get_ffmpeg_path():
    """Resolve bundled ffmpeg binary via imageio-ffmpeg."""
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except ImportError:
        print("ERROR: imageio-ffmpeg is not installed.")
        print("Install it with:")
        print(f'  & "{sys.executable}" -m pip install imageio-ffmpeg')
        sys.exit(1)


def main():
    if len(sys.argv) < 2:
        print("Usage: download_mp3.py <YouTube_URL> [output_directory]")
        print(f"Default output directory: {DEFAULT_OUTPUT_DIR}")
        sys.exit(1)

    url = sys.argv[1]
    output_dir = sys.argv[2] if len(sys.argv) > 2 else DEFAULT_OUTPUT_DIR

    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    ffmpeg_path = get_ffmpeg_path()
    print(f"ffmpeg: {ffmpeg_path}")
    print(f"URL: {url}")
    print(f"Output: {output_path}")
    print()

    cmd = [
        sys.executable, "-m", "yt_dlp",
        "--no-check-certificate",
        "--no-playlist",
        "--extract-audio",
        "--audio-format", "mp3",
        "--audio-quality", "0",
        "--ffmpeg-location", ffmpeg_path,
        "-o", str(output_path / "%(title)s.%(ext)s"),
        url,
    ]

    result = subprocess.run(cmd)
    if result.returncode != 0:
        print(f"\nFAILED with exit code {result.returncode}")
        sys.exit(result.returncode)

    print(f"\nDone. MP3 saved to {output_path}")


if __name__ == "__main__":
    main()
