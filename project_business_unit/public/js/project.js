// Copyright (c) 2025, AlSafwan and contributors
// For license information, please see license.txt

frappe.ui.form.on('Project', {
    refresh: function(frm) {
        // Add custom button to recalculate revenue recognition
        if (!frm.is_new()) {
            frm.add_custom_button(__('Recalculate Revenue'), function() {
                frappe.call({
                    method: 'project_business_unit.project_business_unit.api.revenue_recognition.recalculate_project',
                    args: {
                        project_name: frm.doc.name
                    },
                    callback: function(r) {
                        frm.reload_doc();
                    }
                });
            }, __('Actions'));
            
            // Add button to generate revenue recognition journal entry
            frm.add_custom_button(__('Generate Revenue Entry'), function() {
                frappe.prompt([
                    {
                        label: 'Posting Date',
                        fieldname: 'posting_date',
                        fieldtype: 'Date',
                        default: frappe.datetime.get_today(),
                        reqd: 1
                    }
                ],
                function(values) {
                    frappe.call({
                        method: 'project_business_unit.project_business_unit.api.revenue_recognition.generate_revenue_recognition_entry',
                        args: {
                            project_name: frm.doc.name,
                            posting_date: values.posting_date
                        },
                        callback: function(r) {
                            if (r.message) {
                                frappe.msgprint(__('Journal Entry {0} created', [r.message]));
                                frappe.set_route('Form', 'Journal Entry', r.message);
                            }
                        }
                    });
                },
                __('Generate Revenue Recognition Entry'),
                __('Generate')
                );
            }, __('Actions'));
        }
    },
    
    onload: function(frm) {
        // Set query for business unit in child table
        frm.set_query('business_unit', 'business_unit_budget', function() {
            return {
                filters: {
                    'is_active': 1
                }
            };
        });
    }
});

frappe.ui.form.on('Project Business Unit Budget', {
    planned_cost: function(frm, cdt, cdn) {
        calculate_budget_totals(frm);
    },
    
    planned_billing: function(frm, cdt, cdn) {
        calculate_budget_totals(frm);
    },
    
    business_unit_budget_remove: function(frm) {
        calculate_budget_totals(frm);
    }
});

function calculate_budget_totals(frm) {
    let total_planned_cost = 0;
    let total_planned_billing = 0;
    let total_actual_cost = 0;
    let total_billed_amount = 0;
    let total_recognized_revenue = 0;
    
    if (frm.doc.business_unit_budget) {
        frm.doc.business_unit_budget.forEach(function(row) {
            total_planned_cost += flt(row.planned_cost);
            total_planned_billing += flt(row.planned_billing);
            total_actual_cost += flt(row.actual_cost);
            total_billed_amount += flt(row.billed_amount);
            total_recognized_revenue += flt(row.recognized_revenue);
        });
    }
    
    // You can set these totals to parent fields if you add them
    frm.refresh_field('business_unit_budget');
}
