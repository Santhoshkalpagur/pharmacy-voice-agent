from fastapi import APIRouter
from fastapi.responses import Response
from twilio.twiml.voice_response import VoiceResponse, Connect

router = APIRouter()


@router.post("/incoming-call")
async def incoming_call():

    print("=" * 60)
    print("Incoming call received")
    print("=" * 60)

    response = VoiceResponse()

    connect = Connect()

    connect.stream(
        url="wss://colonize-respect-graded.ngrok-free.dev/ws/voice"
    )

    response.append(connect)

    print("Returning TwiML:")
    print(str(response))

    return Response(
        content=str(response),
        media_type="application/xml"
    )
