# Installation & Testing Guide
## Project Business Unit ERPNext App

This guide provides step-by-step instructions for installing and testing the Project Business Unit app.

---

## Prerequisites

- ERPNext installation (v13, v14, or v15)
- Bench command-line access OR Frappe Cloud account
- Basic understanding of ERPNext Projects module

---

## Installation Methods

### Method 1: Local Installation (Development/Testing)

#### Step 1: Download the App

Option A - If you have the app as a ZIP file:
```bash
cd /path/to/frappe-bench
unzip project_business_unit.zip -d apps/
```

Option B - If you have it in a folder:
```bash
cd /path/to/frappe-bench
cp -r /path/to/project_business_unit apps/
```

#### Step 2: Install on Site
```bash
bench --site your-site-name.com install-app project_business_unit
```

#### Step 3: Migrate
```bash
bench --site your-site-name.com migrate
```

#### Step 4: Build Assets
```bash
bench build --app project_business_unit
```

#### Step 5: Restart
```bash
bench restart
```

#### Step 6: Clear Cache
```bash
bench --site your-site-name.com clear-cache
```

### Method 2: Frappe Cloud Installation

#### Step 1: Prepare Git Repository

1. Create a new GitHub repository (e.g., `project_business_unit`)
2. Upload all app files to the repository
3. Ensure the repository is public or accessible to your Frappe Cloud

#### Step 2: Install via Frappe Cloud Dashboard

1. Login to your Frappe Cloud account
2. Navigate to your site
3. Click on **"Apps"** tab
4. Click **"Install App"**
5. Enter your GitHub repository URL
6. Click **"Install"**
7. Wait for installation to complete (5-10 minutes)

### Method 3: Production Installation

```bash
# Navigate to bench directory
cd /path/to/frappe-bench

# Get the app from GitHub
bench get-app https://github.com/yourusername/project_business_unit

# Install on site
bench --site production-site.com install-app project_business_unit

# Migrate
bench --site production-site.com migrate

# Build assets
bench build --app project_business_unit

# Restart
sudo supervisorctl restart all
```

---

## Post-Installation Verification

### 1. Check if App is Installed

```bash
bench --site your-site-name.com console
```

In console:
```python
frappe.get_installed_apps()
# Should include 'project_business_unit' in the list
```

### 2. Verify Business Units Created

1. Login to ERPNext
2. Search for **"Business Unit"** in the awesome bar
3. You should see three default business units:
   - Hydraulic (HYD)
   - Automation (AUTO)
   - LSA/FFE (LSA)

### 3. Verify Custom Fields

1. Go to **Customize Form**
2. Select **"Project"** DocType
3. Look for **"Business Unit Budget & Revenue Recognition"** section
4. Should see **"Business Unit Budget"** table field

### 4. Verify Reports

1. Go to **Reports**
2. Search for:
   - **Business Unit Profitability**
   - **Project Revenue Recognition**

---

## Creating Test Data for Quality Assurance

### Option 1: Automated Test Data Creation

```bash
bench --site your-site-name.com console
```

In console:
```python
from project_business_unit.project_business_unit.fixtures import create_test_data
create_test_data()
```

This creates:
- 3 Customers
- 3 Suppliers
- 3 Employees
- 3 Projects with Business Unit Budgets
- Sales Invoices
- Purchase Invoices
- Timesheets

### Option 2: Manual Test Data Creation

#### A. Create Business Units (Already done during installation)

Verify by going to: **Business Unit** list

#### B. Create a Test Customer

1. Go to: **Customer** > **New**
2. Customer Name: **Test Customer ABC**
3. Customer Group: **Commercial**
4. Territory: **All Territories**
5. Save

#### C. Create a Test Project with Business Unit Budget

1. Go to: **Project** > **New**
2. Project Name: **Test Project - Quality Check**
3. Customer: **Test Customer ABC**
4. Expected Start Date: Today's date
5. Expected End Date: 6 months from now
6. Company: Your company
7. Scroll to **"Business Unit Budget & Revenue Recognition"**
8. Click **"Add Row"**:
   - Business Unit: **Hydraulic**
   - Planned Cost: **100,000**
   - Planned Billing: **130,000**
9. Click **"Add Row"** again:
   - Business Unit: **Automation**
   - Planned Cost: **50,000**
   - Planned Billing: **70,000**
10. Save

#### D. Create Test Items (if not exist)

1. Go to: **Item** > **New**
2. Item Code: **TEST-PUMP-001**
3. Item Name: **Test Hydraulic Pump**
4. Item Group: **Products**
5. Save

#### E. Create Test Sales Invoice

1. Go to: **Sales Invoice** > **New**
2. Customer: **Test Customer ABC**
3. Project: **Test Project - Quality Check**
4. Business Unit: **Hydraulic**
5. Add Item:
   - Item: **TEST-PUMP-001**
   - Qty: **2**
   - Rate: **30,000**
6. Save and Submit

#### F. Create Test Purchase Invoice

1. Create a test supplier first (if needed)
2. Go to: **Purchase Invoice** > **New**
3. Supplier: Your test supplier
4. Project: **Test Project - Quality Check**
5. Business Unit: **Hydraulic**
6. Add Item:
   - Item: **TEST-PUMP-001**
   - Qty: **2**
   - Rate: **20,000**
7. Save and Submit

#### G. Create Test Timesheet

1. Create a test employee first (if needed)
2. Go to: **Timesheet** > **New**
3. Employee: Your test employee
4. Add Time Log:
   - Activity Type: **Installation**
   - Project: **Test Project - Quality Check**
   - Business Unit: **Hydraulic**
   - Hours: **40**
   - Billing Rate: **100**
   - Costing Rate: **80**
5. Save and Submit

---

## Testing & Quality Checks

### Test 1: Verify Revenue Recognition Calculations

1. Open Project: **Test Project - Quality Check**
2. Check the **Business Unit Budget** table
3. Verify for **Hydraulic** row:
   - **Billed Amount** = $60,000 (from Sales Invoice)
   - **Actual Cost** = $43,200 ($40,000 purchase + $3,200 timesheet)
   - **Percentage Complete** = 43.2% (43,200 / 100,000)
   - **Recognized Revenue** = $56,160 (43.2% of 130,000)
   - **Deferred Revenue** = $3,840 (60,000 - 56,160)
   - **WIP** = -$12,960 (43,200 - 56,160)
   - **Profit/Loss** = $12,960 (56,160 - 43,200)
   - **Profit Margin %** = 23.08%

### Test 2: Manual Recalculation

1. Open the test project
2. Click **Actions** > **Recalculate Revenue**
3. Verify that calculations update correctly
4. Check that the page reloads with new values

### Test 3: Revenue Recognition Journal Entry

1. Open the test project
2. Click **Actions** > **Generate Revenue Entry**
3. Select today's date
4. Click **Generate**
5. Verify Journal Entry is created
6. Check accounting entries:
   - Debit: Deferred Revenue
   - Credit: Revenue Account

### Test 4: Business Unit Profitability Report

1. Go to: **Reports** > **Business Unit Profitability**
2. Run without filters
3. Verify:
   - Shows all business units
   - Shows projects under each unit
   - Shows summary rows
   - Chart displays correctly

4. Filter by **Business Unit**: **Hydraulic**
5. Verify only Hydraulic projects shown

### Test 5: Project Revenue Recognition Report

1. Go to: **Reports** > **Project Revenue Recognition**
2. Run without filters
3. Verify all projects displayed with:
   - % Complete
   - WIP
   - Deferred Revenue
   - To Bill amount

4. Check **"Show Only High WIP"**
5. Verify only projects with WIP > 0 shown

### Test 6: Automatic Updates

1. Create another Sales Invoice for the same project
2. Check project again
3. Verify **Billed Amount** increased
4. Verify **Recognized Revenue** recalculated
5. Verify **Deferred Revenue** updated

### Test 7: Multiple Business Units in Single Transaction

1. Create a Sales Invoice
2. Add multiple items with different business units
3. Verify each business unit's billed amount updated separately

### Test 8: Document Cancellation

1. Cancel a submitted Sales Invoice
2. Open the related project
3. Verify **Billed Amount** decreased
4. Verify all calculations updated

### Test 9: Edge Cases

#### Over-billing Scenario
1. Create Sales Invoice > Planned Billing
2. Verify **Recognized Revenue** capped at POC-based amount
3. Verify **Deferred Revenue** is positive

#### Over-cost Scenario
1. Create Purchase Invoices > Planned Cost
2. Verify **Percentage Complete** can exceed 100%
3. Verify **Recognized Revenue** never exceeds **Billed Amount**

### Test 10: Scheduled Task

```bash
bench --site your-site-name.com console
```

```python
from project_business_unit.project_business_unit.api.revenue_recognition import recalculate_all_projects
recalculate_all_projects()
```

Verify all active projects recalculated without errors.

---

## Common Issues & Solutions

### Issue 1: Custom Fields Not Visible

**Solution:**
```bash
bench --site your-site-name.com migrate
bench --site your-site-name.com clear-cache
bench restart
```

### Issue 2: JavaScript Not Loading

**Solution:**
```bash
bench build --app project_business_unit
bench --site your-site-name.com clear-cache
bench restart
```

### Issue 3: Reports Not Showing

**Solution:**
```bash
bench --site your-site-name.com migrate
bench --site your-site-name.com reload-doctype "Report"
```

### Issue 4: Calculations Not Updating Automatically

**Solution:**
1. Check that documents are **submitted** (not just saved)
2. Use manual recalculation: **Actions** > **Recalculate Revenue**
3. Verify hooks are working:

```bash
bench --site your-site-name.com console
```

```python
from project_business_unit import hooks
print(hooks.doc_events)
```

### Issue 5: Permission Errors

**Solution:**
1. Go to: **Role Permission Manager**
2. Select **Business Unit** DocType
3. Ensure appropriate roles have access
4. Ensure custom fields have correct permissions

---

## Performance Testing

### Load Testing
Create 100 projects with test data:

```python
# bench console
from project_business_unit.project_business_unit.fixtures import create_test_projects

for i in range(100):
    create_test_projects()  # This needs to be modified for bulk creation
```

### Report Performance
1. Run reports with 100+ projects
2. Verify response time < 5 seconds
3. Check database query optimization

---

## Checklist for Go-Live

- [ ] All custom fields visible
- [ ] Business Units created
- [ ] Test project with complete workflow tested
- [ ] Revenue recognition calculations verified
- [ ] Reports running correctly
- [ ] Accounting entries correct
- [ ] User permissions configured
- [ ] Training documentation prepared
- [ ] Backup taken before installation
- [ ] Rollback plan documented

---

## Support & Troubleshooting

If you encounter issues:

1. Check ERPNext Error Log:
   - Go to: **Error Log** list
   - Filter by today's date

2. Check Console Logs:
   - Open browser console (F12)
   - Look for JavaScript errors

3. Check Bench Logs:
```bash
tail -f /path/to/frappe-bench/logs/bench-name.log
```

4. Enable Debug Mode:
```bash
bench --site your-site-name.com set-config developer_mode 1
bench restart
```

---

## Next Steps After Testing

1. **Production Deployment:**
   - Install on production site
   - Migrate existing projects if needed
   - Train users

2. **Customization:**
   - Add more business units
   - Customize reports
   - Adjust revenue recognition logic if needed

3. **Integration:**
   - Integrate with accounting workflows
   - Setup automated month-end processes
   - Configure dashboards

---

## Contact

For support or questions:
- Email: admin@alsafwan.com
- GitHub Issues: [Create an issue]

---

**Document Version:** 1.0
**Last Updated:** November 1, 2025
