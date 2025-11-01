# Project Business Unit - ERPNext Custom App

A comprehensive multi-business unit project management solution for ERPNext with Percentage of Completion (POC) revenue recognition.

## Features

### 🎯 Core Functionality

1. **Multi-Business Unit Tracking**
   - Track projects across multiple business units (Hydraulic, Automation, LSA/FFE)
   - Separate budget planning for each business unit
   - Independent cost and revenue tracking per unit

2. **Revenue Recognition (POC Method)**
   - Automatic calculation based on Percentage of Completion
   - Formula: `Recognized Revenue = MIN(POC × Planned Billing, Billed Amount)`
   - Real-time WIP (Work in Progress) tracking
   - Deferred Revenue management
   - Revenue cap at billed amount

3. **Cost Tracking**
   - Purchase Invoices (materials & subcontractors)
   - Timesheets (labor costs)
   - Expense Claims
   - Automatic aggregation by business unit

4. **Profitability Analysis**
   - Real-time profit/loss calculation
   - Profit margin percentage
   - Business unit comparison
   - Project-level insights

5. **Comprehensive Reports**
   - Business Unit Profitability Report
   - Project Revenue Recognition Report
   - WIP Analysis
   - Deferred Revenue Tracking

## Installation

### Option 1: Manual Installation via Bench (Recommended)

1. **Navigate to your Frappe bench directory:**
```bash
cd /path/to/frappe-bench
```

2. **Get the app:**
```bash
bench get-app /path/to/project_business_unit
```

3. **Install on your site:**
```bash
bench --site your-site-name.com install-app project_business_unit
```

4. **Migrate the site:**
```bash
bench --site your-site-name.com migrate
```

5. **Restart bench:**
```bash
bench restart
```

### Option 2: Frappe Cloud Installation

1. **Upload the app to your GitHub repository**
2. **In Frappe Cloud Dashboard:**
   - Go to your site
   - Click on "Apps" tab
   - Click "Install App"
   - Provide your GitHub repository URL
   - Wait for installation to complete

### Option 3: Install from GitHub

```bash
cd /path/to/frappe-bench
bench get-app https://github.com/yourusername/project_business_unit
bench --site your-site-name.com install-app project_business_unit
bench --site your-site-name.com migrate
bench restart
```

## Initial Setup

### 1. Create Business Units

After installation, three default business units are created:
- **Hydraulic** (Code: HYD)
- **Automation** (Code: AUTO)
- **LSA/FFE** (Code: LSA)

You can add more or modify these:
1. Go to: **Business Unit** DocType
2. Create new business units as needed
3. Link to appropriate Cost Centers

### 2. Create Test Data (Optional)

To populate your system with test data for quality checking:

```bash
bench --site your-site-name.com console
```

Then in the console:
```python
from project_business_unit.project_business_unit.fixtures import create_test_data
create_test_data()
```

This creates:
- 3 Sample Customers
- 3 Sample Suppliers
- 3 Sample Employees
- 3 Sample Projects with Business Unit Budgets
- Sample Sales Invoices
- Sample Purchase Invoices
- Sample Timesheets

## Usage Guide

### Creating a Project with Business Unit Budgets

1. **Create a New Project:**
   - Go to: **Project** > **New**
   - Fill in basic project details (Name, Customer, Dates)

2. **Add Business Unit Budgets:**
   - Scroll to "Business Unit Budget & Revenue Recognition" section
   - Click "Add Row" in the Business Unit Budget table
   - Select Business Unit (e.g., Hydraulic)
   - Enter **Planned Cost** (e.g., 500,000)
   - Enter **Planned Billing** (e.g., 650,000)
   - Add rows for other business units as needed

3. **Save the Project**

### Recording Costs

#### Purchase Invoices
1. Create Purchase Invoice
2. Link to **Project**
3. Select **Business Unit**
4. System automatically updates **Actual Cost** for that business unit

#### Timesheets
1. Create Timesheet
2. In Time Log details:
   - Select **Project**
   - Select **Business Unit**
   - Enter hours and rates
3. System calculates labor cost and updates Actual Cost

#### Expense Claims
1. Create Expense Claim
2. Link to **Project**
3. Select **Business Unit**
4. System adds to Actual Cost

### Recording Revenue/Billing

#### Sales Invoices
1. Create Sales Invoice
2. Link to **Project**
3. Select **Business Unit**
4. System automatically:
   - Updates **Billed Amount**
   - Recalculates **Recognized Revenue**
   - Updates **Deferred Revenue**
   - Recalculates **WIP**

### Revenue Recognition Calculations

The system automatically calculates:

```
Percentage of Completion (POC) = (Actual Cost / Planned Cost) × 100

Recognized Revenue = MIN(POC × Planned Billing, Billed Amount)

Deferred Revenue = Billed Amount - Recognized Revenue

WIP (Work in Progress) = Actual Cost - Recognized Revenue

Profit/Loss = Recognized Revenue - Actual Cost

Profit Margin % = (Profit/Loss / Recognized Revenue) × 100
```

### Manual Recalculation

If you need to manually recalculate a project:

1. Open the Project
2. Click **Actions** > **Recalculate Revenue**
3. System recalculates all business unit budgets

### Generating Revenue Recognition Journal Entry

To create accounting entries for revenue recognition:

1. Open the Project
2. Click **Actions** > **Generate Revenue Entry**
3. Select Posting Date
4. Click **Generate**
5. System creates Journal Entry moving:
   - Deferred Revenue → Revenue
   - WIP → Cost (optional)

## Reports

### 1. Business Unit Profitability Report

**Path:** Reports > Project Business Unit > Business Unit Profitability

**Features:**
- View profitability by business unit across all projects
- Filter by Business Unit, Project, Status, Company
- Visual charts showing revenue vs cost vs profit
- Summary rows for each business unit

**Use Case:** Compare performance of Hydraulic vs Automation vs LSA/FFE units

### 2. Project Revenue Recognition Report

**Path:** Reports > Project Business Unit > Project Revenue Recognition

**Features:**
- Track revenue recognition status by project
- View WIP and Deferred Revenue
- Filter for high WIP or high Deferred Revenue
- Track "To Bill" amounts

**Use Case:** Identify projects needing billing or cost control

## Business Logic Summary

### Revenue Recognition Flow

```
1. Project Created → Business Unit Budgets Defined
   ↓
2. Work Performed → Costs Recorded (Purchase Invoice, Timesheet, Expense Claim)
   ↓
3. Actual Cost Updated → POC % Calculated
   ↓
4. Customer Billed → Sales Invoice Created
   ↓
5. Billed Amount Updated → Recognized Revenue Calculated (capped at Billed Amount)
   ↓
6. Deferred Revenue = Billed - Recognized
7. WIP = Actual Cost - Recognized Revenue
   ↓
8. Month End → Generate Revenue Recognition Journal Entry
```

### Example Scenario

**Project:** Al Futtaim Mall - Hydraulic Elevator System
**Business Unit:** Hydraulic

**Budget:**
- Planned Cost: $500,000
- Planned Billing: $650,000

**At 30% Completion:**
- Actual Cost: $150,000 (30% of planned)
- POC: 30%
- Expected Revenue: $195,000 (30% of $650,000)
- Billed Amount: $250,000 (customer billed early)
- **Recognized Revenue: $195,000** (capped by POC, not by billed)
- **Deferred Revenue: $55,000** ($250,000 - $195,000)
- **WIP: -$45,000** ($150,000 - $195,000)
- **Profit: $45,000** ($195,000 - $150,000)

**At 60% Completion:**
- Actual Cost: $300,000
- POC: 60%
- Expected Revenue: $390,000 (60% of $650,000)
- Billed Amount: $250,000 (no new billing)
- **Recognized Revenue: $250,000** (capped at billed amount)
- **Deferred Revenue: $0**
- **WIP: $50,000** ($300,000 - $250,000)
- **Profit: -$50,000** (loss so far)

## Scheduled Tasks

The app includes a daily scheduled task that:
- Recalculates all active projects
- Updates all business unit budgets
- Ensures data consistency

**Schedule:** Daily at midnight

## Customization

### Adding More Business Units

1. Go to **Business Unit** list
2. Create new business unit with unique code
3. Use in projects immediately

### Customizing Revenue Recognition Logic

Edit: `project_business_unit/project_business_unit/api/revenue_recognition.py`

### Adding Custom Reports

Create new reports in: `project_business_unit/project_business_unit/report/`

## Troubleshooting

### Custom Fields Not Showing

```bash
bench --site your-site-name.com migrate
bench --site your-site-name.com clear-cache
bench restart
```

### Calculations Not Updating

1. Open Project
2. Click **Actions** > **Recalculate Revenue**
3. Or run daily scheduled task manually:

```bash
bench --site your-site-name.com console
```

```python
from project_business_unit.project_business_unit.api.revenue_recognition import recalculate_all_projects
recalculate_all_projects()
```

### Test Data Not Loading

```bash
bench --site your-site-name.com console
```

```python
from project_business_unit.project_business_unit.fixtures import create_test_data
create_test_data()
```

## Technical Details

### Custom Fields Added

**Project:**
- business_unit_budget (Table)

**Sales Order/Invoice:**
- business_unit (Link)

**Sales Order/Invoice Item:**
- business_unit (Link)

**Purchase Invoice:**
- business_unit (Link)

**Purchase Invoice Item:**
- business_unit (Link)

**Timesheet:**
- business_unit (Link)

**Timesheet Detail:**
- business_unit (Link)

**Expense Claim:**
- business_unit (Link)

### DocTypes Created

1. **Business Unit** - Master for business units
2. **Project Business Unit Budget** - Child table for project budgets

### Reports Created

1. **Business Unit Profitability** - Script Report
2. **Project Revenue Recognition** - Script Report

## Support

For issues, questions, or contributions:
- Create an issue on GitHub
- Contact: admin@alsafwan.com

## License

MIT License

## Version

1.0.0

## Credits

Developed by AlSafwan
Powered by Frappe & ERPNext
