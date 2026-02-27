import frappe
from frappe.model.document import Document

class FeeStructure(Document):
	def validate(self):
		self.calculate_total()
	
	def calculate_total(self):
		total = 0
		for component in self.fee_components:
			total += component.amount or 0
		self.total_amount = total
