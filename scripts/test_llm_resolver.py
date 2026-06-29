import asyncio
import sys

# Ensure backend path is in sys.path
sys.path.append(r"D:\pharmacy_voice_agent\backend")

from app.services.medicine_llm_resolver import MedicineLLMResolver


async def main():

    resolver = MedicineLLMResolver()

    query = "Dollar 650"
    candidates = ["Dolo 500 mg", "Dolo 650 mg", "Crocin 650 mg", "Calpol 650 mg"]

    print("User query:", query)
    print("Candidates:", candidates)

    result = await resolver.resolve(query, candidates)

    print("Result:", result)


if __name__ == "__main__":
    asyncio.run(main())