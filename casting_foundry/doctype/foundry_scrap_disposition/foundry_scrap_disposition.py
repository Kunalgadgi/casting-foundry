import frappe
from frappe.model.document import Document
from casting_foundry.casting_foundry import engine


class FoundryScrapDisposition(Document):
    def validate(self):
        engine.disp_validate(self)

    def before_submit(self):
        engine.disp_before_submit(self)

    def on_submit(self):
        engine.disp_on_submit(self)

    def on_cancel(self):
        engine.disp_on_cancel(self)

