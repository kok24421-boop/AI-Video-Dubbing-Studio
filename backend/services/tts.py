from pydub import AudioSegment
from pydub.silence import detect_leading_silence
import requests
import subprocess
import tempfile
import os
import time
from dotenv import load_dotenv
from pydub import AudioSegment

load_dotenv()

API_TOKEN = os.getenv("CRIKK_API_TOKEN")
USER_ID = int(os.getenv("CRIKK_USER_ID"))
BASE_URL = "https://crikk.com"


def download_tts(text, voice):

    payload = {
        "api_token": API_TOKEN,
        "user_id": USER_ID,
        "text": text,
        "voice_name": voice
    }

    r = requests.post(
        f"{BASE_URL}/generate-audio",
        json=payload
    )

    if r.status_code != 202:
        raise Exception(r.text)

    job = r.json()["job_id"]

    while True:

        time.sleep(1)

        res = requests.get(
            f"{BASE_URL}/generate-audio/status/{job}"
        )

        if res.headers.get(
            "content-type",
            ""
        ).startswith("audio/mpeg"):

            temp = tempfile.NamedTemporaryFile(
                suffix=".mp3",
                delete=False
            )

            temp.write(res.content)
            temp.close()

            audio = AudioSegment.from_mp3(
                temp.name
            )

            silence = detect_leading_silence(
                audio,
                silence_threshold=-40,
                chunk_size=5
            )

            if silence > 0:
                audio = audio[silence:]

            audio.export(
                temp.name,
                format="mp3"
            )

            return temp.name

        time.sleep(1)

def generate_tts(segments, output_file, voice):

    merged = AudioSegment.empty()

    for seg in segments:

        temp_file = download_tts(seg["text"], voice)

        speech = AudioSegment.from_mp3(temp_file)

        target_duration = int(
            (seg["end"] - seg["start"]) * 1000
        )

        current_duration = len(speech)

        if current_duration > 0:

            speed = current_duration / target_duration

            # FFmpeg atempo supports about 0.5–2.0
            speed = max(0.5, min(2.0, speed))

            fixed_file = temp_file.replace(".mp3", "_fixed.mp3")

            subprocess.run(
                [
                    "ffmpeg",
                    "-y",
                    "-i", temp_file,
                    "-filter:a", f"atempo={speed}",
                    fixed_file
                ],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                check=True
            )

            speech = AudioSegment.from_mp3(fixed_file)

            os.remove(fixed_file)

# Segment start time (ms)
        start_time = int(seg["start"] * 1000)

        # Current merged length
        current_time = len(merged)

        # Add silence before speech
        if start_time > current_time:
            merged += AudioSegment.silent(
                duration=start_time - current_time
            )

        # Add speech
        merged += speech

        os.remove(temp_file)

    merged.export(
        output_file,
        format="mp3"
    )

    return output_file