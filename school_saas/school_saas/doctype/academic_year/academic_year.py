import frappe
from frappe.model.document import Document

class AcademicYear(Document):
	def validate(self):
		if self.start_date >= self.end_date:
			frappe.throw("End Date must be after Start Date")
		
		if self.is_active:
			# Deactivate other active years
			frappe.db.sql("""
				UPDATE `tabAcademic Year` 
				SET is_active = 0 
				WHERE name != %s AND is_active = 1
			""", self.name)
