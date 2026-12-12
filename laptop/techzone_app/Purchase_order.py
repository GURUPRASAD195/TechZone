import frappe
from frappe.utils import flt

def purchase_variation(doc, method = None):
    settings = frappe.get_single("TechZone settings")
    
    if not settings.enable_price_control:
        return
    
    variation =  settings.price_variation_limit
    approval = False
    for row in doc.items:
        
        last_pr = row.last_purchase_rate
        curr_pr = row.rate
        
        if last_pr <= 0:
            row.custom_price_variation_ = 0
            row.custom_price_alert = "Normal"
            continue
            
        threshold = flt(((curr_pr-last_pr)/last_pr)*100)
        
        row.custom_price_variation_ = threshold
        
        if threshold < variation and row.rate > last_pr:
            row.custom_price_alert = "Normal"
            
        elif threshold > variation:
            row.custom_price_alert = "Price Increased"
            approval = True
            
        else:
            row.custom_price_alert = "Price Decreased"
            
    doc.custom_requires_manager_approval = int(approval)