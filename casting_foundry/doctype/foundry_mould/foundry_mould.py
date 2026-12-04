import frappe
from frappe.model.document import Document
from casting_foundry.casting_foundry import engine


class FoundryMould(Document):
    def validate(self):
        engine.mould_validate(self)

    def on_update(self):
        engine.mould_on_update(self)

    def on_trash(self):
        engine.mould_on_trash(self)

