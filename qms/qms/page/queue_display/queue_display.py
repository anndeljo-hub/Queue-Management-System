import frappe


@frappe.whitelist()
def get_counter_status():
    counters = frappe.get_all(
        "Counter",
        fields=["counter_number", "current_token", "status"],
        order_by="counter_number"
    )

    result = []

    for c in counters:
        token = ""

        if c.current_token:
            token = frappe.db.get_value(
                "Queue Token",
                c.current_token,
                "token_number"
            )

        result.append({
            "counter": c.counter_number,
            "token": token,
            "status": c.status
        })

    return result