from app.services.order_service import OrderService
from app.services.inventory_service import InventoryService


class ExecutorAgent:

    def __init__(self):
        self.order_service = OrderService()
        self.inventory_service = InventoryService()

    async def execute(
        self,
        session,
        actions: list,
    ):

        responses = []

        for action in actions:

            action_type = action["action"]

            if action_type == "ADD_ITEM":

                result = await self.order_service.add_item(
                    session=session,
                    medicine_query=action.get("medicine"),
                    quantity=action.get("quantity") or 1,
                )

                if not result["success"]:
                    if result.get("requires_clarification"):
                        responses.append({
                            "type": "CLARIFICATION",
                            "options": result["matches"]
                        })
                    else:
                        responses.append({
                            "type": "ADD_ITEM",
                            "success": False,
                            "message": result.get("message")
                        })
                else:
                    responses.append({
                        "type": "ADD_ITEM",
                        "success": True,
                        "medicine": session.items[-1].medicine_name,
                        "quantity": session.items[-1].quantity,
                        "sales_unit": session.items[-1].sales_unit
                    })

            elif action_type == "REMOVE_ITEM":

                medicine_query = action.get("medicine", "").lower()
                medicine_code = None
                for item in session.items:
                    if medicine_query in item.medicine_name.lower():
                        medicine_code = item.medicine_code
                        break

                if medicine_code:
                    result = await self.order_service.remove_item(
                        session=session,
                        medicine_code=medicine_code
                    )
                    if result["success"]:
                        responses.append({
                            "type": "REMOVE_ITEM",
                            "success": True,
                            "medicine": action.get("medicine")
                        })
                    else:
                        responses.append({
                            "type": "REMOVE_ITEM",
                            "success": False,
                            "message": result.get("message")
                        })
                else:
                    responses.append({
                        "type": "REMOVE_ITEM",
                        "success": False,
                        "message": f"Medicine '{action.get('medicine')}' not found in order."
                    })

            elif action_type == "UPDATE_QUANTITY":

                medicine_query = action.get("medicine", "").lower()
                medicine_code = None
                for item in session.items:
                    if medicine_query in item.medicine_name.lower():
                        medicine_code = item.medicine_code
                        break

                if medicine_code:
                    result = await self.order_service.update_quantity(
                        session=session,
                        medicine_code=medicine_code,
                        quantity=action.get("quantity") or 1
                    )
                    if result["success"]:
                        responses.append({
                            "type": "UPDATE_QUANTITY",
                            "success": True,
                            "medicine": action.get("medicine"),
                            "quantity": action.get("quantity")
                        })
                    else:
                        responses.append({
                            "type": "UPDATE_QUANTITY",
                            "success": False,
                            "message": result.get("message")
                        })
                else:
                    responses.append({
                        "type": "UPDATE_QUANTITY",
                        "success": False,
                        "message": f"Medicine '{action.get('medicine')}' not found in order."
                    })

            elif action_type == "GET_SUMMARY":

                result = await self.order_service.get_summary(session)
                responses.append({
                    "type": "GET_SUMMARY",
                    "items": result.get("items", []),
                    "total": result.get("total", 0)
                })

            elif action_type == "CONFIRM_ORDER":

                result = await self.order_service.confirm_order(session)
                responses.append({
                    "type": "CONFIRM_ORDER",
                    "success": True,
                    "order_id": result.get("order_id") if isinstance(result, dict) else result,
                    "total": result.get("total") if isinstance(result, dict) else None
                })

            elif action_type == "CHECK_AVAILABILITY":

                result = await self.inventory_service.check_availability(
                    action.get("medicine")
                )

                responses.append({
                    "type": "AVAILABILITY",
                    "available": [item["medicine"] for item in result]
                })

            elif action_type == "SELECT_MEDICINE":

                result = await self.order_service.complete_pending_action(
                    session=session,
                    medicine_name=action.get("medicine")
                )

                if result["success"]:
                    responses.append({
                        "type": "ADD_ITEM",
                        "success": True,
                        "medicine": session.items[-1].medicine_name,
                        "quantity": session.items[-1].quantity,
                        "sales_unit": session.items[-1].sales_unit
                    })
                else:
                    responses.append({
                        "type": "SELECT_MEDICINE",
                        "success": False,
                        "message": result.get("message")
                    })

        return responses
