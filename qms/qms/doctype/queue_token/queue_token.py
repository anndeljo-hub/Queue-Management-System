# Copyright (c) 2026, craftinteractive and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class QueueToken(Document):

    def before_insert(self):
        settings = frappe.get_single("Queue")
        
        next_number = (int(settings.current_token_number or 0) + 1)
        self.token_number = f"{settings.token_prefix}{next_number:03d}"
        self.queue_sequence = next_number
        self.status = "Waiting"

        settings.current_token_number = next_number
        settings.save()
       
    def validate(self):
        if not self.patient_name and not self.phone_number:
            frappe.throw("Either Name or Phone Number is mandatory")