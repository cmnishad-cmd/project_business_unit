# Copyright (c) 2025, AlSafwan and contributors
# For license information, please see license.txt

import frappe
from frappe.custom.doctype.custom_field.custom_field import create_custom_fields

def after_install():
    """Run after app installation"""
    create_custom_fields_for_project_business_unit()
    create_default_business_units()
    frappe.db.commit()


def create_custom_fields_for_project_business_unit():
    """Create custom fields for various doctypes"""
    
    custom_fields = {
        "Project": [
            {
                "fieldname": "business_unit_section",
                "label": "Business Unit Budget & Revenue Recognition",
                "fieldtype": "Section Break",
                "insert_after": "gross_margin",
                "collapsible": 0
            },
            {
                "fieldname": "business_unit_budget",
                "label": "Business Unit Budget",
                "fieldtype": "Table",
                "options": "Project Business Unit Budget",
                "insert_after": "business_unit_section",
                "allow_on_submit": 0,
                "in_list_view": 0
            }
        ],
        "Sales Order": [
            {
                "fieldname": "business_unit",
                "label": "Business Unit",
                "fieldtype": "Link",
                "options": "Business Unit",
                "insert_after": "project",
                "in_list_view": 1,
                "in_standard_filter": 1
            }
        ],
        "Sales Order Item": [
            {
                "fieldname": "business_unit",
                "label": "Business Unit",
                "fieldtype": "Link",
                "options": "Business Unit",
                "insert_after": "project",
                "in_list_view": 1
            }
        ],
        "Sales Invoice": [
            {
                "fieldname": "business_unit",
                "label": "Business Unit",
                "fieldtype": "Link",
                "options": "Business Unit",
                "insert_after": "project",
                "in_list_view": 1,
                "in_standard_filter": 1
            }
        ],
        "Sales Invoice Item": [
            {
                "fieldname": "business_unit",
                "label": "Business Unit",
                "fieldtype": "Link",
                "options": "Business Unit",
                "insert_after": "project",
                "in_list_view": 1
            }
        ],
        "Purchase Invoice": [
            {
                "fieldname": "business_unit",
                "label": "Business Unit",
                "fieldtype": "Link",
                "options": "Business Unit",
                "insert_after": "project",
                "in_list_view": 1,
                "in_standard_filter": 1
            }
        ],
        "Purchase Invoice Item": [
            {
                "fieldname": "business_unit",
                "label": "Business Unit",
                "fieldtype": "Link",
                "options": "Business Unit",
                "insert_after": "project",
                "in_list_view": 1
            }
        ],
        "Timesheet": [
            {
                "fieldname": "business_unit",
                "label": "Business Unit",
                "fieldtype": "Link",
                "options": "Business Unit",
                "insert_after": "company",
                "in_list_view": 1,
                "in_standard_filter": 1
            }
        ],
        "Timesheet Detail": [
            {
                "fieldname": "business_unit",
                "label": "Business Unit",
                "fieldtype": "Link",
                "options": "Business Unit",
                "insert_after": "project",
                "in_list_view": 1
            }
        ],
        "Expense Claim": [
            {
                "fieldname": "business_unit",
                "label": "Business Unit",
                "fieldtype": "Link",
                "options": "Business Unit",
                "insert_after": "project",
                "in_list_view": 1,
                "in_standard_filter": 1
            }
        ]
    }
    
    create_custom_fields(custom_fields, update=True)
    print("Custom fields created successfully")


def create_default_business_units():
    """Create default business units"""
    business_units = [
        {
            "business_unit_name": "Hydraulic",
            "business_unit_code": "HYD",
            "description": "Hydraulic Systems and Solutions",
            "is_active": 1
        },
        {
            "business_unit_name": "Automation",
            "business_unit_code": "AUTO",
            "description": "Industrial Automation Solutions",
            "is_active": 1
        },
        {
            "business_unit_name": "LSA/FFE",
            "business_unit_code": "LSA",
            "description": "Life Safety & Fire Fighting Equipment",
            "is_active": 1
        }
    ]
    
    for bu_data in business_units:
        if not frappe.db.exists("Business Unit", bu_data["business_unit_name"]):
            bu = frappe.get_doc({
                "doctype": "Business Unit",
                **bu_data
            })
            bu.insert(ignore_permissions=True)
            print(f"Created Business Unit: {bu_data['business_unit_name']}")
