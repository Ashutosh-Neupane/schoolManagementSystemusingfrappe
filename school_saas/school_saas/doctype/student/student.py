import frappe
from frappe.model.document import Document
from frappe import _

class Student(Document):
	def autoname(self):
		if not self.student_id:
			self.student_id = self.name
	
	def before_save(self):
		self.full_name = f"{self.first_name} {self.middle_name or ''} {self.last_name}".strip()
	
	def after_insert(self):
		# Create parent user if not exists
		if self.parent_email and not self.parent_user:
			self.create_parent_user()
	
	def create_parent_user(self):
		if frappe.db.exists("User", self.parent_email):
			parent_user = self.parent_email
		else:
			# Create new user
			user = frappe.get_doc({
				"doctype": "User",
				"email": self.parent_email,
				"first_name": self.parent_name,
				"send_welcome_email": 1,
				"user_type": "Website User"
			})
			user.insert(ignore_permissions=True)
			parent_user = user.name
			
			# Add Parent role
			user.add_roles("Parent")
		
		# Update student with parent user
		self.db_set("parent_user", parent_user, update_modified=False)
		
		# Create User Permission
		if not frappe.db.exists("User Permission", {
			"user": parent_user,
			"allow": "Student",
			"for_value": self.name
		}):
			frappe.get_doc({
				"doctype": "User Permission",
				"user": parent_user,
				"allow": "Student",
				"for_value": self.name,
				"apply_to_all_doctypes": 1
			}).insert(ignore_permissions=True)

def get_permission_query_conditions(user):
	if not user:
		user = frappe.session.user
	
	if "Parent" in frappe.get_roles(user):
		# Parent can only see their own children
		return f"""(`tabStudent`.`parent_user` = {frappe.db.escape(user)})"""
	
	return None
