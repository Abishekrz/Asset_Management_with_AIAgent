import sounddevice as sd
import soundfile as sf

SAMPLE_RATE = 16000

def record(seconds=5):

    print("Listening...")

    audio = sd.rec(
        int(seconds * SAMPLE_RATE),
        samplerate=SAMPLE_RATE,
        channels=1
    )

    sd.wait()

    sf.write(
        "voice.wav",
        audio,
        SAMPLE_RATE
    )

    return "voice.wav"