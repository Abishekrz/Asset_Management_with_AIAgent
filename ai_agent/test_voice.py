from speech.voice_pipeline import speech_to_text

while True:

    input("Press Enter...")

    text = speech_to_text()

    print()

    print(text)