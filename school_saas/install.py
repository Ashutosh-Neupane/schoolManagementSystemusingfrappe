import frappe

def after_install():
	"""Run after app installation"""
	create_custom_roles()
	create_default_settings()
	print("School SaaS app installed successfully!")

def create_custom_roles():
	"""Create custom roles for the app"""
	roles = [
		{
			"role_name": "School Admin",
			"desk_access": 1
		},
		{
			"role_name": "Teacher",
			"desk_access": 1
		},
		{
			"role_name": "Accountant",
			"desk_access": 1
		},
		{
			"role_name": "Librarian",
			"desk_access": 1
		},
		{
			"role_name": "Parent",
			"desk_access": 0
		},
		{
			"role_name": "Student",
			"desk_access": 0
		}
	]
	
	for role_data in roles:
		if not frappe.db.exists("Role", role_data["role_name"]):
			role = frappe.get_doc({
				"doctype": "Role",
				"role_name": role_data["role_name"],
				"desk_access": role_data["desk_access"]
			})
			role.insert(ignore_permissions=True)
	
	frappe.db.commit()

def create_default_settings():
	"""Create default settings"""
	# This can be expanded to create default configurations
	pass
