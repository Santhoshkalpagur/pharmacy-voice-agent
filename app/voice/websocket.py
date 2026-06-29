import base64
from fastapi import APIRouter, WebSocket, WebSocketDisconnect

router = APIRouter()

@router.websocket("/ws/voice")
async def voice_socket(websocket: WebSocket):

    await websocket.accept()

    print("Twilio Connected")

    try:
        while True:

            message = await websocket.receive_json()

            event = message["event"]

            print(event)

            if event == "media":

                audio = base64.b64decode(
                    message["media"]["payload"]
                )

                print(f"Received {len(audio)} bytes")

    except WebSocketDisconnect:

        print("Disconnected")