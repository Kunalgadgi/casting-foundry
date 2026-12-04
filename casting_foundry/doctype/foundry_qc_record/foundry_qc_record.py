import frappe
from frappe.model.document import Document
from casting_foundry.casting_foundry import engine


class FoundryQCRecord(Document):
    def validate(self):
        engine.qc_validate(self)

    def on_update(self):
        engine.qc_on_update(self)

