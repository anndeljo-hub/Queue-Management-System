import frappe
from frappe.utils import get_datetime


def format_duration(seconds):
    if not seconds:
        return "0m 0s"

    minutes = int(seconds // 60)
    remaining_seconds = int(seconds % 60)

    return f"{minutes}m {remaining_seconds}s"


@frappe.whitelist()
def get_queue_statistics():
    tokens = frappe.get_all(
        "Queue Token",
        filters={"status": "Completed"},
        fields=[
            "created_time",
            "called_time",
            "completed_time"
        ]
    )

    total_wait_time = 0
    total_registration_time = 0
    count = 0

    for token in tokens:

        if not (
            token.created_time
            and token.called_time
            and token.completed_time
        ):
            continue

        wait_time = (
            get_datetime(token.called_time)
            - get_datetime(token.created_time)
        ).total_seconds()

        registration_time = (
            get_datetime(token.completed_time)
            - get_datetime(token.called_time)
        ).total_seconds()

        total_wait_time += wait_time
        total_registration_time += registration_time
        count += 1

    average_wait = 0
    average_registration = 0

    if count:
        average_wait = total_wait_time / count
        average_registration = total_registration_time / count

    waiting_patients = frappe.db.count(
        "Queue Token",
        {"status": "Waiting"}
    )

    patients_served = frappe.db.count(
        "Queue Token",
        {"status": "Completed"}
    )

    return {
        "patients_served": patients_served,
        "average_wait_time": format_duration(
            average_wait
        ),
        "average_registration_time": format_duration(
            average_registration
        ),
        "waiting_patients": waiting_patients
    }