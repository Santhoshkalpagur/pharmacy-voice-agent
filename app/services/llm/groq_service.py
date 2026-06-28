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

            system_prompt = (
                "You are an AI pharmacy ordering assistant. "
                "Your task is to extract ordering actions from the user's message. "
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
                "Rules for choosing actions:\n"
                "1. If current_state in the context is 'WAITING_FOR_MEDICINE_SELECTION' and the user is choosing/clarifying one of the options (e.g. replying '650', 'the 650 one', 'Dolo 650 mg', or 'the first one'), you MUST use 'SELECT_MEDICINE' action. Set 'medicine' to the chosen option.\n"
                "2. If current_state is NOT 'WAITING_FOR_MEDICINE_SELECTION', you MUST NOT use 'SELECT_MEDICINE'. For example, if the user says 'Need Dolo' or 'Add Dolo', use 'ADD_ITEM'.\n"
                "3. Use 'CHECK_AVAILABILITY' when the user asks if a medicine is available or in stock.\n"
                "4. Use 'ADD_ITEM' when the user wants to add a medicine to their order (e.g., 'Need Dolo', 'Add 10 Dolo 650').\n"
                "5. Use 'REMOVE_ITEM' when the user wants to remove a medicine from their order.\n"
                "6. Use 'UPDATE_QUANTITY' when the user wants to change the quantity of an item (e.g. 'Make it 20').\n"
                "7. Use 'GET_SUMMARY' when the user wants to see their current order details/summary.\n"
                "8. Use 'CONFIRM_ORDER' when the user wants to place/confirm their order."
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