# Copyright (c) 2026, craftinteractive and Contributors
# See license.txt

import frappe
from frappe.tests import IntegrationTestCase


# On IntegrationTestCase, the doctype test records and all
# link-field test record dependencies are recursively loaded
# Use these module variables to add/remove to/from that list
EXTRA_TEST_RECORD_DEPENDENCIES = []  # eg. ["User"]
IGNORE_TEST_RECORD_DEPENDENCIES = []  # eg. ["User"]


class IntegrationTestQueue(IntegrationTestCase):
    """
    Integration tests for Queue.
    Use this class for testing interactions between multiple components.
    """

    def test_queue_settings_save(self):

        queue = frappe.get_single("Queue")

        queue.hospital_name = "Test Hospital"
        queue.total_counters = 5
        queue.token_prefix = "T-"
        queue.current_token_number = 100

        queue.save()

        queue.reload()

        self.assertEqual(
            queue.hospital_name,
            "Test Hospital"
        )

        self.assertEqual(
            queue.total_counters,
            5
        )

        self.assertEqual(
            queue.token_prefix,
            "T-"
        )

        self.assertEqual(
            queue.current_token_number,
            100
        )