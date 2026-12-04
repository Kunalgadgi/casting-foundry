import frappe
from frappe.model.document import Document
from casting_foundry.casting_foundry import engine


class FoundryHeat(Document):
    def validate(self):
        engine.heat_validate(self)

    def on_update(self):
        engine.heat_on_update(self)

    def on_trash(self):
        engine.heat_on_trash(self)

