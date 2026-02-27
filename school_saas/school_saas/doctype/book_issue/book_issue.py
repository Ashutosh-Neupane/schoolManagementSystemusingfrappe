import frappe
from frappe.model.document import Document
from frappe.utils import getdate, today

class BookIssue(Document):
	def validate(self):
		self.check_book_availability()
		self.calculate_fine()
	
	def check_book_availability(self):
		if self.is_new():
			book = frappe.get_doc("Book", self.book)
			if book.available_copies <= 0:
				frappe.throw(f"Book '{book.book_name}' is not available")
	
	def after_insert(self):
		# Decrease available copies
		book = frappe.get_doc("Book", self.book)
		book.available_copies -= 1
		book.save(ignore_permissions=True)
	
	def on_update(self):
		if self.status == "Returned" and self.return_date:
			# Increase available copies
			book = frappe.get_doc("Book", self.book)
			book.available_copies += 1
			book.save(ignore_permissions=True)
	
	def calculate_fine(self):
		if self.status in ["Returned", "Overdue"]:
			return_date = getdate(self.return_date) if self.return_date else getdate(today())
			due_date = getdate(self.due_date)
			
			if return_date > due_date:
				self.days_overdue = (return_date - due_date).days
				# NPR 5 per day fine
				self.fine_amount = self.days_overdue * 5
			else:
				self.days_overdue = 0
				self.fine_amount = 0

def calculate_late_fines():
	"""Scheduled task to calculate fines for overdue books"""
	overdue_issues = frappe.get_all("Book Issue",
		filters={
			"status": "Issued",
			"due_date": ["<", today()]
		},
		fields=["name"]
	)
	
	for issue in overdue_issues:
		doc = frappe.get_doc("Book Issue", issue.name)
		doc.status = "Overdue"
		doc.calculate_fine()
		doc.save(ignore_permissions=True)
		
		# Block student if fine exceeds NPR 100
		if doc.fine_amount > 100:
			block_student_library_access(doc.student)

def block_student_library_access(student):
	"""Block student from issuing new books"""
	# This would set a flag or create a restriction record
	frappe.log_error(
		f"Student {student} blocked from library due to unpaid fines",
		"Library Access Blocked"
	)
