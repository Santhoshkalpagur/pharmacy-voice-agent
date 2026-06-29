import base64
from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from app.voice.deepgram_handler import DeepgramHandler
from app.voice.voice_pipeline import VoicePipeline

pipeline = VoicePipeline()
router = APIRouter()


@router.websocket("/ws/voice")
async def voice_socket(websocket: WebSocket):

    await websocket.accept()

    print("Twilio Connected")

    async def transcript_callback(transcript):

        reply = await pipeline.process(
            "+919876543210",
            transcript,
        )

        print()

        print("AI:", reply)

    deepgram = DeepgramHandler()
    await deepgram.connect(transcript_callback)
    print("Ready to receive audio")

    try:
        while True:

            message = await websocket.receive_json()

            event = message["event"]

            if event != "media":
                print(event)

            if event == "media":

                audio = base64.b64decode(
                    message["media"]["payload"]
                )

                await deepgram.send_audio(audio)

    except WebSocketDisconnect:

        print("Disconnected")
        await deepgram.close()

    except Exception as e:

        print("WebSocket Error:", e)
        await deepgram.close()