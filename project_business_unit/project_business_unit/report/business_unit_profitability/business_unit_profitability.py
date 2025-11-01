# Copyright (c) 2025, AlSafwan and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.utils import flt

def execute(filters=None):
    columns = get_columns()
    data = get_data(filters)
    chart = get_chart_data(data)
    
    return columns, data, None, chart


def get_columns():
    return [
        {
            "fieldname": "business_unit",
            "label": _("Business Unit"),
            "fieldtype": "Link",
            "options": "Business Unit",
            "width": 150
        },
        {
            "fieldname": "project",
            "label": _("Project"),
            "fieldtype": "Link",
            "options": "Project",
            "width": 200
        },
        {
            "fieldname": "planned_cost",
            "label": _("Planned Cost"),
            "fieldtype": "Currency",
            "width": 130
        },
        {
            "fieldname": "planned_billing",
            "label": _("Planned Billing"),
            "fieldtype": "Currency",
            "width": 130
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
            "fieldname": "profit_loss",
            "label": _("Profit/Loss"),
            "fieldtype": "Currency",
            "width": 130
        },
        {
            "fieldname": "profit_margin_percent",
            "label": _("Profit Margin %"),
            "fieldtype": "Percent",
            "width": 130
        },
        {
            "fieldname": "percentage_complete",
            "label": _("% Complete"),
            "fieldtype": "Percent",
            "width": 110
        }
    ]


def get_data(filters):
    conditions = get_conditions(filters)
    
    data = frappe.db.sql("""
        SELECT
            bubu.business_unit,
            p.name as project,
            bubu.planned_cost,
            bubu.planned_billing,
            bubu.actual_cost,
            bubu.billed_amount,
            bubu.recognized_revenue,
            bubu.deferred_revenue,
            bubu.wip,
            bubu.profit_loss,
            bubu.profit_margin_percent,
            bubu.percentage_complete
        FROM `tabProject Business Unit Budget` bubu
        JOIN `tabProject` p ON bubu.parent = p.name
        WHERE p.docstatus < 2
        {conditions}
        ORDER BY bubu.business_unit, p.name
    """.format(conditions=conditions), filters, as_dict=1)
    
    # Add summary rows for each business unit
    summary_data = []
    current_bu = None
    bu_totals = {}
    
    for row in data:
        if current_bu != row.business_unit:
            if current_bu:
                # Add summary row for previous business unit
                summary_data.append(get_summary_row(current_bu, bu_totals))
                bu_totals = {}
            
            current_bu = row.business_unit
        
        # Add to totals
        for key in ['planned_cost', 'planned_billing', 'actual_cost', 'billed_amount', 
                    'recognized_revenue', 'deferred_revenue', 'wip', 'profit_loss']:
            bu_totals[key] = bu_totals.get(key, 0) + flt(row.get(key))
        
        summary_data.append(row)
    
    # Add final summary row
    if current_bu:
        summary_data.append(get_summary_row(current_bu, bu_totals))
    
    return summary_data


def get_summary_row(business_unit, totals):
    profit_margin = 0
    if totals.get('recognized_revenue', 0) > 0:
        profit_margin = (totals.get('profit_loss', 0) / totals['recognized_revenue']) * 100
    
    return {
        "business_unit": business_unit,
        "project": f"<b>Total for {business_unit}</b>",
        "planned_cost": totals.get('planned_cost', 0),
        "planned_billing": totals.get('planned_billing', 0),
        "actual_cost": totals.get('actual_cost', 0),
        "billed_amount": totals.get('billed_amount', 0),
        "recognized_revenue": totals.get('recognized_revenue', 0),
        "deferred_revenue": totals.get('deferred_revenue', 0),
        "wip": totals.get('wip', 0),
        "profit_loss": totals.get('profit_loss', 0),
        "profit_margin_percent": profit_margin,
        "percentage_complete": 0
    }


def get_conditions(filters):
    conditions = []
    
    if filters.get("business_unit"):
        conditions.append("bubu.business_unit = %(business_unit)s")
    
    if filters.get("project"):
        conditions.append("p.name = %(project)s")
    
    if filters.get("status"):
        conditions.append("p.status = %(status)s")
    
    if filters.get("company"):
        conditions.append("p.company = %(company)s")
    
    return " AND " + " AND ".join(conditions) if conditions else ""


def get_chart_data(data):
    """Generate chart data for visualization"""
    business_units = {}
    
    for row in data:
        if row.get("project") and not row["project"].startswith("<b>"):
            bu = row.get("business_unit")
            if bu not in business_units:
                business_units[bu] = {
                    "recognized_revenue": 0,
                    "actual_cost": 0,
                    "profit_loss": 0
                }
            
            business_units[bu]["recognized_revenue"] += flt(row.get("recognized_revenue"))
            business_units[bu]["actual_cost"] += flt(row.get("actual_cost"))
            business_units[bu]["profit_loss"] += flt(row.get("profit_loss"))
    
    labels = list(business_units.keys())
    
    return {
        "data": {
            "labels": labels,
            "datasets": [
                {
                    "name": "Recognized Revenue",
                    "values": [business_units[bu]["recognized_revenue"] for bu in labels]
                },
                {
                    "name": "Actual Cost",
                    "values": [business_units[bu]["actual_cost"] for bu in labels]
                },
                {
                    "name": "Profit/Loss",
                    "values": [business_units[bu]["profit_loss"] for bu in labels]
                }
            ]
        },
        "type": "bar",
        "colors": ["#28a745", "#dc3545", "#007bff"]
    }
