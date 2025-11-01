# Copyright (c) 2025, AlSafwan and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.utils import flt, nowdate

@frappe.whitelist()
def update_project_billed_amount(doc, method=None):
    """
    Update billed amount for project business units when Sales Invoice/Order is submitted/cancelled
    """
    if not doc.project:
        return
    
    project = frappe.get_doc("Project", doc.project)
    
    # Get business unit from Sales Invoice/Order
    business_unit = doc.get("business_unit")
    
    if not business_unit or not project.business_unit_budget:
        return
    
    # Find the matching business unit budget row
    for budget_row in project.business_unit_budget:
        if budget_row.business_unit == business_unit:
            # Calculate total billed amount for this business unit
            billed_amount = calculate_billed_amount(doc.project, business_unit)
            budget_row.billed_amount = billed_amount
            
            # Recalculate revenue recognition
            budget_row.calculate_revenue_recognition()
    
    project.save(ignore_permissions=True)


@frappe.whitelist()
def update_project_actual_cost(doc, method=None):
    """
    Update actual cost for project business units when Purchase Invoice/Timesheet/Expense Claim is submitted/cancelled
    """
    if not doc.project:
        return
    
    project = frappe.get_doc("Project", doc.project)
    
    # Get business unit
    business_unit = doc.get("business_unit")
    
    if not business_unit or not project.business_unit_budget:
        return
    
    # Find the matching business unit budget row
    for budget_row in project.business_unit_budget:
        if budget_row.business_unit == business_unit:
            # Calculate total actual cost for this business unit
            actual_cost = calculate_actual_cost(doc.project, business_unit)
            budget_row.actual_cost = actual_cost
            
            # Recalculate revenue recognition
            budget_row.calculate_revenue_recognition()
    
    project.save(ignore_permissions=True)


def calculate_billed_amount(project, business_unit):
    """
    Calculate total billed amount from Sales Invoices for a project and business unit
    """
    # Sum from Sales Invoices
    sales_invoice_total = frappe.db.sql("""
        SELECT SUM(si.grand_total)
        FROM `tabSales Invoice` si
        WHERE si.project = %s
        AND si.business_unit = %s
        AND si.docstatus = 1
    """, (project, business_unit))[0][0] or 0
    
    # You can also include Sales Orders if needed
    # sales_order_total = frappe.db.sql("""
    #     SELECT SUM(so.grand_total)
    #     FROM `tabSales Order` so
    #     WHERE so.project = %s
    #     AND so.business_unit = %s
    #     AND so.docstatus = 1
    # """, (project, business_unit))[0][0] or 0
    
    return flt(sales_invoice_total)


def calculate_actual_cost(project, business_unit):
    """
    Calculate total actual cost from Purchase Invoices, Timesheets, and Expense Claims
    """
    # Purchase Invoices
    purchase_invoice_cost = frappe.db.sql("""
        SELECT SUM(pi.grand_total)
        FROM `tabPurchase Invoice` pi
        WHERE pi.project = %s
        AND pi.business_unit = %s
        AND pi.docstatus = 1
    """, (project, business_unit))[0][0] or 0
    
    # Timesheets
    timesheet_cost = frappe.db.sql("""
        SELECT SUM(tsd.costing_amount)
        FROM `tabTimesheet Detail` tsd
        JOIN `tabTimesheet` ts ON tsd.parent = ts.name
        WHERE tsd.project = %s
        AND tsd.business_unit = %s
        AND ts.docstatus = 1
    """, (project, business_unit))[0][0] or 0
    
    # Expense Claims
    expense_claim_cost = frappe.db.sql("""
        SELECT SUM(ec.total_sanctioned_amount)
        FROM `tabExpense Claim` ec
        WHERE ec.project = %s
        AND ec.business_unit = %s
        AND ec.docstatus = 1
    """, (project, business_unit))[0][0] or 0
    
    total_cost = flt(purchase_invoice_cost) + flt(timesheet_cost) + flt(expense_claim_cost)
    
    return total_cost


@frappe.whitelist()
def recalculate_project(project_name):
    """
    Manually recalculate all business unit budgets for a project
    """
    project = frappe.get_doc("Project", project_name)
    
    if not project.business_unit_budget:
        frappe.msgprint(_("No business unit budgets found for this project"))
        return
    
    for budget_row in project.business_unit_budget:
        # Recalculate billed amount
        billed_amount = calculate_billed_amount(project.name, budget_row.business_unit)
        budget_row.billed_amount = billed_amount
        
        # Recalculate actual cost
        actual_cost = calculate_actual_cost(project.name, budget_row.business_unit)
        budget_row.actual_cost = actual_cost
        
        # Recalculate revenue recognition
        budget_row.calculate_revenue_recognition()
    
    project.save(ignore_permissions=True)
    frappe.db.commit()
    
    frappe.msgprint(_("Project calculations updated successfully"))


def recalculate_all_projects():
    """
    Scheduled task to recalculate all active projects daily
    """
    active_projects = frappe.get_all(
        "Project",
        filters={"status": ["not in", ["Completed", "Cancelled"]]},
        pluck="name"
    )
    
    for project_name in active_projects:
        try:
            recalculate_project(project_name)
        except Exception as e:
            frappe.log_error(
                message=f"Error recalculating project {project_name}: {str(e)}",
                title="Project Recalculation Error"
            )


@frappe.whitelist()
def generate_revenue_recognition_entry(project_name, posting_date=None):
    """
    Generate Journal Entry for revenue recognition
    This moves amounts from Deferred Revenue to Revenue and WIP to Cost
    """
    if not posting_date:
        posting_date = nowdate()
    
    project = frappe.get_doc("Project", project_name)
    
    if not project.business_unit_budget:
        frappe.throw(_("No business unit budgets found for this project"))
    
    # Create Journal Entry
    je = frappe.new_doc("Journal Entry")
    je.posting_date = posting_date
    je.voucher_type = "Journal Entry"
    je.company = project.company
    je.user_remark = f"Revenue Recognition for Project: {project.name}"
    
    for budget_row in project.business_unit_budget:
        if budget_row.recognized_revenue > 0:
            # Dr. Deferred Revenue, Cr. Revenue
            if budget_row.deferred_revenue > 0:
                # Debit Deferred Revenue
                je.append("accounts", {
                    "account": get_deferred_revenue_account(project.company),
                    "debit_in_account_currency": budget_row.deferred_revenue,
                    "project": project.name,
                    "cost_center": get_cost_center(budget_row.business_unit, project.company)
                })
                
                # Credit Revenue
                je.append("accounts", {
                    "account": get_revenue_account(project.company),
                    "credit_in_account_currency": budget_row.deferred_revenue,
                    "project": project.name,
                    "cost_center": get_cost_center(budget_row.business_unit, project.company)
                })
        
        if budget_row.wip > 0:
            # Dr. WIP, Cr. Project Cost (or vice versa based on sign)
            pass  # WIP entries can be added based on accounting requirements
    
    if je.accounts:
        je.insert(ignore_permissions=True)
        frappe.msgprint(_("Journal Entry {0} created successfully").format(je.name))
        return je.name
    else:
        frappe.msgprint(_("No entries to post"))
        return None


def get_deferred_revenue_account(company):
    """Get deferred revenue account for the company"""
    # You can customize this to fetch from company settings
    return frappe.db.get_value("Company", company, "default_deferred_revenue_account") or "Deferred Revenue - " + frappe.get_cached_value("Company", company, "abbr")


def get_revenue_account(company):
    """Get revenue account for the company"""
    return frappe.db.get_value("Company", company, "default_income_account") or "Sales - " + frappe.get_cached_value("Company", company, "abbr")


def get_cost_center(business_unit, company):
    """Get cost center for business unit"""
    bu_doc = frappe.get_cached_doc("Business Unit", business_unit)
    if bu_doc.cost_center:
        return bu_doc.cost_center
    
    # Return default cost center for company
    return frappe.get_cached_value("Company", company, "cost_center")
