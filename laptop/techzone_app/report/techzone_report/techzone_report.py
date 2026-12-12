
import frappe
from frappe import _


def execute(filters: dict | None = None):
	columns = get_columns()
	data = get_data()

	return columns, data


def get_columns() -> list[dict]:
	
	return [
			{
				"fieldname": "customer",
				"label": _("Customer"),
				"fieldtype": "Link",
				"options": "Customer",
				"width": 180,
			},
			{
				"fieldname": "item_code",
				"label": _("Item Code"),
				"fieldtype": "Link",
				"options": "Item",
				"width": 150,
			},
			{
				"fieldname": "qty",
				"label": _("Quantity"),
				"fieldtype": "Float",
				"width": 150,
			},
			{
				"fieldname": "rate",
				"label": _("Rate"),
				"fieldtype": "Currency",
				"width": 150,
			},
			{
				"fieldname": "amount",
				"label": _("Amount"),
				"fieldtype": "Currency",
				"width": 150,
			},
		]

def get_data() -> list[dict]:
	return frappe.db.sql(
		"""SELECT si.customer, sii.item_code, sii.qty, sii.rate, sii.amount FROM `tabSales Invoice` si
		INNER JOIN `tabSales Invoice Item` sii ON sii.parent = si.name WHERE si.docstatus = 1
		ORDER BY si.posting_date DESC""",
		as_dict=True,
	)

