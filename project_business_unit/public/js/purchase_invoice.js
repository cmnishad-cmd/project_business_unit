// Copyright (c) 2025, AlSafwan and contributors
// For license information, please see license.txt

frappe.ui.form.on('Purchase Invoice', {
    onload: function(frm) {
        // Set query for business unit
        frm.set_query('business_unit', function() {
            return {
                filters: {
                    'is_active': 1
                }
            };
        });
    },
    
    project: function(frm) {
        // When project is selected, show available business units from that project
        if (frm.doc.project) {
            frappe.call({
                method: 'frappe.client.get',
                args: {
                    doctype: 'Project',
                    name: frm.doc.project
                },
                callback: function(r) {
                    if (r.message && r.message.business_unit_budget) {
                        let business_units = r.message.business_unit_budget.map(function(row) {
                            return row.business_unit;
                        });
                        
                        if (business_units.length > 0) {
                            frm.set_query('business_unit', function() {
                                return {
                                    filters: {
                                        'name': ['in', business_units],
                                        'is_active': 1
                                    }
                                };
                            });
                        }
                    }
                }
            });
        }
    }
});

frappe.ui.form.on('Purchase Invoice Item', {
    onload: function(frm) {
        frm.set_query('business_unit', 'items', function() {
            return {
                filters: {
                    'is_active': 1
                }
            };
        });
    }
});
