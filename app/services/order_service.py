from app.models.order_session import OrderSession, OrderItem
from app.services.medicine_service import MedicineService
from app.services.inventory_service import InventoryService
from app.database.repositories.orders_repository import OrderRepository
from app.services.medicine_resolver import MedicineResolver
from app.services.medicine_llm_resolver import MedicineLLMResolver
from datetime import datetime
import uuid


class OrderService:

    def __init__(self):
        self.inventory_service = InventoryService()
        self.medicine_service = MedicineService()
        self.order_repo = OrderRepository()
        self.medicine_resolver = MedicineResolver()
        self.medicine_llm_resolver = MedicineLLMResolver()
        self._cache_loaded = False

    async def add_item(
        self,
        session: OrderSession,
        medicine_query: str,
        quantity: int,
    ):

        medicines = await self.medicine_service.search(medicine_query)

        medicine = None
        if len(medicines) == 1:
            medicine = medicines[0]

        if not medicine:
            if not self._cache_loaded:
                await self.medicine_resolver.load_cache()
                self._cache_loaded = True

            res = self.medicine_resolver.get_candidates_data(medicine_query, threshold=75)

            if res:
                best = res[0]
                is_ambiguous = len(res) > 1 and res[1]["confidence"] == best["confidence"]

                if best["confidence"] >= 90 and not is_ambiguous:
                    medicine = best["document"]
                else:
                    session.pending_action = {
                        "action": "ADD_ITEM",
                        "matches": [c["document"] for c in res[:3]],
                        "quantity": quantity
                    }
                    session.current_state = "WAITING_FOR_MEDICINE_SELECTION"
                    return {
                        "success": False,
                        "requires_clarification": True,
                        "matches": [c["medicine"] for c in res[:3]]
                    }
            else:
                candidates_data = self.medicine_resolver.get_candidates_data(medicine_query, threshold=50)
                candidates = [c["medicine"] for c in candidates_data]
                if candidates:
                    decision = await self.medicine_llm_resolver.resolve(
                        medicine_query,
                        candidates
                    )
                    if decision and decision.get("medicine"):
                        medicine = await self.medicine_service.repo.find_by_brand_name(
                            decision["medicine"]
                        )

        if not medicine:
            return {
                "success": False,
                "message": "Medicine not found."
            }
        stock = await self.inventory_service.check_stock(
            medicine["medicine_code"]
        )

        if stock is None:
            return {
                "success": False,
                "message": "Medicine not available in inventory."
            }
        
        if quantity > stock["quantity"]:
            return {
                "success": False,
                "message": f"Only {stock['quantity']} available."
            }
        
        pack = medicine["pack"]

        if pack["sales_unit"] == "strip":
            required_qty = quantity * pack["quantity"]
        else:
            required_qty = quantity

        item = OrderItem(
            medicine_code=medicine["medicine_code"],
            medicine_name=medicine["brand_name"],
            quantity=quantity,
            sales_unit=medicine["pack"]["sales_unit"],
            price=medicine["selling_price"]
        )

        session.items.append(item)
        session.last_referenced_medicine = medicine["brand_name"]
        session.last_action = "ADD_ITEM"

        return {
            "success": True,
            "message": "Medicine added successfully."
        }

    async def confirm_order(self, session):
        total = 0
        items = []

        for item in session.items:

            total += item.quantity * item.price

            items.append(

                {
                    "medicine_code": item.medicine_code,
                    "medicine_name": item.medicine_name,
                    "quantity": item.quantity,
                    "sales_unit": item.sales_unit,
                    "price": item.price
                }
            )

        order = {
            "order_id": f"ORD-{uuid.uuid4().hex[:8].upper()}",
            "shop_id": session.shop_id,
            "phone_number": session.phone_number,
            "items": items,
            "total": round(total, 2),
            "status": "PENDING",
            "created_at": datetime.utcnow().isoformat()
        }

        await self.order_repo.create_order(order)
        return order

    async def remove_item(
        self,
        session,
        medicine_code: str
    ):
        for item in session.items:
            if item.medicine_code == medicine_code:
                session.items.remove(item)
                session.last_referenced_medicine = medicine_code
                session.last_action = "REMOVE_ITEM"
                return {
                    "success": True,
                    "message": "Medicine removed."
                }
        
        return {
            "success": False,
            "message": "Medicine not found."
        }

    async def update_quantity(
        self,
        session,
        medicine_code: str,
        quantity: int
        ):
        for item in session.items:
            if item.medicine_code == medicine_code:
                stock = await self.inventory_service.check_stock(
                    medicine_code
                )
                if quantity > stock["quantity"]:
                    return {
                        "success": False,
                        "message": f"Only {stock['quantity']} available."
                }

                item.quantity = quantity
                session.last_referenced_medicine = item.medicine_name
                session.last_action = "UPDATE_QUANTITY"

                return {
                    "success": True,
                    "message": "Quantity updated."
                }

        return {
            "success": False,
            "message": "Medicine not found."
        }

    async def get_summary(self, session):
        total = 0
        summary = []

        for item in session.items:
            amount = item.price * item.quantity
            total += amount

            summary.append(
                {
                    "medicine": item.medicine_name,
                    "quantity": item.quantity,
                    "unit": item.sales_unit,
                    "price": item.price,
                    "amount": round(amount, 2)
                }
            )

        return {
            "items": summary,
            "total": round(total, 2)
        }

    async def complete_pending_action(
        self,
        session,
        medicine_name: str
    ):
        if not session.pending_action:
            return {
                "success": False,
                "message": "No pending action found."
            }

        pending = session.pending_action
        matches = pending.get("matches", [])
        quantity = pending.get("quantity", 1)

        selected_medicine = None
        medicine_name_lower = medicine_name.lower().strip()
        for medicine in matches:
            if medicine_name_lower in medicine["brand_name"].lower():
                selected_medicine = medicine
                break

        if not selected_medicine:
            # Fallback exact code search in matches
            for medicine in matches:
                if medicine_name_lower == medicine["medicine_code"].lower():
                    selected_medicine = medicine
                    break

        if not selected_medicine:
            return {
                "success": False,
                "message": f"Selected medicine '{medicine_name}' not found."
            }

        stock = await self.inventory_service.check_stock(
            selected_medicine["medicine_code"]
        )

        if stock is None:
            return {
                "success": False,
                "message": "Medicine not available in inventory."
            }
        
        if quantity > stock["quantity"]:
            return {
                "success": False,
                "message": f"Only {stock['quantity']} available."
            }

        item = OrderItem(
            medicine_code=selected_medicine["medicine_code"],
            medicine_name=selected_medicine["brand_name"],
            quantity=quantity,
            sales_unit=selected_medicine["pack"]["sales_unit"],
            price=selected_medicine["selling_price"]
        )

        session.items.append(item)
        session.last_referenced_medicine = selected_medicine["brand_name"]
        session.last_action = "ADD_ITEM"

        session.pending_action = None
        session.current_state = "COLLECTING"

        return {
            "success": True,
            "message": "Medicine added successfully."
        }



