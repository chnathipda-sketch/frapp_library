# Copyright (c) 2025, cmu and contributors
# For license information, please see license.txt


import frappe
from frappe.model.document import Document

class person001(Document):
    def before_save(self):
        frappe.msgprint("Hallo")
        a = 10

        # ใช้ id_name จาก self เพื่อเชื่อมข้อมูล
        item_code = self.id_name if hasattr(self, "id_name") else "NEW-ITEM-001"

        doc = frappe.get_doc({
            "doctype": "Item",
            "item_code": item_code,
            "item_group": "Products",   # Replace with your item group
            "item_name": "Sample Item",
            "stock_uom": "Nos"          # Replace with your UoM
            # Add more fields as needed
        })
    
        doc.save(ignore_permissions=True)
        doc.submit()
