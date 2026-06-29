import asyncio
import sys

# Ensure backend path is in sys.path
sys.path.append(r"D:\pharmacy_voice_agent\backend")

from app.voice.voice_pipeline import VoicePipeline


async def main():

    pipeline = VoicePipeline()

    transcript = "I need 10 strips of Dolo 650"
    print("Transcript:", transcript)

    reply = await pipeline.process("+919876543210", transcript)

    print("AI:", reply)


if __name__ == "__main__":
    asyncio.run(main())
