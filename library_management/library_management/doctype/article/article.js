frappe.ui.form.on('Article', {
    refresh: function(frm) {
        
        // --- Button 1: Fetch External Data ---
        frm.add_custom_button('Fetch Data', function() {
            frappe.show_alert({message: 'Fetching data...', indicator: 'orange'});
            
            frm.call({
                doc: frm.doc,
                method: 'fetch_external_data',
                callback: function(r) {
                    if (r.message) {
                        frappe.msgprint("Data fetched successfully!");
                        frm.refresh_field('isbn');
                    }
                }
            });
        });

        // --- Button 2: Background Job ---
        // (This was outside before, now it is correctly inside)
        frm.add_custom_button('Start Background Job', function() {
            frappe.msgprint("Queueing task...");

            frm.call({
                doc: frm.doc,
                method: 'trigger_background_job',
                callback: function(r) {
                    // This msgprint proves the server accepted the job instantly
                    frappe.msgprint(r.message);
                }
            });
        });

    } // <--- The function ends HERE
});