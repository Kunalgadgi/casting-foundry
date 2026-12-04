# -*- coding: utf-8 -*-

import frappe


def on_heat_update(doc, method=None):
	"""Called when a Foundry Heat is updated"""
	frappe.logger("casting_foundry").info(f"Heat {doc.name} updated")


def on_plan_set_update(doc, method=None):
	"""Called when a Foundry Plan Set is updated"""
	frappe.logger("casting_foundry").info(f"Plan Set {doc.name} updated")


def on_production_allocation_update(doc, method=None):
	"""Called when a Foundry Production Allocation is updated"""
	frappe.logger("casting_foundry").info(f"Production Allocation {doc.name} updated")
