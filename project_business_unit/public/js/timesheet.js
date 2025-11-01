// Copyright (c) 2025, AlSafwan and contributors
// For license information, please see license.txt

frappe.ui.form.on('Timesheet', {
    onload: function(frm) {
        // Set query for business unit
        frm.set_query('business_unit', function() {
            return {
                filters: {
                    'is_active': 1
                }
            };
        });
    }
});

frappe.ui.form.on('Timesheet Detail', {
    onload: function(frm) {
        frm.set_query('business_unit', 'time_logs', function() {
            return {
                filters: {
                    'is_active': 1
                }
            };
        });
    },
    
    project: function(frm, cdt, cdn) {
        let row = locals[cdt][cdn];
        
        // When project is selected in a row, filter business units
        if (row.project) {
            frappe.call({
                method: 'frappe.client.get',
                args: {
                    doctype: 'Project',
                    name: row.project
                },
                callback: function(r) {
                    if (r.message && r.message.business_unit_budget) {
                        let business_units = r.message.business_unit_budget.map(function(bu_row) {
                            return bu_row.business_unit;
                        });
                        
                        if (business_units.length > 0) {
                            frm.set_query('business_unit', 'time_logs', function() {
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
