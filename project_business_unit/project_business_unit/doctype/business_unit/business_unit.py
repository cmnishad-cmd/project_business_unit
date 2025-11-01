# Copyright (c) 2025, AlSafwan and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

class BusinessUnit(Document):
    def validate(self):
        self.validate_unique_code()
    
    def validate_unique_code(self):
        """Validate that business unit code is unique"""
        if self.business_unit_code:
            existing = frappe.db.exists(
                "Business Unit",
                {
                    "business_unit_code": self.business_unit_code,
                    "name": ["!=", self.name]
                }
            )
            if existing:
                frappe.throw(f"Business Unit Code {self.business_unit_code} already exists")
