# TechZone – Laptop Retail Management System

## Company Overview

TechZone is a laptop retail business involved in purchasing, selling and servicing laptops. The company uses ERPNext to manage purchasing, sales, inventory, customer information and warranty operations. The project focuses on customizing ERPNext to meet TechZone's business requirements.

## Files Created and Modified

1. **`laptop/hooks.py`** – Modified hooks:
   - `doctype_js` – Registered custom JavaScript for Sales Invoice.
   - `doc_events` – Registered Python functions for Purchase Order price validation and warranty-related document events.

2. **`laptop/purchase_order.py`** – Created purchase price variation logic to compare current and previous purchase rates, calculate percentage variations, display price alerts and set manager approval requirements.

3. **`laptop/api.py`** – Created backend APIs for warranty extension, validation and generating separate warranty extension invoices.

4. **`laptop/public/js/sales_invoice.js`** – Created an Extend Warranty button and dialog with Serial No selection and extension periods (6 Months, 1 Year and 2 Years).

5. **`laptop/techzone_report.py`** – Created a Script Report using Python and SQL INNER JOIN to retrieve customer, item code, quantity, rate and amount from submitted Sales Invoices.

6. **Sales Invoice Custom Fields** – Created six warranty-related fields: `is_warranty_extension`, `original_sales_invoice`, `warranty_serial_no`, `extension_period`, `new_warranty_expiry` and `warranty_updated`.

7. **Purchase Order Custom Fields** – Created `custom_price_variation_`, `custom_price_alert` and `custom_requires_manager_approval`.

8. **TechZone Settings** – Created a Single DocType with price control and warranty extension configuration fields.

9. **Custom Print Format** – Created a TechZone Sales Invoice Print Format using HTML, CSS and Jinja.
