import frappe
from frappe.model.document import Document
from casting_foundry.casting_foundry import engine


class FoundryHeatMouldAllocation(Document):
    def validate(self):
        engine.hma_validate(self)

    def after_insert(self):
        engine.hma_after_insert(self)

    def on_update(self):
        engine.hma_on_update(self)

    def on_trash(self):
        engine.hma_on_trash(self)

