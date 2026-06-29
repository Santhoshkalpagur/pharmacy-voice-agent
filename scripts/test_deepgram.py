import asyncio

from app.voice.deepgram_handler import DeepgramHandler


async def callback(text):

    print("Callback:", text)


async def main():

    dg = DeepgramHandler()

    await dg.connect(callback)

    print("Connected")

    while True:

        await asyncio.sleep(1)


asyncio.run(main())