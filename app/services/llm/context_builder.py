import json


def build_context(session):

    order = []

    for item in session.items:

        order.append(
            {
                "medicine": item.medicine_name,
                "quantity": item.quantity,
                "unit": item.sales_unit
            }
        )

    recent_history = []
    for turn in session.history[-6:]:
        recent_history.append(
            {
                "role": turn.role,
                "message": turn.message
            }
        )

    return json.dumps(
        {
            "current_order": order,
            "last_referenced_medicine": session.last_referenced_medicine,
            "last_action": session.last_action,
            "current_state": session.current_state,
            "pending_action": session.pending_action,
            "recent_history": recent_history
        },
        indent=2
    )
