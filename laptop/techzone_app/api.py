import frappe
from frappe.utils import flt, getdate, add_months, today

@frappe.whitelist()
def warranty_extend(invoice, serial_no, extended_date):
    original = frappe.get_doc("Sales Invoice", invoice)
    
    found = False
    item_selected = None
    for row in original.items:
        if row.serial_no == serial_no:
            item_selected = row.item_code
            found = True
            break
        
        if row.serial_and_batch_bundle and frappe.db.exists("Serial and Batch Entry",{
            "parent" : row.serial_and_batch_bundle,
            "serial_no" : serial_no
        }):
            item_selected = row.item_code
            found = True
            break
        
    if not found:
        frappe.throw("serial no not found in the invoice")
    
    settings = frappe.get_single("TechZone settings")  
    periods = {
        "6 Months" : (6, "6_months_price"),
        "1 Year" : (12, "1_year_price"),
        "2 Years" : (24, "2_year_price")
    }
    
    months, price = periods[extended_date]
    rate = settings.get(price)
    
    serial = frappe.get_doc("Serial No", serial_no)
    
    expiry = add_months(max(getdate(serial.warranty_expiry_date), getdate(today())), months)
    invoice = frappe.new_doc("Sales Invoice")
    
    invoice.company = original.company
    invoice.posting_date = original.posting_date
    invoice.customer = original.customer
    
    invoice.append("items",{
        "item_code" : item_selected,
        "qty" : 1,
        "rate" : rate
    })
    
    invoice.custom_is_warranty_extension = 1
    invoice.custom_original_sales_invoice = original.name
    invoice.custom_extension_period = extended_date
    invoice.custom_new_warranty_expiry = expiry
    invoice.custom_warranty_serial_no = serial_no
    
    invoice.set_missing_values()
    invoice.insert()
    
    return invoice.name

def activate_warranty(invoice):
    
    original = frappe.get_doc("Sales Invoice", invoice)
    
    if original.docstatus != 1 or original.outstanding_amount > 0:
        return
    
    if original.custom_warranty_updated:
        return
    
    if not original.custom_is_warranty_extension:
        return
    
    serial = frappe.get_doc("Serial No", original.custom_warranty_serial_no)
    if serial.warranty_expiry_date:
        curr = serial.warranty_expiry_date
    else:
        curr = today()
        
    new = original.custom_new_warranty_expiry
    
    expiry_date = max(getdate(curr), getdate(new)) if curr else getdate(new)
    serial.db_set("warranty_expiry_date", expiry_date)

    original.db_set("custom_warranty_updated", 1)
    
    
    
    
def on_payment_entry_submit(doc, method = None):
    for row in doc.references:
        if row.reference_doctype == "Sales Invoice":
            activate_warranty(row.reference_name)




