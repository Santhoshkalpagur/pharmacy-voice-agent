import json
from groq import RateLimitError

from app.services.llm.base import BaseLLM
from app.services.llm.key_manager import GroqKeyManager
from app.services.llm.context_builder import build_context


class GroqService(BaseLLM):

    def __init__(self):

        self.key_manager = GroqKeyManager()

    async def generate_actions(
        self,
        message: str,
        session=None,
        candidate_medicines: list = None,
    ):

        while True:
            try:
                item = self.key_manager.get_client()
            except Exception:
                return {
                    "success": False,
                    "error": "All Groq API keys are currently on cooldown."
                }

            client = item["client"]
            api_key = item["key"]

            context = ""
            if session is not None:
                context = build_context(session)

            current_state_val = session.current_state if session is not None else "COLLECTING"

            system_prompt = (
                "You are an AI pharmacy ordering assistant.\n\n"
                f"CURRENT SESSION STATE: '{current_state_val}'\n\n"
                "The speech recognizer may make mistakes.\n"
                f"Possible medicines from our inventory:\n{candidate_medicines or []}\n\n"
                "If the user's medicine resembles one of these, choose that exact medicine name. "
                "Never invent medicine names. If none match, return medicine as null.\n\n"
                "You must respond ONLY with a valid JSON object matching this schema:\n\n"
                "{\n"
                '  "actions": [\n'
                "    {\n"
                '      "action": "ADD_ITEM" | "REMOVE_ITEM" | "UPDATE_QUANTITY" | "CONFIRM_ORDER" | "GET_SUMMARY" | "CHECK_AVAILABILITY" | "SELECT_MEDICINE" | "UNKNOWN",\n'
                '      "medicine": string | null,\n'
                '      "quantity": integer | null,\n'
                '      "sales_unit": string | null\n'
                "    }\n"
                "  ]\n"
                "}\n\n"
                "CRITICAL RULES:\n"
                f"1. The CURRENT SESSION STATE is: '{current_state_val}'.\n"
                "2. If CURRENT SESSION STATE is NOT 'WAITING_FOR_MEDICINE_SELECTION', you are strictly FORBIDDEN from using the 'SELECT_MEDICINE' action. You MUST use 'ADD_ITEM' to add medicines instead.\n"
                "3. Only use 'SELECT_MEDICINE' when CURRENT SESSION STATE is exactly 'WAITING_FOR_MEDICINE_SELECTION' and the user is selecting/clarifying one of the proposed options.\n\n"
                "Rules for choosing actions:\n"
                "- ADD_ITEM: Use when the user requests a medicine to be added (e.g. 'Need Dolo', 'Add 5 Calpol 650', 'Need Dollar 650').\n"
                "- CHECK_AVAILABILITY: Use when the user asks if a medicine is in stock or available.\n"
                "- REMOVE_ITEM: Use when the user wants to remove a medicine from their order.\n"
                "- UPDATE_QUANTITY: Use when the user changes the quantity of an item.\n"
                "- GET_SUMMARY: Use when the user wants to see their order summary.\n"
                "- CONFIRM_ORDER: Use when the user wants to confirm/place their order."
            )

            try:
                response = await client.chat.completions.create(
                    model="llama-3.1-8b-instant",
                    temperature=0,
                    response_format={"type": "json_object"},
                    messages=[
                        {
                            "role": "system",
                            "content": system_prompt
                        },
                        {
                            "role": "system",
                            "content": f"Current conversation context:\n{context}"
                        },
                        {
                            "role": "user",
                            "content": message
                        }
                    ]
                )

                try:
                    return json.loads(response.choices[0].message.content)
                except json.JSONDecodeError:
                    return {
                        "success": False,
                        "error": "Failed to decode JSON from LLM response"
                    }

            except RateLimitError:
                print(f"Rate limited: {api_key[-6:]}")
                self.key_manager.mark_cooldown(api_key, seconds=60)

            except Exception as e:
                print(e)
                raise

    async def generate(
        self,
        prompt: str,
    ):
        while True:
            try:
                item = self.key_manager.get_client()
            except Exception:
                raise Exception("All Groq API keys are currently on cooldown.")

            client = item["client"]
            api_key = item["key"]

            try:
                response = await client.chat.completions.create(
                    model="llama-3.1-8b-instant",
                    temperature=0,
                    response_format={
                        "type": "json_object"
                    },
                    messages=[
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ]
                )

                return response.choices[0].message.content

            except RateLimitError:
                print(f"Rate limited: {api_key[-6:]}")
                self.key_manager.mark_cooldown(api_key, seconds=60)

            except Exception as e:
                print(e)
                raise