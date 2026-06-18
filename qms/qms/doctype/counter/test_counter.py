# Copyright (c) 2026, craftinteractive and Contributors
# See license.txt

import frappe
from frappe.tests import IntegrationTestCase

from qms.qms.api.queue_service import (
    call_next,
    complete_registration
)


class IntegrationTestCounter(IntegrationTestCase):

    def setUp(self):

        settings = frappe.get_single("Queue")
        settings.token_prefix = "T-"
        settings.current_token_number = 0
        settings.save()

        self.counter = frappe.get_doc({
            "doctype": "Counter",
            "counter_name": "Counter 1",
            "counter_number": 1,
            "status": "Idle"
        }).insert()

        self.token1 = frappe.get_doc({
            "doctype": "Queue Token",
            "patient_name": "Patient A"
        }).insert()

        self.token2 = frappe.get_doc({
            "doctype": "Queue Token",
            "patient_name": "Patient B"
        }).insert()

    def test_call_next_assigns_first_waiting_token(self):

        call_next(self.counter.name)

        self.counter.reload()
        self.token1.reload()

        self.assertEqual(
            self.counter.current_token,
            self.token1.name
        )

