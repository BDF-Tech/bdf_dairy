import frappe

# These were made mandatory with Property Setters. They are needed only for an Own Collection
# inward, so the doctype now makes them mandatory with mandatory_depends_on instead.
OWN_COLLECTION_ONLY = (
	"milk_received_from_dcs",
	"tanker_warehouse",
	"excess_warehouse",
	"loss_warehouse",
	"si_dcs",
	"sales_item",
)


def execute():
	for fieldname in OWN_COLLECTION_ONLY:
		frappe.db.delete(
			"Property Setter",
			{"doc_type": "Tanker Inward", "field_name": fieldname, "property": "reqd"},
		)

	frappe.db.sql(
		"""UPDATE `tabTanker Inward` SET inward_type = 'Own Collection'
		WHERE IFNULL(inward_type, '') = ''"""
	)
	frappe.clear_cache(doctype="Tanker Inward")
