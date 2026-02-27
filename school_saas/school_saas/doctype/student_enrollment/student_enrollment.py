import frappe
from frappe.model.document import Document
from frappe import _

class StudentEnrollment(Document):
	def validate(self):
		self.auto_assign_roll_number()
	
	def auto_assign_roll_number(self):
		if not self.roll_number:
			# Get the last roll number for this class and section
			last_roll = frappe.db.sql("""
				SELECT MAX(CAST(roll_number AS UNSIGNED)) as max_roll
				FROM `tabStudent Enrollment`
				WHERE class = %s 
				AND section = %s 
				AND academic_year = %s
				AND name != %s
			""", (self.class_name, self.section, self.academic_year, self.name), as_dict=1)
			
			next_roll = 1
			if last_roll and last_roll[0].max_roll:
				next_roll = int(last_roll[0].max_roll) + 1
			
			self.roll_number = str(next_roll)
	
	def after_insert(self):
		# Ensure parent user exists for the student
		student = frappe.get_doc("Student", self.student)
		if not student.parent_user and student.parent_email:
			student.create_parent_user()

def create_parent_user(doc, method):
	"""Hook function called after insert"""
	student = frappe.get_doc("Student", doc.student)
	if not student.parent_user and student.parent_email:
		student.create_parent_user()

def auto_assign_roll_number(doc, method):
	"""Hook function called on validate"""
	doc.auto_assign_roll_number()

def get_permission_query_conditions(user):
	if not user:
		user = frappe.session.user
	
	if "Parent" in frappe.get_roles(user):
		# Parent can only see enrollments of their children
		return f"""(`tabStudent Enrollment`.`student` IN (
			SELECT name FROM `tabStudent` WHERE parent_user = {frappe.db.escape(user)}
		))"""
	
	return None
