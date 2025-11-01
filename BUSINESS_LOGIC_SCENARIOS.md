# Business Logic & Scenarios
## Project Business Unit - Revenue Recognition

This document provides detailed explanations of the business logic, formulas, and real-world scenarios for the Project Business Unit app.

---

## Core Concepts

### 1. Percentage of Completion (POC) Method

The POC method recognizes revenue based on the progress of work completed, measured by costs incurred.

**Advantages:**
- Matches revenue with actual work performed
- Prevents premature revenue recognition
- Aligns with accounting standards (IAS 11, ASC 606)
- Provides accurate WIP tracking

**Key Principle:**
Revenue recognition is tied to work completion, not billing or payment.

---

## Revenue Recognition Formulas

### Formula 1: Percentage of Completion
```
POC = (Actual Cost / Planned Cost) × 100
```

**Example:**
- Planned Cost: $100,000
- Actual Cost: $35,000
- POC = (35,000 / 100,000) × 100 = 35%

### Formula 2: Recognized Revenue
```
Recognized Revenue = MIN(
    POC × Planned Billing,
    Billed Amount
)
```

**Why the MIN function?**
Revenue cannot exceed what has been billed to the customer. This prevents over-recognition.

**Example 1 - Normal Case:**
- POC: 35%
- Planned Billing: $150,000
- Billed Amount: $60,000
- POC × Planned Billing = 0.35 × 150,000 = $52,500
- **Recognized Revenue = MIN(52,500, 60,000) = $52,500**

**Example 2 - Billed Amount is Limiting Factor:**
- POC: 35%
- Planned Billing: $150,000
- Billed Amount: $40,000
- POC × Planned Billing = 0.35 × 150,000 = $52,500
- **Recognized Revenue = MIN(52,500, 40,000) = $40,000**

### Formula 3: Deferred Revenue
```
Deferred Revenue = Billed Amount - Recognized Revenue
```

**Meaning:** Money received but not yet earned.

**Example:**
- Billed Amount: $60,000
- Recognized Revenue: $52,500
- **Deferred Revenue = 60,000 - 52,500 = $7,500**

### Formula 4: Work in Progress (WIP)
```
WIP = Actual Cost - Recognized Revenue
```

**Meaning:** Work performed but not yet billed/recognized as revenue.

**Example:**
- Actual Cost: $35,000
- Recognized Revenue: $52,500
- **WIP = 35,000 - 52,500 = -$17,500**

**Interpretation:**
- **Positive WIP:** Costs incurred exceed revenue recognized (under-billed)
- **Negative WIP:** Revenue recognized exceeds costs (profitable position)

### Formula 5: Profit/Loss
```
Profit/Loss = Recognized Revenue - Actual Cost
```

**Example:**
- Recognized Revenue: $52,500
- Actual Cost: $35,000
- **Profit = 52,500 - 35,000 = $17,500**

### Formula 6: Profit Margin %
```
Profit Margin % = (Profit/Loss / Recognized Revenue) × 100
```

**Example:**
- Profit: $17,500
- Recognized Revenue: $52,500
- **Profit Margin % = (17,500 / 52,500) × 100 = 33.33%**

---

## Real-World Scenarios

### Scenario 1: Typical Project Lifecycle

**Project:** Dubai Office Tower - Fire Safety System
**Business Unit:** LSA/FFE
**Duration:** 12 months

**Budget:**
- Planned Cost: $1,000,000
- Planned Billing: $1,400,000
- Expected Profit: $400,000 (40% margin)

#### Month 1-2: Project Kickoff (10% Complete)

**Activities:**
- Initial planning and design
- Equipment procurement started
- Some installation work

**Costs Incurred:**
- Purchase Invoices: $80,000
- Timesheets: $20,000
- **Total Actual Cost: $100,000**

**Billing:**
- Mobilization advance: $200,000

**Calculations:**
- POC = 100,000 / 1,000,000 = 10%
- Expected Revenue = 10% × 1,400,000 = $140,000
- Recognized Revenue = MIN(140,000, 200,000) = **$140,000**
- Deferred Revenue = 200,000 - 140,000 = **$60,000**
- WIP = 100,000 - 140,000 = **-$40,000**
- Profit = 140,000 - 100,000 = **$40,000**
- Profit Margin = 40,000 / 140,000 = **28.57%**

**Interpretation:**
- Project is on track
- Advance payment creates deferred revenue
- Good profit margin so far
- Negative WIP indicates over-billing (good cash position)

#### Month 6: Mid-Project (50% Complete)

**Costs Incurred (Cumulative):**
- Purchase Invoices: $380,000
- Timesheets: $120,000
- **Total Actual Cost: $500,000**

**Billing (Cumulative):**
- Previous: $200,000
- Progress billing: $500,000
- **Total Billed: $700,000**

**Calculations:**
- POC = 500,000 / 1,000,000 = 50%
- Expected Revenue = 50% × 1,400,000 = $700,000
- Recognized Revenue = MIN(700,000, 700,000) = **$700,000**
- Deferred Revenue = 700,000 - 700,000 = **$0**
- WIP = 500,000 - 700,000 = **-$200,000**
- Profit = 700,000 - 500,000 = **$200,000**
- Profit Margin = 200,000 / 700,000 = **28.57%**

**Interpretation:**
- Billing matches revenue recognition perfectly
- Maintaining healthy profit margin
- Strong cash position (negative WIP)

#### Month 12: Project Completion (100% Complete)

**Costs Incurred (Cumulative):**
- Purchase Invoices: $750,000
- Timesheets: $240,000
- Miscellaneous: $10,000
- **Total Actual Cost: $1,000,000**

**Billing (Cumulative):**
- **Total Billed: $1,400,000**

**Calculations:**
- POC = 1,000,000 / 1,000,000 = 100%
- Expected Revenue = 100% × 1,400,000 = $1,400,000
- Recognized Revenue = MIN(1,400,000, 1,400,000) = **$1,400,000**
- Deferred Revenue = 1,400,000 - 1,400,000 = **$0**
- WIP = 1,000,000 - 1,400,000 = **-$400,000**
- Profit = 1,400,000 - 1,000,000 = **$400,000**
- Profit Margin = 400,000 / 1,400,000 = **28.57%**

**Interpretation:**
- Project completed on budget
- Achieved expected profit of $400,000
- All revenue recognized
- No deferred revenue or WIP

---

### Scenario 2: Cost Overrun

**Project:** Industrial Automation System
**Business Unit:** Automation

**Budget:**
- Planned Cost: $500,000
- Planned Billing: $650,000

#### At 80% Progress (by Planned Cost)

**Actual Situation:**
- **Actual Cost: $550,000** (110% of planned - OVERRUN)
- **Billed Amount: $520,000** (80% billing)

**Calculations:**
- POC = 550,000 / 500,000 = 110% (Over 100%!)
- Expected Revenue = 110% × 650,000 = $715,000
- Recognized Revenue = MIN(715,000, 520,000) = **$520,000** (capped at billed)
- Deferred Revenue = 520,000 - 520,000 = **$0**
- WIP = 550,000 - 520,000 = **$30,000** (POSITIVE - Under-billed)
- Profit = 520,000 - 550,000 = **-$30,000** (LOSS)
- Profit Margin = -30,000 / 520,000 = **-5.77%**

**Red Flags:**
- ⚠️ Cost overrun (110% of budget at 80% completion)
- ⚠️ Currently showing loss
- ⚠️ Positive WIP indicates under-billing for work done
- ⚠️ Project at risk of overall loss

**Corrective Actions:**
1. Issue change orders for additional scope
2. Negotiate additional billing with customer
3. Implement strict cost control
4. Review project management processes

---

### Scenario 3: Early Billing / Advance Payment

**Project:** Hydraulic System Installation
**Business Unit:** Hydraulic

**Budget:**
- Planned Cost: $300,000
- Planned Billing: $420,000

#### Early Stage (5% Work Done)

**Actual Situation:**
- **Actual Cost: $15,000** (5% of planned)
- **Billed Amount: $200,000** (Large advance payment)

**Calculations:**
- POC = 15,000 / 300,000 = 5%
- Expected Revenue = 5% × 420,000 = $21,000
- Recognized Revenue = MIN(21,000, 200,000) = **$21,000**
- Deferred Revenue = 200,000 - 21,000 = **$179,000** (LARGE)
- WIP = 15,000 - 21,000 = **-$6,000**
- Profit = 21,000 - 15,000 = **$6,000**
- Profit Margin = 6,000 / 21,000 = **28.57%**

**Interpretation:**
- ✅ Strong cash position
- ✅ Large deferred revenue shows advance payment
- ✅ System correctly prevents over-recognition
- ⚠️ Must track deferred revenue for tax purposes
- ⚠️ Customer expects delivery!

---

### Scenario 4: Multiple Business Units in One Project

**Project:** Mall Development Package
**Multiple Business Units**

#### Business Unit 1: Hydraulic
**Budget:**
- Planned Cost: $400,000
- Planned Billing: $550,000

**Current:**
- Actual Cost: $200,000 (50%)
- Billed: $300,000

**Calculations:**
- POC = 50%
- Recognized Revenue = MIN(275,000, 300,000) = **$275,000**
- Deferred Revenue = **$25,000**
- WIP = **-$75,000**
- Profit = **$75,000** (27.27% margin)

#### Business Unit 2: Automation
**Budget:**
- Planned Cost: $300,000
- Planned Billing: $420,000

**Current:**
- Actual Cost: $180,000 (60%)
- Billed: $200,000

**Calculations:**
- POC = 60%
- Recognized Revenue = MIN(252,000, 200,000) = **$200,000** (billed caps)
- Deferred Revenue = **$0**
- WIP = **-$20,000**
- Profit = **$20,000** (10% margin)

#### Business Unit 3: LSA/FFE
**Budget:**
- Planned Cost: $200,000
- Planned Billing: $280,000

**Current:**
- Actual Cost: $120,000 (60%)
- Billed: $100,000

**Calculations:**
- POC = 60%
- Recognized Revenue = MIN(168,000, 100,000) = **$100,000**
- Deferred Revenue = **$0**
- WIP = **$20,000** (POSITIVE - Under-billed)
- Profit = **-$20,000** (LOSS - -20% margin)

#### Project Total
- Total Actual Cost: $500,000
- Total Billed: $600,000
- Total Recognized Revenue: $575,000
- Total Deferred Revenue: $25,000
- Total WIP: -$75,000
- Total Profit: $75,000 (13.04% margin)

**Management Insights:**
- ✅ Hydraulic performing well
- ⚠️ Automation billed less than work done - invoice needed
- ⚠️ LSA/FFE showing loss and under-billed - URGENT attention

---

## Accounting Treatment

### Month-End Revenue Recognition Entry

Based on Scenario 1, Month 6:

**Journal Entry:**
```
Date: June 30, 2025
Reference: Revenue Recognition - Dubai Tower Project - LSA/FFE

Dr. Deferred Revenue Account          $60,000
   Cr. Revenue Account                           $60,000

(To recognize revenue based on POC: $140,000 total recognized,
 previous recognition was $80,000, so $60,000 this month)
```

**WIP Treatment (Optional):**
```
Dr. WIP Account                        $100,000
   Cr. Project Cost Account                      $100,000

(To record work in progress at cost)
```

---

## Key Performance Indicators (KPIs)

### 1. POC Variance
```
POC Variance = Actual POC - Target POC
```

Target POC can be based on time elapsed or milestones.

### 2. Cost Performance Index (CPI)
```
CPI = Planned Cost for Work Done / Actual Cost
CPI = (POC × Planned Cost) / Actual Cost
```

**Example:**
- POC: 50%
- Planned Cost: $1,000,000
- Actual Cost: $500,000
- CPI = (0.5 × 1,000,000) / 500,000 = 1.0 (On budget)

**Interpretation:**
- CPI > 1.0: Under budget ✅
- CPI = 1.0: On budget ✅
- CPI < 1.0: Over budget ⚠️

### 3. Revenue Performance Index
```
RPI = Recognized Revenue / Billed Amount
```

**Interpretation:**
- RPI > 1.0: Cannot occur (capped by formula)
- RPI = 1.0: Revenue fully recognized ✅
- RPI < 1.0: Deferred revenue exists ⚠️

---

## Best Practices

### 1. Regular Reconciliation
- Daily: Update costs from Purchase Invoices & Timesheets
- Weekly: Review POC and cost performance
- Monthly: Generate revenue recognition entries
- Quarterly: Comprehensive project review

### 2. Accurate Cost Tracking
- Tag all costs to correct business unit
- Use timesheets for labor tracking
- Include all indirect costs
- Regular cost audits

### 3. Proper Billing
- Bill according to milestones
- Match billing to work completion
- Manage customer expectations
- Track payment collection

### 4. Documentation
- Maintain scope documentation
- Track change orders
- Document cost overruns
- Keep audit trail

---

## Common Questions

### Q1: What if POC exceeds 100%?
**A:** This indicates cost overrun. The system allows it, but Recognized Revenue is still capped at Billed Amount.

### Q2: Can I recognize more revenue than billed?
**A:** No. The MIN function ensures Recognized Revenue never exceeds Billed Amount.

### Q3: What does negative WIP mean?
**A:** Good position - you've billed more than costs incurred (good cash flow).

### Q4: What does positive WIP mean?
**A:** Under-billed - costs exceed revenue (need to invoice customer).

### Q5: How to handle change orders?
**A:** Update Planned Cost and Planned Billing in the Business Unit Budget.

### Q6: What about retention money?
**A:** Include in Billed Amount when invoiced, even if not collected.

---

## Compliance & Standards

### International Accounting Standards
- **IAS 11:** Construction Contracts (superseded by IFRS 15)
- **IFRS 15:** Revenue from Contracts with Customers
- **ASC 606:** Revenue Recognition (US GAAP)

### Key Principles
1. Revenue recognized as performance obligations are satisfied
2. Measure progress toward completion
3. Match revenue with actual work performed
4. Disclose significant judgments and estimates

---

**Document Version:** 1.0
**Last Updated:** November 1, 2025
