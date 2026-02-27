import frappe
from frappe.model.document import Document

class Homework(Document):
	def after_insert(self):
		# Send notification to parents
		self.notify_parents()
	
	def notify_parents(self):
		# Get all students in the class
		enrollments = frappe.get_all("Student Enrollment", 
			filters={
				"class": self.class_name,
				"section": self.section,
				"status": "Enrolled"
			},
			fields=["student"]
		)
		
		for enrollment in enrollments:
			student = frappe.get_doc("Student", enrollment.student)
			if student.parent_user:
				frappe.get_doc({
					"doctype": "Notification Log",
					"subject": f"New Homework: {self.title}",
					"email_content": f"Subject: {self.subject}<br>Due Date: {self.due_date}<br>{self.description}",
					"for_user": student.parent_user,
					"document_type": "Homework",
					"document_name": self.name,
					"type": "Alert"
				}).insert(ignore_permissions=True)

def get_permission_query_conditions(user):
	if not user:
		user = frappe.session.user
	
	if "Parent" in frappe.get_roles(user):
		# Parent can see homework for their children's classes
		return f"""(`tabHomework`.`class` IN (
			SELECT DISTINCT class FROM `tabStudent Enrollment` 
			WHERE student IN (
				SELECT name FROM `tabStudent` WHERE parent_user = {frappe.db.escape(user)}
			)
		))"""
	
	return None
