import srt
from datetime import timedelta
import textwrap


def create_srt(segments, output_file):

    subtitles = []

    index = 1

    for seg in segments:

        text = seg["text"].strip()

        # တစ်ကြောင်း 18 လုံးပဲ
        lines = textwrap.wrap(text, width=18)

        # အများဆုံး 2 ကြောင်း
        if len(lines) > 2:
            second = " ".join(lines[1:])
            lines = [lines[0], second]

        text = "\n".join(lines)

        subtitles.append(
            srt.Subtitle(
                index=index,
                start=timedelta(seconds=seg["start"]),
                end=timedelta(seconds=seg["end"]),
                content=text
            )
        )

        index += 1

    with open(output_file, "w", encoding="utf-8") as f:
        f.write(srt.compose(subtitles))