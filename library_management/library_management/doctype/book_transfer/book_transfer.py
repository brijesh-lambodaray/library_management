import frappe
from frappe.model.document import Document

class BookTransfer(Document):
    def validate(self):
        # Rule 1: You can't transfer to yourself
        if self.from_branch == self.to_branch:
            frappe.throw("Source and Target branches cannot be the same.")

        # Rule 2: Check if the Sender has permission
        self.check_chain_of_custody()

    def check_chain_of_custody(self):
        # 1. Check if the Sender is the Head Office (Library A)
        # If yes, they are the Boss. They can do anything.
        is_boss = frappe.db.get_value("Library Branch", self.from_branch, "is_head_office")
        if is_boss:
            return  # Allowed!

        # 2. If Sender is NOT Head Office (e.g., Library B), we must check history.
        # "Did Library B receive this book with 'Grant Permission' turned ON?"
        
        # We look for the most recent transfer where 'To Branch' was the current 'From Branch'
        incoming_transfer = frappe.db.get_value("Book Transfer", 
            {
                "article": self.article,
                "to_branch": self.from_branch,
                "docstatus": 1  # Must be a submitted/finalized transfer
            },
            ["name", "grant_reassign_permission"],
            order_by="creation desc"  # Get the latest one
        )

        # 3. Analyze the history
        if not incoming_transfer:
            frappe.throw(f"Error: Branch '{self.from_branch}' does not currently possess this book.")
        
        transfer_name, has_permission = incoming_transfer

        if not has_permission:
             frappe.throw(f"⛔ DENIED: Branch '{self.from_branch}' possesses this book, but was NOT granted permission to re-assign it.")