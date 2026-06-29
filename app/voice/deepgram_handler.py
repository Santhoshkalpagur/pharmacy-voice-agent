import asyncio
import json
import os

import websockets
from dotenv import load_dotenv

load_dotenv()


class DeepgramHandler:

    def __init__(self):

        self.ws = None

        self.callback = None

        self.receive_task = None

    async def connect(
        self,
        transcript_callback,
    ):

        self.callback = transcript_callback

        print("Connecting to Deepgram...")

        self.ws = await websockets.connect(
            "wss://api.deepgram.com/v1/listen"
            "?model=nova-3"
            "&encoding=mulaw"
            "&sample_rate=8000"
            "&channels=1"
            "&interim_results=false"
            "&endpointing=300"
            "&smart_format=true",
            extra_headers={
                "Authorization": f"Token {os.getenv('DEEPGRAM_API_KEY')}"
            },
        )

        print("Deepgram Connected ")

        self.receive_task = asyncio.create_task(
            self.receive_loop()
        )

    async def receive_loop(self):

        async for message in self.ws:

            print("DG RAW:", message)

            data = json.loads(message)

            if "channel" not in data:
                continue

            transcript = (
                data["channel"]["alternatives"][0]["transcript"]
            )

            if transcript:

                print("\nTranscript:", transcript)

                if self.callback:

                    await self.callback(transcript)

    async def send_audio(
        self,
        audio: bytes,
    ):

        if self.ws:

            await self.ws.send(audio)

    async def close(self):

        if self.receive_task:

            self.receive_task.cancel()

        if self.ws:

            await self.ws.close()