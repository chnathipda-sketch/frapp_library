# ...existing code...
import frappe
from frappe.model.document import Document


class Sales_Order(Document):
    def on_submit(self):
        frappe.msgprint("ขอบคุณ")
