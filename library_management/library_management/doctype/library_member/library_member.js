frappe.ui.form.on('Library Member', {
    refresh: function(frm) {
        // Check if phone number exists and is saved (not a new unsaved doc)
        if (frm.doc.phone_number && !frm.doc.__islocal) {
            
            // 1. Define the original and masked values
            let original = frm.doc.phone_number;
            let masked = "******" + original.slice(-4);
            
            // 2. Make the field Read-Only (so users don't accidentally save "******")
            frm.set_df_property('phone_number', 'read_only', 1);

            // 3. The "Hack": Wait 200ms for Frappe to finish rendering, THEN overwrite the display
            setTimeout(() => {
                // Find the input field specifically by its fieldname and change its visual value
                $(`div[data-fieldname="phone_number"] input`).val(masked);
                
                // Also handle the "Read Only" display mode (sometimes it renders as a div, not an input)
                $(`div[data-fieldname="phone_number"] .control-value`).text(masked);
            }, 200);
            
            // 4. Add the Reveal Button (Check if it exists first to avoid duplicates)
            // (Note: clear_custom_buttons helps avoid duplicates on refresh)
            frm.clear_custom_buttons(); 
            frm.add_custom_button('Reveal Phone', () => {
                frappe.msgprint(`The number is: <b>${original}</b>`);
            });
        }
    }
});