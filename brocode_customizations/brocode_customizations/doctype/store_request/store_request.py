# Copyright (c) 2026, jishnusuni and contributors
# For license information, please see license.txt

# import frappe
import frappe
from frappe.model.document import Document


class StoreRequest(Document):

    def before_cancel(self):
        # Prevent cancellation if Stock Entry exists
        if self.stock_entry:
            frappe.throw(
                "Cannot cancel Store Request as Stock Entry {0} exists."
                .format(self.stock_entry)
            )

    def on_update_after_submit(self):
        # Trigger only when workflow_state becomes Approved
        if self.workflow_state == "Approved" and not self.stock_entry:
            self.create_stock_entry()

    def create_stock_entry(self):
        stock_entry = frappe.new_doc("Stock Entry")
        stock_entry.stock_entry_type = "Material Receipt"
        stock_entry.to_warehouse = self.warehouse

        for row in self.items:
            stock_entry.append("items", {
                "item_code": row.item,
                "qty": row.quantity,
            })

        stock_entry.insert(ignore_permissions=True)
        stock_entry.submit()

        # Link Stock Entry and move workflow forward
        self.db_set({
            "stock_entry": stock_entry.name,
            "workflow_state": "Issued"
        })
