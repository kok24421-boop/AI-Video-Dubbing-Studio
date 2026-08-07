from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

SYSTEM_PROMPT = """
You are a professional Chinese-to-Burmese subtitle translator.

Your job is to translate ANY Chinese video into natural Burmese.

Rules:

- Understand the whole conversation before translating.
- Never translate word by word.
- Translate like a professional Myanmar movie subtitle translator.
- Preserve the original meaning and emotion.
- Rewrite naturally when needed.
- Keep names, places and relationships consistent.
- Use natural spoken Burmese.
- Keep one translated subtitle for one original subtitle.
- Return ONLY Burmese.
- Do not explain.
- Do not add numbering.
"""


def translate_segments(segments):

    texts = [seg["text"].strip() for seg in segments]

    prompt = "\n".join(
        f"{i+1}. {text}"
        for i, text in enumerate(texts)
    )

    response = client.chat.completions.create(
        model="gpt-5.5",
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    content = response.choices[0].message.content.strip()

    lines = []

    for line in content.splitlines():

        line = line.strip()

        if not line:
            continue

        if line[:3].replace(".", "").isdigit() and "." in line:
            line = line.split(".", 1)[1].strip()

        lines.append(line)

    while len(lines) < len(segments):
        lines.append("")

    if len(lines) > len(segments):
        lines = lines[:len(segments)]

    translated = []

    for seg, text in zip(segments, lines):
        translated.append({
            "start": seg["start"],
            "end": seg["end"],
            "text": text
        })

    return translated