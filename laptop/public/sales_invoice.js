
frappe.ui.form.on('Sales Invoice',{
    refresh(frm){
        if (frm.doc.docstatus == 1 && !frm.doc.custom_is_warranty_extension && frm.doc.outstanding_amount <= 0){
            frm.add_custom_button("Extend Warranty", function(){
                let d = new frappe.ui.Dialog({
                    title : "Warranty Extension",
                    fields : [
                        {
                            label : "Serial No",
                            fieldname : "serial_no",
                            fieldtype : "Link",
                            options : "Serial No",
                            reqd : 1

                        },

                        {
                            label : "Extended Date",
                            fieldname : "extended_date",
                            fieldtype : "Select",
                            options : "6 Months\n1 Year\n2 Years",
                            reqd : 1
                        }

                    ],
                    freeze : true,
                    freeze_message : "Warranty extension is done ...",
                    primary_action_label : "Create Invoice",
                    primary_action(values){
                        frappe.call({
                            method : "laptop.techzone_app.api.warranty_extend",
                            args : {
                                invoice : frm.doc.name,
                                serial_no : values.serial_no,
                                extended_date : values.extended_date
                            },
                            callback(r){
                                if(r.message){
                                    d.hide();

                                    frappe.set_route(
                                        "Form",
                                        "Sales Invoice",
                                        r.message
                                    )
                                }
                            }
                        })
                    }
                })
                d.show(); 
            })
        }
    }
})