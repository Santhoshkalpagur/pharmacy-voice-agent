import asyncio
import sys

# Ensure backend path is in sys.path
sys.path.append(r"D:\pharmacy_voice_agent\backend")

from app.voice.voice_pipeline import VoicePipeline


async def main():

    pipeline = VoicePipeline()

    print("========================================")
    print("SCENARIO 1: Stock Availability Check")
    print("========================================")
    phone1 = "+910000000001"

    transcript1 = "Do you have Calpol?"
    print(f"User ({phone1}): {transcript1}")
    reply1 = await pipeline.process(phone1, transcript1)
    print(f"AI: {reply1}\n")

    print("========================================")
    print("SCENARIO 2: Memory & Context Processing")
    print("========================================")
    phone2 = "+910000000002"

    transcript2_a = "Need Dolo 650."
    print(f"User ({phone2}): {transcript2_a}")
    reply2_a = await pipeline.process(phone2, transcript2_a)
    print(f"AI: {reply2_a}\n")

    transcript2_b = "Make it 20."
    print(f"User ({phone2}): {transcript2_b}")
    reply2_b = await pipeline.process(phone2, transcript2_b)
    print(f"AI: {reply2_b}\n")

    print("========================================")
    print("SCENARIO 3: Ambiguous Request & Clarification Loop")
    print("========================================")
    phone3 = "+910000000003"

    transcript3_a = "Need Dolo."
    print(f"User ({phone3}): {transcript3_a}")
    reply3_a = await pipeline.process(phone3, transcript3_a)
    print(f"AI: {reply3_a}\n")

    transcript3_b = "650"
    print(f"User ({phone3}): {transcript3_b}")
    reply3_b = await pipeline.process(phone3, transcript3_b)
    print(f"AI: {reply3_b}\n")


if __name__ == "__main__":
    asyncio.run(main())
