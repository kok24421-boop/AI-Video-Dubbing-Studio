from flask import Flask, render_template, request, jsonify, send_file, send_from_directory
from dotenv import load_dotenv
import os
import requests

from services.transcribe import transcribe_video
from services.translate import translate_segments
from services.subtitle import create_srt
from services.tts import generate_tts
from services.tts import download_tts
from services.video import merge_video

load_dotenv()

app = Flask(
    __name__,
    template_folder="../frontend/templates",
    static_folder="../frontend/static"
)

app.config["UPLOAD_FOLDER"] = "backend/uploads"
app.config["OUTPUT_FOLDER"] = "backend/outputs"
app.config["MAX_CONTENT_LENGTH"] = 1024 * 1024 * 1024

os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)
os.makedirs(app.config["OUTPUT_FOLDER"], exist_ok=True)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload():

    if "video" not in request.files:
        return "No video selected", 400

    file = request.files["video"]

    voice = request.form.get("voice", "my-MM-ThihaNeural")

    print("Selected Voice:", voice)

    if file.filename == "":
        return "No file selected", 400

    video_path = os.path.join(
    app.config["UPLOAD_FOLDER"],
    "video.mp4"
)

    file.save(video_path)

    # 1. Speech -> Text
    result = transcribe_video(video_path)

    # 2. Chinese -> Burmese
    translated = translate_segments(result["segments"])

    # 3. Subtitle
    srt_path = os.path.join(
        app.config["OUTPUT_FOLDER"],
        "subtitle.srt"
    )

    create_srt(translated, srt_path)

    # 4. Burmese TTS
    audio_path = os.path.join(
    app.config["OUTPUT_FOLDER"],
    "voice.mp3"
    )

    generate_tts(
    translated,
    audio_path,
    voice
)

    # 5. Final Video
    final_video = os.path.join(
        app.config["OUTPUT_FOLDER"],
        "final.mp4"
    )

    merge_video(
        video_path,
        audio_path,
        srt_path,
        final_video
    )

    
    return jsonify({
    "message": "Success",
    "video": "/outputs/final.mp4",
    "subtitle": "/outputs/subtitle.srt",
    "audio": "/outputs/voice.mp3"
})


@app.route("/voices")
def voices():

    try:
        r = requests.get(
            "https://crikk.com/generate-audio/voice-list",
            timeout=10
        )

        data = r.json()
        return jsonify(data["voices"])

    except Exception as e:
        return jsonify({"error": str(e)}), 500

    
@app.route("/outputs/<path:filename>")
def outputs(filename):
    return send_from_directory(
        app.config["OUTPUT_FOLDER"],
        filename
    )
    
@app.route("/preview", methods=["POST"])
def preview():

    voice = request.json["voice"]

    temp = download_tts(
        "မင်္ဂလာပါ။ ဒီအသံက နမူနာအသံ ဖြစ်ပါတယ်။",
        voice
    )

    return send_file(
        temp,
        mimetype="audio/mpeg"
    )

@app.route("/download")
def download():
    return send_file(
        "outputs/final.mp4",
        as_attachment=True
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)