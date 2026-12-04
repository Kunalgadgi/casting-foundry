import frappe
from frappe.model.document import Document
from casting_foundry.casting_foundry import engine


class FoundryMaterialLedger(Document):
    def validate(self):
        engine.ledger_validate(self)

