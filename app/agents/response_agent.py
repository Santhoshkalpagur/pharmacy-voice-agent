def format_unit(unit: str, quantity: int) -> str:
    unit = unit.lower().strip()
    if quantity == 1:
        return unit
    else:
        if unit.endswith("s"):
            return unit
        elif unit == "box":
            return "boxes"
        else:
            return f"{unit}s"


def join_items(items: list) -> str:
    if not items:
        return ""
    if len(items) == 1:
        return items[0]
    if len(items) == 2:
        return f"{items[0]} and {items[1]}"
    return ", ".join(items[:-1]) + f" and {items[-1]}"


class ResponseAgent:

    def generate(self, results):
        return self.build(results)

    def build(self, results):

        responses = []

        for result in results:

            response_type = result.get("type", "")

            if response_type in ("ADD_ITEM", "SELECT_MEDICINE"):
                if result.get("success", True):
                    quantity = result.get("quantity", 1)
                    unit_str = format_unit(result.get("sales_unit", "unit"), quantity)
                    responses.append(
                        f"Added {quantity} {unit_str} of {result.get('medicine')}. Anything else?"
                    )
                else:
                    responses.append(
                        f"Sorry, {result.get('message', 'could not add medicine to order.')}"
                    )

            elif response_type == "CLARIFICATION":
                options = result.get("options", [])
                joined = join_items(options)
                responses.append(f"We have {joined}. Which one would you like?")

            elif response_type in ("AVAILABILITY", "CHECK_AVAILABILITY"):
                available = [m.replace("/", " per ") for m in result.get("available", [])]
                if available:
                    joined = join_items(available)
                    responses.append(f"Yes, we have {joined}. Which one do you need?")
                else:
                    responses.append("Sorry, we don't currently have that medicine in stock.")

            elif response_type in ("SUMMARY", "GET_SUMMARY"):
                items = result.get("items", [])
                item_strs = []
                for item in items:
                    item_strs.append(f"{item['medicine']}, quantity {item['quantity']}")
                joined_items = join_items(item_strs)
                if joined_items:
                    responses.append(
                        f"Your order contains {joined_items}. The current total is Rupees {result.get('total', 0.0):.2f}."
                    )
                else:
                    responses.append("Your order is currently empty.")

            elif response_type in ("ORDER_CONFIRMED", "CONFIRM_ORDER"):
                total = result.get("total") or 0.0
                responses.append(
                    f"Your order has been placed successfully. The total amount is Rupees {total:.2f}."
                )

            elif response_type == "UPDATE_QUANTITY":
                if result.get("success", True):
                    responses.append(
                        f"Updated quantity of {result.get('medicine')} to {result.get('quantity')}. Anything else?"
                    )
                else:
                    responses.append(
                        f"Sorry, {result.get('message', 'could not update quantity.')}"
                    )

            elif response_type == "REMOVE_ITEM":
                if result.get("success", True):
                    responses.append(
                        f"Removed {result.get('medicine')} from your order. Anything else?"
                    )
                else:
                    responses.append(
                        f"Sorry, {result.get('message', 'could not remove item.')}"
                    )

        return " ".join(responses)
