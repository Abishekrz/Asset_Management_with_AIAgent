from speech.microphone import record
from speech.whisper_service import transcribe

def speech_to_text():

    audio = record()

    text = transcribe(audio)

    return text