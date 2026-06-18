import frappe
from frappe.utils import now_datetime
@frappe.whitelist()
def call_next(counter_name):

    counter = frappe.get_doc(
        "Counter",
        counter_name
    )

    waiting_token = frappe.get_all(
        "Queue Token",
        filters={
            "status": "Waiting"
        },
        fields=["name"],
        order_by="queue_sequence asc",
        limit=1
    )

    if not waiting_token:
        return None

    token = frappe.get_doc(
        "Queue Token",
        waiting_token[0].name
    )

    token.status = "Called"
    token.counter_assigned = counter.name
    token.called_time = now_datetime()
    token.save()

    counter.current_token = token.name
    counter.status = "Busy"
    counter.save()

    return token.token_number


@frappe.whitelist()
def complete_registration(counter_name):

    counter = frappe.get_doc(
        "Counter",
        counter_name
    )

    if not counter.current_token:
        return

    token = frappe.get_doc(
        "Queue Token",
        counter.current_token
    )

    token.status = "Completed"
    token.registration_completed = 1
    token.completed_time = now_datetime()
    token.save()

    counter.last_completed_token = token.name
    counter.current_token = None
    counter.status = "Idle"
    counter.save()

    return call_next(counter.name)

@frappe.whitelist()
def get_waiting_count():

    return frappe.db.count(
        "Queue Token",
        {
            "status": "Waiting"
        }
    )
