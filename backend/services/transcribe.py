import whisper

# Better accuracy than "base"
model = whisper.load_model("small")


def transcribe_video(video_path):

    result = model.transcribe(
        video_path,
        language="zh",
        fp16=False,
        verbose=False
    )

    segments = []

    for seg in result["segments"]:

        text = seg["text"].strip()

        if not text:
            continue

        segments.append({
            "start": float(seg["start"]),
            "end": float(seg["end"]),
            "text": text
        })

    return {
        "text": result["text"].strip(),
        "segments": segments
    }
