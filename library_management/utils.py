import frappe
import time

@frappe.whitelist()
def get_expensive_data():
    # 1. Define a unique key for this data
    cache_key = "library_revenue_report"
    
    # 2. Ask Redis: "Do you have this key?"
    data = frappe.cache().get_value(cache_key)
    
    # 3. If Redis has it, return immediately (Speed!)
    if data:
        print("--- Returning from Redis Cache ---")
        return data
        
    # 4. If not, do the hard work
    print("--- Starting Heavy Calculation ---")
    time.sleep(3)
    result = "Total Revenue: $56,000,000"
    
    # 5. Save the answer in Redis for next time (expires in 1 hour)
    frappe.cache().set_value(cache_key, result, expires_in_sec=3600)
    
    return result

import frappe

def send_welcome_email(doc, method):
    if doc.email:
        subject = "Welcome to the Library!"
        message = f"Hello {doc.first_name},<br>You are now a member of our library. Happy Reading!"
        
        # WE ARE BACK TO REAL EMAIL
        frappe.sendmail(
            recipients=[doc.email],
            subject=subject,
            message=message
        )
        print(f"📧 EMAIL SENT: To {doc.email}")

# def send_welcome_email(doc, method):
#     if doc.email:
#         # Instead of trying to send a real email, we will show a popup message
#         # This proves the hook is running perfectly.
        
#         frappe.msgprint(
#             msg=f"📧 SIMULATION: Email sent to {doc.email}",
#             title="Hook Triggered"
#         )
        
#         print(f"------------\n HOOK SUCCESS: Logic executed for {doc.email} \n------------")