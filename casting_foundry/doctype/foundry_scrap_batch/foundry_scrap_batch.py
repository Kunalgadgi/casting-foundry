import frappe
from frappe.model.document import Document
from casting_foundry.casting_foundry import engine


class FoundryScrapBatch(Document):
    def validate(self):
        engine.sbatch_validate(self)

