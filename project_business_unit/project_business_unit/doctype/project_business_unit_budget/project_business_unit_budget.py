# Copyright (c) 2025, AlSafwan and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

class ProjectBusinessUnitBudget(Document):
    def calculate_revenue_recognition(self):
        """
        Calculate revenue recognition based on Percentage of Completion (POC) method
        
        POC = (Actual Cost / Planned Cost) × 100
        Recognized Revenue = MIN(POC × Planned Billing, Billed Amount)
        Deferred Revenue = Billed Amount - Recognized Revenue
        WIP = Actual Cost - Recognized Revenue
        Profit/Loss = Recognized Revenue - Actual Cost
        """
        # Calculate Percentage of Completion
        if self.planned_cost and self.planned_cost > 0:
            self.percentage_complete = (self.actual_cost / self.planned_cost) * 100
        else:
            self.percentage_complete = 0
        
        # Calculate Recognized Revenue (capped at Billed Amount)
        if self.planned_cost and self.planned_cost > 0:
            poc_revenue = (self.percentage_complete / 100) * self.planned_billing
            self.recognized_revenue = min(poc_revenue, self.billed_amount or 0)
        else:
            self.recognized_revenue = 0
        
        # Calculate Deferred Revenue
        self.deferred_revenue = (self.billed_amount or 0) - self.recognized_revenue
        
        # Calculate WIP (Work in Progress)
        self.wip = (self.actual_cost or 0) - self.recognized_revenue
        
        # Calculate Profit/Loss
        self.profit_loss = self.recognized_revenue - (self.actual_cost or 0)
        
        # Calculate Profit Margin %
        if self.recognized_revenue and self.recognized_revenue > 0:
            self.profit_margin_percent = (self.profit_loss / self.recognized_revenue) * 100
        else:
            self.profit_margin_percent = 0
