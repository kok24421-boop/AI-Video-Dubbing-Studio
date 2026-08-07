const videoFile = document.getElementById("videoFile");
const uploadBtn = document.getElementById("uploadBtn");
const status = document.getElementById("status");

let allVoices = [];

// ---------------- Upload ----------------

uploadBtn.onclick = async () => {

    if (videoFile.files.length === 0) {
        status.innerHTML = "Please select a video.";
        return;
    }

    const progressBox = document.getElementById("progressBox");
const progressBar = document.getElementById("progressBar");

progressBox.style.display = "block";
progressBar.style.width = "5%";
status.innerHTML = "📤 Uploading Video...";

    const formData = new FormData();

    formData.append("video", videoFile.files[0]);

    const voice = document.querySelector(
        'input[name="voice"]:checked'
    );

    if (voice) {
        formData.append("voice", voice.value);
    }


    progressBar.style.width = "20%";
status.innerHTML = "🎙️ Transcribing...";

setTimeout(() => {
    progressBar.style.width = "40%";
    status.innerHTML = "🌐 Translating...";
}, 1000);

setTimeout(() => {
    progressBar.style.width = "70%";
    status.innerHTML = "🔊 Generating Voice...";
}, 3000);

setTimeout(() => {
    progressBar.style.width = "90%";
    status.innerHTML = "🎬 Merging Video...";
}, 5000);

    const res = await fetch("/upload", {
        method: "POST",
        body: formData
    });

    progressBar.style.width = "100%";
status.innerHTML = "✅ Completed";

    const result = await res.json();

    progressBar.style.width = "100%";
status.innerHTML = "✅ Completed";

const video = document.getElementById("videoPreview");
const download = document.getElementById("downloadBtn");

video.src = "/" + result.video.replace(/\\/g, "/");
video.style.display = "block";

download.href = "/download";
download.style.display = "inline-block";

};

// ---------------- Voice Card ----------------

function renderVoices(list){

    const grid = document.querySelector(".voice-grid");

    grid.innerHTML = "";

    list.forEach(v=>{

        const icon =
        v.gender=="Female" ? "👩" : "👨";

        grid.innerHTML += `

<label class="voice-card">

<input
type="radio"
name="voice"
value="${v.name}">

<div class="card">

<div class="avatar">
${icon}
</div>

<div class="info">

<h3>${v.label}</h3>

<p>${v.desc}</p>

<button
type="button"
class="preview"
onclick="previewVoice('${v.name}')">

▶ Preview

</button>

</div>

</div>

</label>

`;

    });

}

// ---------------- Load Voices ----------------

async function loadVoices() {

    const res = await fetch("/voices");
    const voices = await res.json();

    allVoices = [];

    voices.forEach(v => {

        if (
            v.name === "my-MM-ThihaNeural" ||
            v.name === "my-MM-NilarNeural" ||
            v.name === "en-US-AndrewMultilingualNeural" ||
            v.name === "en-US-BrianMultilingualNeural" ||
            v.name === "en-US-AvaMultilingualNeural" ||
            v.name === "en-US-EmmaMultilingualNeural"
        ) {

            if (v.name === "my-MM-ThihaNeural") {
                v.label = "Thiha";
                v.desc = "Myanmar Male";
            }

            if (v.name === "my-MM-NilarNeural") {
                v.label = "Nilar";
                v.desc = "Myanmar Female";
            }

            if (v.name === "en-US-AndrewMultilingualNeural") {
                v.label = "Andrew";
                v.desc = "English Male";
            }

            if (v.name === "en-US-BrianMultilingualNeural") {
                v.label = "Brian";
                v.desc = "English Male";
            }

            if (v.name === "en-US-AvaMultilingualNeural") {
                v.label = "Ava";
                v.desc = "English Female";
            }

            if (v.name === "en-US-EmmaMultilingualNeural") {
                v.label = "Emma";
                v.desc = "English Female";
            }

            allVoices.push(v);
        }

    });

    renderVoices(allVoices);

}

loadVoices();

async function previewVoice(voice){

    const res = await fetch("/preview",{

        method:"POST",

        headers:{
            "Content-Type":"application/json"
        },

        body:JSON.stringify({
            voice:voice
        })

    });

    const blob = await res.blob();

    const url = URL.createObjectURL(blob);

    const audio = new Audio(url);

    audio.play();

}