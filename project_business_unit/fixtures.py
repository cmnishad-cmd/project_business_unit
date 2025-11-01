# Copyright (c) 2025, AlSafwan and contributors
# For license information, please see license.txt

import frappe
from frappe.utils import nowdate, add_days, flt

def create_test_data():
    """
    Create comprehensive test data for quality checking
    """
    # Create test customers
    create_test_customers()
    
    # Create test suppliers
    create_test_suppliers()
    
    # Create test employees
    create_test_employees()
    
    # Create test projects with business unit budgets
    create_test_projects()
    
    # Create test sales invoices
    create_test_sales_invoices()
    
    # Create test purchase invoices
    create_test_purchase_invoices()
    
    # Create test timesheets
    create_test_timesheets()
    
    frappe.db.commit()
    print("Test data created successfully!")


def create_test_customers():
    """Create test customers"""
    customers = [
        {"customer_name": "Al Futtaim Group", "customer_group": "Commercial", "territory": "United Arab Emirates"},
        {"customer_name": "Emirates NBD", "customer_group": "Commercial", "territory": "United Arab Emirates"},
        {"customer_name": "Dubai Municipality", "customer_group": "Government", "territory": "United Arab Emirates"}
    ]
    
    for customer_data in customers:
        if not frappe.db.exists("Customer", customer_data["customer_name"]):
            customer = frappe.get_doc({
                "doctype": "Customer",
                **customer_data
            })
            customer.insert(ignore_permissions=True)
            print(f"Created Customer: {customer_data['customer_name']}")


def create_test_suppliers():
    """Create test suppliers"""
    suppliers = [
        {"supplier_name": "Bosch Rexroth", "supplier_group": "Hardware", "country": "Germany"},
        {"supplier_name": "Siemens AG", "supplier_group": "Hardware", "country": "Germany"},
        {"supplier_name": "Fike Corporation", "supplier_group": "Hardware", "country": "United States"}
    ]
    
    for supplier_data in suppliers:
        if not frappe.db.exists("Supplier", supplier_data["supplier_name"]):
            supplier = frappe.get_doc({
                "doctype": "Supplier",
                **supplier_data
            })
            supplier.insert(ignore_permissions=True)
            print(f"Created Supplier: {supplier_data['supplier_name']}")


def create_test_employees():
    """Create test employees for timesheets"""
    employees = [
        {"first_name": "Ahmed", "last_name": "Al Mansoori", "employee_name": "Ahmed Al Mansoori"},
        {"first_name": "Fatima", "last_name": "Hassan", "employee_name": "Fatima Hassan"},
        {"first_name": "Mohammed", "last_name": "Ali", "employee_name": "Mohammed Ali"}
    ]
    
    for emp_data in employees:
        if not frappe.db.exists("Employee", {"employee_name": emp_data["employee_name"]}):
            employee = frappe.get_doc({
                "doctype": "Employee",
                "naming_series": "EMP-",
                "date_of_joining": add_days(nowdate(), -365),
                "status": "Active",
                **emp_data
            })
            employee.insert(ignore_permissions=True)
            print(f"Created Employee: {emp_data['employee_name']}")


def create_test_projects():
    """Create test projects with business unit budgets"""
    
    # Get default company
    company = frappe.defaults.get_defaults().get("company") or frappe.get_all("Company", limit=1)[0].name
    
    projects = [
        {
            "project_name": "Al Futtaim Mall - Hydraulic Elevator System",
            "customer": "Al Futtaim Group",
            "expected_start_date": nowdate(),
            "expected_end_date": add_days(nowdate(), 180),
            "status": "Open",
            "company": company,
            "business_unit_budget": [
                {
                    "business_unit": "Hydraulic",
                    "planned_cost": 500000,
                    "planned_billing": 650000
                },
                {
                    "business_unit": "Automation",
                    "planned_cost": 150000,
                    "planned_billing": 200000
                }
            ]
        },
        {
            "project_name": "Emirates NBD HQ - Fire Safety System",
            "customer": "Emirates NBD",
            "expected_start_date": add_days(nowdate(), -60),
            "expected_end_date": add_days(nowdate(), 120),
            "status": "Open",
            "company": company,
            "business_unit_budget": [
                {
                    "business_unit": "LSA/FFE",
                    "planned_cost": 800000,
                    "planned_billing": 1100000
                },
                {
                    "business_unit": "Automation",
                    "planned_cost": 200000,
                    "planned_billing": 280000
                }
            ]
        },
        {
            "project_name": "Dubai Metro Extension - Automation Package",
            "customer": "Dubai Municipality",
            "expected_start_date": add_days(nowdate(), -90),
            "expected_end_date": add_days(nowdate(), 270),
            "status": "Open",
            "company": company,
            "business_unit_budget": [
                {
                    "business_unit": "Automation",
                    "planned_cost": 2000000,
                    "planned_billing": 2800000
                },
                {
                    "business_unit": "Hydraulic",
                    "planned_cost": 500000,
                    "planned_billing": 700000
                }
            ]
        }
    ]
    
    for proj_data in projects:
        if not frappe.db.exists("Project", proj_data["project_name"]):
            project = frappe.get_doc({
                "doctype": "Project",
                **proj_data
            })
            project.insert(ignore_permissions=True)
            print(f"Created Project: {proj_data['project_name']}")


def create_test_sales_invoices():
    """Create test sales invoices linked to projects and business units"""
    
    # Get default company
    company = frappe.defaults.get_defaults().get("company") or frappe.get_all("Company", limit=1)[0].name
    
    # Get income account
    income_account = frappe.get_value("Company", company, "default_income_account")
    
    sales_invoices = [
        {
            "customer": "Al Futtaim Group",
            "project": "Al Futtaim Mall - Hydraulic Elevator System",
            "business_unit": "Hydraulic",
            "posting_date": add_days(nowdate(), -30),
            "due_date": add_days(nowdate(), -30),
            "company": company,
            "items": [
                {
                    "item_code": frappe.db.get_value("Item", {"item_name": "Hydraulic Pump"}, "name") or "Item-001",
                    "item_name": "Hydraulic Pump",
                    "qty": 5,
                    "rate": 30000,
                    "income_account": income_account,
                    "business_unit": "Hydraulic"
                }
            ]
        },
        {
            "customer": "Emirates NBD",
            "project": "Emirates NBD HQ - Fire Safety System",
            "business_unit": "LSA/FFE",
            "posting_date": add_days(nowdate(), -45),
            "due_date": add_days(nowdate(), -15),
            "company": company,
            "items": [
                {
                    "item_code": frappe.db.get_value("Item", {"item_name": "Fire Suppression System"}, "name") or "Item-002",
                    "item_name": "Fire Suppression System",
                    "qty": 1,
                    "rate": 400000,
                    "income_account": income_account,
                    "business_unit": "LSA/FFE"
                }
            ]
        }
    ]
    
    for si_data in sales_invoices:
        # Check if items exist, if not create them
        for item in si_data["items"]:
            if not frappe.db.exists("Item", item["item_code"]):
                create_test_item(item["item_code"], item["item_name"])
        
        sales_invoice = frappe.get_doc({
            "doctype": "Sales Invoice",
            **si_data
        })
        sales_invoice.insert(ignore_permissions=True)
        sales_invoice.submit()
        print(f"Created Sales Invoice: {sales_invoice.name} for {si_data['customer']}")


def create_test_purchase_invoices():
    """Create test purchase invoices for tracking actual costs"""
    
    # Get default company
    company = frappe.defaults.get_defaults().get("company") or frappe.get_all("Company", limit=1)[0].name
    
    # Get expense account
    expense_account = frappe.get_value("Company", company, "default_expense_account")
    
    purchase_invoices = [
        {
            "supplier": "Bosch Rexroth",
            "project": "Al Futtaim Mall - Hydraulic Elevator System",
            "business_unit": "Hydraulic",
            "posting_date": add_days(nowdate(), -25),
            "due_date": add_days(nowdate(), 5),
            "company": company,
            "items": [
                {
                    "item_code": frappe.db.get_value("Item", {"item_name": "Hydraulic Cylinder"}, "name") or "Item-003",
                    "item_name": "Hydraulic Cylinder",
                    "qty": 10,
                    "rate": 15000,
                    "expense_account": expense_account,
                    "business_unit": "Hydraulic"
                }
            ]
        },
        {
            "supplier": "Fike Corporation",
            "project": "Emirates NBD HQ - Fire Safety System",
            "business_unit": "LSA/FFE",
            "posting_date": add_days(nowdate(), -40),
            "due_date": add_days(nowdate(), -10),
            "company": company,
            "items": [
                {
                    "item_code": frappe.db.get_value("Item", {"item_name": "Fire Detection Panel"}, "name") or "Item-004",
                    "item_name": "Fire Detection Panel",
                    "qty": 5,
                    "rate": 50000,
                    "expense_account": expense_account,
                    "business_unit": "LSA/FFE"
                }
            ]
        }
    ]
    
    for pi_data in purchase_invoices:
        # Check if items exist, if not create them
        for item in pi_data["items"]:
            if not frappe.db.exists("Item", item["item_code"]):
                create_test_item(item["item_code"], item["item_name"])
        
        purchase_invoice = frappe.get_doc({
            "doctype": "Purchase Invoice",
            **pi_data
        })
        purchase_invoice.insert(ignore_permissions=True)
        purchase_invoice.submit()
        print(f"Created Purchase Invoice: {purchase_invoice.name} for {pi_data['supplier']}")


def create_test_timesheets():
    """Create test timesheets for labor cost tracking"""
    
    employees = frappe.get_all("Employee", filters={"status": "Active"}, limit=3, pluck="name")
    
    if not employees:
        print("No employees found. Skipping timesheet creation.")
        return
    
    timesheets = [
        {
            "employee": employees[0],
            "company": frappe.defaults.get_defaults().get("company") or frappe.get_all("Company", limit=1)[0].name,
            "time_logs": [
                {
                    "activity_type": "Installation",
                    "project": "Al Futtaim Mall - Hydraulic Elevator System",
                    "business_unit": "Hydraulic",
                    "from_time": f"{add_days(nowdate(), -20)} 08:00:00",
                    "to_time": f"{add_days(nowdate(), -20)} 17:00:00",
                    "hours": 8,
                    "billing_rate": 150,
                    "costing_rate": 100
                }
            ]
        },
        {
            "employee": employees[1] if len(employees) > 1 else employees[0],
            "company": frappe.defaults.get_defaults().get("company") or frappe.get_all("Company", limit=1)[0].name,
            "time_logs": [
                {
                    "activity_type": "Testing",
                    "project": "Emirates NBD HQ - Fire Safety System",
                    "business_unit": "LSA/FFE",
                    "from_time": f"{add_days(nowdate(), -35)} 08:00:00",
                    "to_time": f"{add_days(nowdate(), -35)} 16:00:00",
                    "hours": 8,
                    "billing_rate": 180,
                    "costing_rate": 120
                }
            ]
        }
    ]
    
    for ts_data in timesheets:
        timesheet = frappe.get_doc({
            "doctype": "Timesheet",
            **ts_data
        })
        timesheet.insert(ignore_permissions=True)
        timesheet.submit()
        print(f"Created Timesheet: {timesheet.name}")


def create_test_item(item_code, item_name):
    """Create a test item if it doesn't exist"""
    if not frappe.db.exists("Item", item_code):
        item = frappe.get_doc({
            "doctype": "Item",
            "item_code": item_code,
            "item_name": item_name,
            "item_group": "Products",
            "stock_uom": "Nos",
            "is_stock_item": 1
        })
        item.insert(ignore_permissions=True)
        print(f"Created Item: {item_name}")


# This function can be called manually from console
if __name__ == "__main__":
    create_test_data()
