import frappe
from frappe.model.document import Document
from frappe.utils import now

class ResultSheet(Document):
	def validate(self):
		self.calculate_totals()
		self.calculate_grade()
	
	def calculate_totals(self):
		total = 0
		obtained = 0
		
		for mark in self.subject_marks:
			total += mark.max_marks or 0
			obtained += mark.obtained_marks or 0
		
		self.total_marks = total
		self.obtained_marks = obtained
		
		if total > 0:
			self.percentage = (obtained / total) * 100
		else:
			self.percentage = 0
	
	def calculate_grade(self):
		percentage = self.percentage or 0
		
		if percentage >= 90:
			self.grade = "A+"
		elif percentage >= 80:
			self.grade = "A"
		elif percentage >= 70:
			self.grade = "B+"
		elif percentage >= 60:
			self.grade = "B"
		elif percentage >= 50:
			self.grade = "C+"
		elif percentage >= 40:
			self.grade = "C"
		elif percentage >= 32:
			self.grade = "D"
		else:
			self.grade = "F"
		
		# Determine pass/fail
		self.result = "Pass" if percentage >= 32 else "Fail"
	
	def on_update(self):
		if self.published and not self.published_date:
			self.db_set("published_date", now())
			self.notify_parent()
	
	def notify_parent(self):
		student = frappe.get_doc("Student", self.student)
		if student.parent_user:
			frappe.get_doc({
				"doctype": "Notification Log",
				"subject": f"Result Published - {self.exam_schedule}",
				"email_content": f"Result has been published for {student.full_name}<br>Percentage: {self.percentage:.2f}%<br>Grade: {self.grade}",
				"for_user": student.parent_user,
				"document_type": "Result Sheet",
				"document_name": self.name,
				"type": "Alert"
			}).insert(ignore_permissions=True)

def get_permission_query_conditions(user):
	if not user:
		user = frappe.session.user
	
	if "Parent" in frappe.get_roles(user):
		return f"""(`tabResult Sheet`.`student` IN (
			SELECT name FROM `tabStudent` WHERE parent_user = {frappe.db.escape(user)}
		) AND `tabResult Sheet`.`published` = 1)"""
	
	return None
