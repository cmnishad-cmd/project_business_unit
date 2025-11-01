# Copyright (c) 2025, AlSafwan and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.utils import flt

def execute(filters=None):
    columns = get_columns()
    data = get_data(filters)
    
    return columns, data


def get_columns():
    return [
        {
            "fieldname": "project",
            "label": _("Project"),
            "fieldtype": "Link",
            "options": "Project",
            "width": 200
        },
        {
            "fieldname": "customer",
            "label": _("Customer"),
            "fieldtype": "Link",
            "options": "Customer",
            "width": 150
        },
        {
            "fieldname": "business_unit",
            "label": _("Business Unit"),
            "fieldtype": "Link",
            "options": "Business Unit",
            "width": 130
        },
        {
            "fieldname": "percentage_complete",
            "label": _("% Complete"),
            "fieldtype": "Percent",
            "width": 110
        },
        {
            "fieldname": "actual_cost",
            "label": _("Actual Cost"),
            "fieldtype": "Currency",
            "width": 130
        },
        {
            "fieldname": "billed_amount",
            "label": _("Billed Amount"),
            "fieldtype": "Currency",
            "width": 130
        },
        {
            "fieldname": "recognized_revenue",
            "label": _("Recognized Revenue"),
            "fieldtype": "Currency",
            "width": 150
        },
        {
            "fieldname": "deferred_revenue",
            "label": _("Deferred Revenue"),
            "fieldtype": "Currency",
            "width": 140
        },
        {
            "fieldname": "wip",
            "label": _("WIP"),
            "fieldtype": "Currency",
            "width": 120
        },
        {
            "fieldname": "to_bill",
            "label": _("To Bill"),
            "fieldtype": "Currency",
            "width": 120
        }
    ]


def get_data(filters):
    conditions = get_conditions(filters)
    
    data = frappe.db.sql("""
        SELECT
            p.name as project,
            p.customer,
            bubu.business_unit,
            bubu.percentage_complete,
            bubu.actual_cost,
            bubu.billed_amount,
            bubu.recognized_revenue,
            bubu.deferred_revenue,
            bubu.wip,
            (bubu.planned_billing - bubu.billed_amount) as to_bill
        FROM `tabProject Business Unit Budget` bubu
        JOIN `tabProject` p ON bubu.parent = p.name
        WHERE p.docstatus < 2
        {conditions}
        ORDER BY p.name, bubu.business_unit
    """.format(conditions=conditions), filters, as_dict=1)
    
    return data


def get_conditions(filters):
    conditions = []
    
    if filters.get("project"):
        conditions.append("p.name = %(project)s")
    
    if filters.get("business_unit"):
        conditions.append("bubu.business_unit = %(business_unit)s")
    
    if filters.get("customer"):
        conditions.append("p.customer = %(customer)s")
    
    if filters.get("status"):
        conditions.append("p.status = %(status)s")
    
    if filters.get("company"):
        conditions.append("p.company = %(company)s")
    
    # Filter for high WIP
    if filters.get("high_wip"):
        conditions.append("bubu.wip > 0")
    
    # Filter for high Deferred Revenue
    if filters.get("high_deferred_revenue"):
        conditions.append("bubu.deferred_revenue > 0")
    
    return " AND " + " AND ".join(conditions) if conditions else ""
