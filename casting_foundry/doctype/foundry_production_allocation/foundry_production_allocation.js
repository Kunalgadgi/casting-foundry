frappe.ui.form.on('Foundry Production Allocation', {
  refresh(frm) {
    if (frm.is_new()) return;
    frm.add_custom_button(__('Release FG to Stock'), () => {
      frappe.call({method: 'casting_foundry.casting_foundry.engine.release_fg', args: {allocation: frm.doc.name},
        freeze: true, callback: (r) => { if (!r.exc) { frappe.show_alert({message: __('FG released: {0}', [r.message]), indicator: 'green'}); frm.reload_doc(); } }});
    }, __('Actions'));
    frm.add_custom_button(__('Control Tower'), () => {
      frappe.route_options = {production_ref: frm.doc.production_ref}; frappe.set_route('foundry-control-tower'); });
  }
});
