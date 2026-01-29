// Copyright (c) 2026, Me and contributors
// For license information, please see license.txt

frappe.ui.form.on('Library Transaction', {
    member: function(frm) {
        // If the member field is not empty
        if (frm.doc.member) {
            
            // Ask the database for the 'email' of this member
            frappe.db.get_value('Library Member', frm.doc.member, 'email')
            .then(r => {
                if (r.message && r.message.email) {
                    // Show the blue popup
                    frappe.msgprint({
                        title: 'Verify Identity',
                        message: `Please ask the member to confirm this email: <b>${r.message.email}</b>`,
                        indicator: 'blue'
                    });
                }
            });
        }
    }
});