from faster_whisper import WhisperModel

print("Loading Whisper...")
print("Device = CPU")

model = WhisperModel(
    "small",
    device="cuda",
    compute_type="int8"
)

print("Whisper Loaded")


def transcribe(audio_file):

    print("Transcribing:", audio_file)

    segments, info = model.transcribe(
        audio_file,
        language="en"
    )

    text = ""

    for segment in segments:
        text += segment.text + " "

    return text.strip()
