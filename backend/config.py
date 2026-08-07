import os
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
OUTPUT_FOLDER = os.path.join(BASE_DIR, "outputs")
TEMP_FOLDER = os.path.join(BASE_DIR, "temp")
SUBTITLE_FOLDER = os.path.join(BASE_DIR, "subtitles")

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
CRIKK_API_TOKEN = os.getenv("CRIKK_API_TOKEN")
CRIKK_USER_ID = os.getenv("CRIKK_USER_ID")
CRIKK_BASE_URL = os.getenv("CRIKK_BASE_URL")

FFMPEG_PATH = "ffmpeg"
FFPROBE_PATH = "ffprobe"