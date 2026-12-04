import frappe
from frappe.model.document import Document
from casting_foundry.casting_foundry import engine


class MouldWeightStandard(Document):
    def validate(self):
        engine.mws_validate(self)

    def after_insert(self):
        engine.mws_after_insert(self)

    def on_trash(self):
        engine.mws_on_trash(self)

