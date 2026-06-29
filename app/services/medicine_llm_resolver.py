import json

from app.services.llm.factory import get_llm


class MedicineLLMResolver:

    def __init__(self):

        self.llm = get_llm()

    async def resolve(
        self,
        user_query: str,
        candidates: list[str],
    ):

        prompt = f"""
You are a medicine resolver.

The speech recognition may have made mistakes.

User said:

{user_query}

Possible medicines in our inventory:

{json.dumps(candidates, indent=2)}

Rules:

1. Choose ONLY from the candidate list.
2. If one medicine is clearly intended, return it.
3. If unsure, return NONE.
4. Return ONLY JSON.

Example:

{{
    "medicine":"Dolo 650 mg",
    "confidence":98
}}

or

{{
    "medicine":null,
    "confidence":0
}}
"""

        response = await self.llm.generate(prompt)

        return json.loads(response)