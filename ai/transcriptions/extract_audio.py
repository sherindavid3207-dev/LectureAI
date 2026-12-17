
import subprocess
from pathlib import Path


def extract_audio(video_path, audio_path):

    video_path = Path(video_path)
    audio_path = Path(audio_path)

    if not video_path.exists():
        raise FileNotFoundError(f"Video not found: {video_path}")

    audio_path.parent.mkdir(parents=True, exist_ok=True)

    command = [
        "ffmpeg",
        "-i", str(video_path),
        "-vn",
        "-ac", "1",
        "-ar", "16000",
        "-c:a", "pcm_s16le",
        "-y",
        str(audio_path)
    ]

    subprocess.run(command, check=True)

    print("Audio extracted successfully!")


if __name__ == "__main__":
    extract_audio(
        "ai/samples/lecture.mp4",
        "ai/outputs/lecture.wav"
    )
