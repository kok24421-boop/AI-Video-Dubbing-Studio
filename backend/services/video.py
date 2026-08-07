import subprocess
import os


def merge_video(video_path, audio_path, subtitle_path, output_path):

    subtitle_path = os.path.abspath(subtitle_path)
    subtitle_path = subtitle_path.replace("\\", "/")
    subtitle_path = subtitle_path.replace(":", "\\:")

    style = (
    "FontName=Noto Sans Myanmar,"
    "FontSize=22,"
    "Bold=0,"
    "PrimaryColour=&HFFFFFF&,"
    "OutlineColour=&H000000&,"
    "Outline=1,"
    "Shadow=0,"
    "Alignment=2,"
    "MarginV=35"
)
    

    command = [
        "ffmpeg",
        "-y",

        "-i", video_path,
        "-i", audio_path,


        "-map", "0:v:0",
        "-map", "1:a:0",

        "-c:v", "libx264",
        "-preset", "medium",
        "-crf", "23",

        "-c:a", "aac",
        "-b:a", "192k",

        "-shortest",

        output_path
    ]

    subprocess.run(
        command,
        check=True,
        capture_output=True,
        text=True
    )