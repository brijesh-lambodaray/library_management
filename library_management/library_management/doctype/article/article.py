import frappe
import requests
import time
# CHANGE 1: Import WebsiteGenerator instead of Document
from frappe.website.website_generator import WebsiteGenerator

# CHANGE 2: Inherit from WebsiteGenerator
class Article(WebsiteGenerator):

    # --- NEW CODE STARTS HERE ---
    def after_insert(self):
        """
        This runs immediately after a new Article is saved to the database.
        It broadcasts a message to ALL active users via WebSocket.
        """
        frappe.publish_realtime(
            event='new_book_broadcast',  # 1. Channel Name
            message={                    # 2. Data Payload
                'title': self.article_name, 
                'user': frappe.session.user
            },
            user=None                    # 3. None = Send to EVERYONE (Broadcast)
        )
    # --- NEW CODE ENDS HERE ---
    
    @frappe.whitelist()
    def trigger_background_job(self):
        # Send the task to the 'default' queue
        frappe.enqueue(
            'library_management.library_management.doctype.article.article.long_running_task',
            queue='default',
            article_name=self.article_name
        )
        return "The job has started in the background!"

    @frappe.whitelist()
    def fetch_external_data(self):
        """
        Fetches data from a dummy external API (JSONPlaceholder)
        and updates the ISBN field with the result.
        """
        # 1. Call the external API
        response = requests.get('https://jsonplaceholder.typicode.com/todos/1')
        
        # 2. Check if the request was successful
        if response.status_code != 200:
            frappe.throw("Failed to fetch data from external API")

        # 3. Parse the JSON data
        data = response.json()
        
        # 4. Update the 'isbn' field using the 'title' from the fake data
        self.isbn = data.get('title')
        self.save()
        
        return self.isbn

# --- Custom API Functions (Outside the Class) ---

@frappe.whitelist(allow_guest=True)
def get_library_status():
    """
    Returns a simple custom message.
    """
    return {
        "message": "The Library is Open!",
        "total_books": frappe.db.count("Article"),
        "active_members": frappe.db.count("Library Member")
    }

@frappe.whitelist()
def long_running_task(article_name):
    # Simulate 5 seconds of work
    time.sleep(5)
    frappe.logger().info(f"Background Job Completed for {article_name}")

