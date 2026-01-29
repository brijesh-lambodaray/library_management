import frappe
from frappe.model.document import Document

class LibraryTransaction(Document):
    def before_save(self):
        # 1. Validation: Check if the book is effectively available
        if self.type == "Issue":
            article = frappe.get_doc("Article", self.article)
            if article.status == "Issued":
                frappe.throw(f"Article {article.name} is already issued!")

    def on_submit(self):
        # 2. Action: Update the status when we submit the form
        article = frappe.get_doc("Article", self.article)
        
        if self.type == "Issue":
            article.status = "Issued"
        elif self.type == "Return":
            article.status = "Available"
            
        article.save()
