// Copyright (c) 2026, craftinteractive and contributors
// For license information, please see license.txt

// frappe.ui.form.on("Counter", {
// 	refresh(frm) {

// 	},
// });
frappe.ui.form.on("Counter", {

    refresh(frm) {

        frm.add_custom_button(
            "Call Next",
            function() {

                frappe.call({
                    method: "qms.qms.api.queue_service.call_next",
                    args: {
                        counter_name: frm.doc.name
                    },
                    callback(r) {
                        frm.reload_doc();
                    }
                });

            }
        );

        frm.add_custom_button(
            "Complete Registration",
            function() {

                frappe.call({
                    method: "qms.qms.api.queue_service.complete_registration",
                    args: {
                        counter_name: frm.doc.name
                    },
                    callback(r) {
                        frm.reload_doc();
                    }
                });

            }
        );

    }

});