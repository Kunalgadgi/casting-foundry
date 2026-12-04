frappe.ui.form.on('Foundry Order Plan', {
  refresh(frm) {
    if (frm.doc.docstatus === 1) frm.add_custom_button(__('Control Tower'), () => {
      frappe.route_options = {production_ref: frm.doc.name}; frappe.set_route('foundry-control-tower'); });
    if (frm.doc.docstatus === 1) frm.add_custom_button(__('Production Allocations'), () => {
      frappe.route_options = {production_ref: frm.doc.name}; frappe.set_route('List', 'Foundry Production Allocation'); });
  }
});
