import os
from pydub import AudioSegment
from services.tts import generate_tts


def generate_synced_audio(segments):

    temp_dir = "backend/temp"
    os.makedirs(temp_dir, exist_ok=True)

    merged = AudioSegment.silent(duration=0)
    updated_segments = []

    current_time = 0

    for i, seg in enumerate(segments):

        temp_file = os.path.join(temp_dir, f"{i}.mp3")

        # Generate one segment
        generate_tts(seg["text"], temp_file)

        audio = AudioSegment.from_mp3(temp_file)

        duration = len(audio)

        updated_segments.append({
            "start": current_time / 1000,
            "end": (current_time + duration) / 1000,
            "text": seg["text"]
        })

        merged += audio
        current_time += duration

    output_file = "backend/outputs/voice.mp3"
    merged.export(output_file, format="mp3")

    return output_file, updated_segments