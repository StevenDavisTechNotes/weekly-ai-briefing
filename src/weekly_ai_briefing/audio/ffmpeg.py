"""Converts between raw samples and audio files with the bundled ffmpeg."""

import subprocess
from collections.abc import Sequence
from pathlib import Path

import imageio_ffmpeg
import numpy as np

from weekly_ai_briefing.config import MP3_BITRATE_KBPS

WHISPER_RATE = 16000


def run_ffmpeg(args: Sequence[str], data: bytes | None = None) -> bytes:
    """Runs ffmpeg with args, feeding data to its stdin; returns what it writes to stdout."""
    command = [imageio_ffmpeg.get_ffmpeg_exe(), "-loglevel", "error", *args]
    return subprocess.run(command, input=data, capture_output=True, check=True).stdout


def encode_mp3(samples: np.ndarray, rate: int, mp3_path: Path) -> None:
    """Encodes samples as a mono CBR mp3 at MP3_BITRATE_KBPS."""
    pcm = (np.clip(samples, -1.0, 1.0) * 32767).astype("<i2").tobytes()  # cSpell: ignore tobytes
    run_ffmpeg(
        [
            "-y",
            "-f",
            "s16le",
            "-ar",
            str(rate),
            "-ac",
            "1",
            "-i",
            "pipe:0",
            "-codec:a",
            "libmp3lame",  # cSpell: ignore libmp
            "-b:a",
            f"{MP3_BITRATE_KBPS}k",
            str(mp3_path),
        ],
        pcm,
    )


def to_whisper_samples(samples: np.ndarray, rate: int) -> np.ndarray:
    """Mono float32 samples at Whisper's rate; faster-whisper 1.2.1's own decoder does not run with av 19."""
    output = run_ffmpeg(
        ["-f", "f32le", "-ar", str(rate), "-ac", "1", "-i", "pipe:0", "-f", "f32le", "-ac", "1"]
        + ["-ar", str(WHISPER_RATE), "pipe:1"],
        samples.astype("<f4").tobytes(),
    )
    return np.frombuffer(output, dtype=np.float32)


def decode_mp3(mp3: Path) -> np.ndarray:
    """The mp3 as mono float32 samples at Whisper's 16 kHz."""
    output = run_ffmpeg(["-i", str(mp3), "-f", "f32le", "-ac", "1", "-ar", str(WHISPER_RATE), "pipe:1"])
    return np.frombuffer(output, dtype=np.float32)
