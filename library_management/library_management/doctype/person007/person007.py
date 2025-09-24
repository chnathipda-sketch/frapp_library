# Copyright (c) 2025, cmu and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class person007(Document):
    def before_save(self):
        frappe.msgprint("Hallo")

        doc = frappe.get_doc({
        "doctype": "Item",Z9
        "item_code": "NEW-ITEM-001",
        "item_group": "Products",   # Replace with your item group
        "item_name": "Sample Item",
        "stock_uom": "Nos"          # Replace with your UoM
        # Add more fields as needed
    })
    
        doc.save(ignore_permissions=True)
        doc.submit()
