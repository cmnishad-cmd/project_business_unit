from . import __version__ as app_version

app_name = "project_business_unit"
app_title = "Project Business Unit"
app_publisher = "AlSafwan"
app_description = "Multi-business unit project management with revenue recognition"
app_icon = "octicon octicon-organization"
app_color = "blue"
app_email = "admin@alsafwan.com"
app_license = "MIT"

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/project_business_unit/css/project_business_unit.css"
# app_include_js = "/assets/project_business_unit/js/project_business_unit.js"

# include js, css files in header of web template
# web_include_css = "/assets/project_business_unit/css/project_business_unit.css"
# web_include_js = "/assets/project_business_unit/js/project_business_unit.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "project_business_unit/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
doctype_js = {
    "Project": "public/js/project.js",
    "Sales Order": "public/js/sales_order.js",
    "Sales Invoice": "public/js/sales_invoice.js",
    "Purchase Invoice": "public/js/purchase_invoice.js",
    "Timesheet": "public/js/timesheet.js"
}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
#	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# generators = ["Business Unit"]

# Installation
# ------------

# before_install = "project_business_unit.install.before_install"
after_install = "project_business_unit.install.after_install"

# Desk Notifications
# -------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "project_business_unit.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

doc_events = {
    "Sales Order": {
        "on_submit": "project_business_unit.project_business_unit.api.revenue_recognition.update_project_billed_amount",
        "on_cancel": "project_business_unit.project_business_unit.api.revenue_recognition.update_project_billed_amount"
    },
    "Sales Invoice": {
        "on_submit": "project_business_unit.project_business_unit.api.revenue_recognition.update_project_billed_amount",
        "on_cancel": "project_business_unit.project_business_unit.api.revenue_recognition.update_project_billed_amount"
    },
    "Purchase Invoice": {
        "on_submit": "project_business_unit.project_business_unit.api.revenue_recognition.update_project_actual_cost",
        "on_cancel": "project_business_unit.project_business_unit.api.revenue_recognition.update_project_actual_cost"
    },
    "Timesheet": {
        "on_submit": "project_business_unit.project_business_unit.api.revenue_recognition.update_project_actual_cost",
        "on_cancel": "project_business_unit.project_business_unit.api.revenue_recognition.update_project_actual_cost"
    },
    "Expense Claim": {
        "on_submit": "project_business_unit.project_business_unit.api.revenue_recognition.update_project_actual_cost",
        "on_cancel": "project_business_unit.project_business_unit.api.revenue_recognition.update_project_actual_cost"
    }
}

# Scheduled Tasks
# ---------------

scheduler_events = {
    "daily": [
        "project_business_unit.project_business_unit.api.revenue_recognition.recalculate_all_projects"
    ]
}

# Testing
# -------

# before_tests = "project_business_unit.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "project_business_unit.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "project_business_unit.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]


# User Data Protection
# --------------------

user_data_fields = [
    {
        "doctype": "{doctype_1}",
        "filter_by": "{filter_by}",
        "redact_fields": ["{field_1}", "{field_2}"],
        "partial": 1,
    },
    {
        "doctype": "{doctype_2}",
        "filter_by": "{filter_by}",
        "partial": 1,
    },
    {
        "doctype": "{doctype_3}",
        "strict": False,
    },
    {
        "doctype": "{doctype_4}"
    }
]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"project_business_unit.auth.validate"
# ]

# Fixtures - for exporting custom data
fixtures = [
    {
        "dt": "Custom Field",
        "filters": [
            ["name", "in", [
                "Project-business_unit_section",
                "Project-business_unit_budget",
                "Sales Order-business_unit",
                "Sales Order Item-business_unit",
                "Sales Invoice-business_unit",
                "Sales Invoice Item-business_unit",
                "Purchase Invoice-business_unit",
                "Purchase Invoice Item-business_unit",
                "Timesheet-business_unit",
                "Timesheet Detail-business_unit",
                "Expense Claim-business_unit"
            ]]
        ]
    },
    {
        "dt": "Business Unit"
    }
]
