
from faster_whisper import WhisperModel
from pathlib import Path
import json


def transcribe_audio(audio_path):
    # Choose the Whisper model
    model = WhisperModel(
        "base",
        device="cpu",
        compute_type="int8"
    )

    # Convert speech into text
    segments, info = model.transcribe(
        str(audio_path),
        beam_size=5
    )

    transcript = []

    for segment in segments:
        transcript.append({
            "start": round(segment.start, 2),
            "end": round(segment.end, 2),
            "text": segment.text.strip()
        })

    return {
        "language": info.language,
        "segments": transcript
    }


if __name__ == "__main__":
    audio_file = Path("ai/outputs/lecture.wav")

    result = transcribe_audio(audio_file)

    output_file = Path("ai/outputs/transcript.json")
    output_file.parent.mkdir(parents=True, exist_ok=True)

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(result, file, indent=4, ensure_ascii=False)

    print(f"Transcription saved to {output_file}")
