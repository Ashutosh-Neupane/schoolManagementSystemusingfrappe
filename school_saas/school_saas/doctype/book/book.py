import frappe
from frappe.model.document import Document

class Book(Document):
	def before_save(self):
		if not self.available_copies:
			self.available_copies = self.total_copies
