import frappe
from frappe.model.document import Document
from casting_foundry.casting_foundry import engine


class FoundryOrderPlan(Document):
    def validate(self):
        engine.plan_validate(self)

    def on_submit(self):
        engine.plan_on_submit(self)

    def on_cancel(self):
        engine.plan_on_cancel(self)

