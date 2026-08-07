from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def transcribe_video(video_path):
    with open(video_path, "rb") as audio_file:
        transcript = client.audio.transcriptions.create(
            model="gpt-4o-mini-transcribe",
            file=audio_file
        )

    return {
        "text": transcript.text,
        "segments": [
            {
                "start": 0,
                "end": 99999,
                "text": transcript.text
            }
        ]
    }