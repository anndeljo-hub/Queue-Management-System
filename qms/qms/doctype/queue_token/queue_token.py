# Copyright (c) 2026, craftinteractive and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.utils import today, now_datetime


class QueueToken(Document):

    def before_insert(self):
        settings = frappe.get_single("Queue")

        current_date = today()
        if str(settings.last_reset_date) != current_date:
            settings.current_token_number = 0
            settings.last_reset_date = current_date
           
        
        
        next_number = (int(settings.current_token_number or 0) + 1)
        date_prefix = now_datetime().strftime("%d/%m-")
        self.token_number = f"{settings.token_prefix}{date_prefix}{next_number:03d}"
        self.queue_sequence = next_number
        self.status = "Waiting"

        settings.current_token_number = next_number
        settings.save()
       
    def validate(self):
        if not self.patient_name and not self.phone_number:
            frappe.throw("Either Name or Phone Number is mandatory")