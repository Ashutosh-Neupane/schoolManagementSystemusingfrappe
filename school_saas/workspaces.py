import frappe

def get_workspace_for_role(role):
	"""Return workspace configuration based on role"""
	
	workspaces = {
		"Parent": get_parent_workspace(),
		"Teacher": get_teacher_workspace(),
		"School Admin": get_school_admin_workspace(),
		"Accountant": get_accountant_workspace(),
		"Librarian": get_librarian_workspace(),
		"Student": get_student_workspace()
	}
	
	return workspaces.get(role)

def get_parent_workspace():
	return {
		"name": "Parent Portal",
		"links": [
			{"type": "Card", "label": "My Children", "link_to": "Student", "link_type": "DocType"},
			{"type": "Card", "label": "Attendance", "link_to": "Attendance Register", "link_type": "DocType"},
			{"type": "Card", "label": "Results", "link_to": "Result Sheet", "link_type": "DocType"},
			{"type": "Card", "label": "Homework", "link_to": "Homework", "link_type": "DocType"},
			{"type": "Card", "label": "Fee Invoices", "link_to": "Fee Invoice", "link_type": "DocType"},
		]
	}

def get_teacher_workspace():
	return {
		"name": "Teacher Workspace",
		"links": [
			{"type": "Card", "label": "My Classes", "link_to": "Class", "link_type": "DocType"},
			{"type": "Card", "label": "Mark Attendance", "link_to": "Attendance Register", "link_type": "DocType"},
			{"type": "Card", "label": "Assign Homework", "link_to": "Homework", "link_type": "DocType"},
			{"type": "Card", "label": "Enter Marks", "link_to": "Result Sheet", "link_type": "DocType"},
			{"type": "Card", "label": "Students", "link_to": "Student", "link_type": "DocType"},
		]
	}

def get_school_admin_workspace():
	return {
		"name": "School Admin",
		"links": [
			{"type": "Card", "label": "Dashboard", "link_to": "/app/school-dashboard", "link_type": "Page"},
			{"type": "Card", "label": "Students", "link_to": "Student", "link_type": "DocType"},
			{"type": "Card", "label": "Enrollments", "link_to": "Student Enrollment", "link_type": "DocType"},
			{"type": "Card", "label": "Classes", "link_to": "Class", "link_type": "DocType"},
			{"type": "Card", "label": "Fee Management", "link_to": "Fee Invoice", "link_type": "DocType"},
			{"type": "Card", "label": "Attendance", "link_to": "Attendance Register", "link_type": "DocType"},
			{"type": "Card", "label": "Results", "link_to": "Result Sheet", "link_type": "DocType"},
		]
	}

def get_accountant_workspace():
	return {
		"name": "Accountant Workspace",
		"links": [
			{"type": "Card", "label": "Fee Invoices", "link_to": "Fee Invoice", "link_type": "DocType"},
			{"type": "Card", "label": "Fee Structure", "link_to": "Fee Structure", "link_type": "DocType"},
			{"type": "Card", "label": "Payment Reports", "link_to": "/app/query-report/Fee Collection Report", "link_type": "Report"},
		]
	}

def get_librarian_workspace():
	return {
		"name": "Library",
		"links": [
			{"type": "Card", "label": "Books", "link_to": "Book", "link_type": "DocType"},
			{"type": "Card", "label": "Issue Book", "link_to": "Book Issue", "link_type": "DocType"},
			{"type": "Card", "label": "Book Categories", "link_to": "Book Category", "link_type": "DocType"},
		]
	}

def get_student_workspace():
	return {
		"name": "Student Portal",
		"links": [
			{"type": "Card", "label": "My Profile", "link_to": "Student", "link_type": "DocType"},
			{"type": "Card", "label": "My Attendance", "link_to": "Attendance Register", "link_type": "DocType"},
			{"type": "Card", "label": "My Results", "link_to": "Result Sheet", "link_type": "DocType"},
			{"type": "Card", "label": "Homework", "link_to": "Homework", "link_type": "DocType"},
			{"type": "Card", "label": "Library Books", "link_to": "Book Issue", "link_type": "DocType"},
		]
	}
