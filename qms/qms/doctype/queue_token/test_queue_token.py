# Copyright (c) 2026, craftinteractive and Contributors
# See license.txt

import frappe
from frappe.tests import IntegrationTestCase


# On IntegrationTestCase, the doctype test records and all
# link-field test record dependencies are recursively loaded
# Use these module variables to add/remove to/from that list
EXTRA_TEST_RECORD_DEPENDENCIES = []
IGNORE_TEST_RECORD_DEPENDENCIES = []


class IntegrationTestQueueToken(IntegrationTestCase):
    """
    Integration tests for QueueToken.
    Use this class for testing interactions between multiple components.
    """

    def setUp(self):
        settings = frappe.get_single("Queue")
        settings.token_prefix = "T-"
        settings.current_token_number = 0
        settings.save()

    def test_token_generation_with_name(self):

        token = frappe.get_doc({
            "doctype": "Queue Token",
            "patient_name": "John Doe"
        })

        token.insert()

        self.assertEqual(token.status, "Waiting")
        self.assertTrue(token.token_number.endswith("-001"))
        self.assertEqual(token.queue_sequence, 1)

    def test_token_generation_with_phonenumber(self):

        token = frappe.get_doc({
            "doctype": "Queue Token",
            "phone_number": "1234567890"
        })

        token.insert()

        self.assertEqual(token.status, "Waiting")
        self.assertIsNotNone(token.token_number)

    def test_validation_requires_name_or_phonenumber(self):

        token = frappe.get_doc({
            "doctype": "Queue Token"
        })

        with self.assertRaises(frappe.ValidationError):
            token.insert()

    def test_sequential_token_generation(self):

        token1 = frappe.get_doc({
            "doctype": "Queue Token",
            "patient_name": "Patient A"
        }).insert()

        token2 = frappe.get_doc({
            "doctype": "Queue Token",
            "patient_name": "Patient B"
        }).insert()

        self.assertTrue(token1.token_number.endswith("-001"))
        self.assertTrue(token2.token_number.endswith("-002"))