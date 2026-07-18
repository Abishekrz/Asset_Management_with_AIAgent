from fastapi import APIRouter, UploadFile, File, Form
import shutil
import os

from speech.whisper_service import transcribe
from services.pipeline_service import process_command

router = APIRouter()


@router.post("/process")
async def process(

    audio: UploadFile = File(None),

    text: str = Form(None)

):
    audio_path = None

    try:
        if audio:

            os.makedirs("uploads", exist_ok=True)

            audio_path = os.path.join(
                "uploads",
                audio.filename
            )

            with open(audio_path, "wb") as buffer:

                shutil.copyfileobj(
                    audio.file,
                    buffer
                )

            text = transcribe(audio_path)

            print("Speech :", text)

        if not text:

            return {
                "success": False,
                "error": "No input received."
            }
        result = process_command(text)
        print(result)

        if not result.get("success"):
            return result

        response = {
            "success": True,
            "action": result.get("action", "open_modal"),
            "tool": result.get("tool"),
            "arguments": result.get("arguments", {})
        }

        for key in ["page", "intent", "message"]:
            if key in result:
                response[key] = result[key]

        return response
    finally:
        if audio_path and os.path.exists(audio_path):
            os.remove(audio_path)
