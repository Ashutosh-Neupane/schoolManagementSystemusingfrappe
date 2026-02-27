import frappe
from frappe.utils import today, add_days, add_months

def create_seed_data():
	"""Create sample data for testing"""
	
	print("Creating seed data...")
	
	# Create roles
	create_roles()
	
	# Create academic year
	academic_year = create_academic_year()
	
	# Create programs
	programs = create_programs()
	
	# Create subjects
	subjects = create_subjects()
	
	# Create classes
	classes = create_classes(programs[0], academic_year)
	
	# Create students
	students = create_students()
	
	# Create enrollments
	create_enrollments(students, classes[0], academic_year)
	
	# Create fee structure
	fee_structure = create_fee_structure(programs[0], classes[0], academic_year)
	
	# Create fee invoices
	create_fee_invoices(students, fee_structure, academic_year)
	
	# Create books
	books = create_books()
	
	# Create book issues
	create_book_issues(students, books)
	
	# Create homework
	create_homework(classes[0], subjects[0])
	
	# Create attendance
	create_attendance(classes[0], students)
	
	print("Seed data created successfully!")

def create_roles():
	"""Create custom roles"""
	roles = ["School Admin", "Teacher", "Accountant", "Librarian", "Parent", "Student"]
	
	for role in roles:
		if not frappe.db.exists("Role", role):
			frappe.get_doc({
				"doctype": "Role",
				"role_name": role
			}).insert(ignore_permissions=True)
	
	frappe.db.commit()

def create_academic_year():
	"""Create academic year"""
	year_name = "2024-2025"
	
	if frappe.db.exists("Academic Year", year_name):
		return year_name
	
	doc = frappe.get_doc({
		"doctype": "Academic Year",
		"year_name": year_name,
		"start_date": "2024-04-01",
		"end_date": "2025-03-31",
		"is_active": 1
	})
	doc.insert(ignore_permissions=True)
	frappe.db.commit()
	
	return year_name

def create_programs():
	"""Create programs"""
	programs = [
		{"program_name": "Primary Education", "program_code": "PRI"},
		{"program_name": "Secondary Education", "program_code": "SEC"},
		{"program_name": "Higher Secondary", "program_code": "HS"}
	]
	
	created_programs = []
	
	for program in programs:
		if not frappe.db.exists("Program", program["program_code"]):
			doc = frappe.get_doc({
				"doctype": "Program",
				"program_name": program["program_name"],
				"program_code": program["program_code"],
				"description": f"{program['program_name']} program"
			})
			doc.insert(ignore_permissions=True)
			created_programs.append(program["program_code"])
		else:
			created_programs.append(program["program_code"])
	
	frappe.db.commit()
	return created_programs

def create_subjects():
	"""Create subjects"""
	subjects = [
		{"subject_name": "Mathematics", "subject_code": "MATH"},
		{"subject_name": "English", "subject_code": "ENG"},
		{"subject_name": "Science", "subject_code": "SCI"},
		{"subject_name": "Social Studies", "subject_code": "SS"},
		{"subject_name": "Nepali", "subject_code": "NEP"}
	]
	
	created_subjects = []
	
	for subject in subjects:
		if not frappe.db.exists("Subject", subject["subject_code"]):
			doc = frappe.get_doc({
				"doctype": "Subject",
				"subject_name": subject["subject_name"],
				"subject_code": subject["subject_code"]
			})
			doc.insert(ignore_permissions=True)
			created_subjects.append(subject["subject_code"])
		else:
			created_subjects.append(subject["subject_code"])
	
	frappe.db.commit()
	return created_subjects

def create_classes(program, academic_year):
	"""Create classes"""
	classes_data = [
		{"class_name": "Class 1", "room_number": "101"},
		{"class_name": "Class 2", "room_number": "102"},
		{"class_name": "Class 3", "room_number": "103"}
	]
	
	created_classes = []
	
	for class_data in classes_data:
		class_name = f"{class_data['class_name']} - {academic_year}"
		
		if not frappe.db.exists("Class", {"class_name": class_name}):
			doc = frappe.get_doc({
				"doctype": "Class",
				"class_name": class_name,
				"program": program,
				"academic_year": academic_year,
				"room_number": class_data["room_number"]
			})
			doc.insert(ignore_permissions=True)
			created_classes.append(doc.name)
		else:
			created_classes.append(frappe.db.get_value("Class", {"class_name": class_name}, "name"))
	
	frappe.db.commit()
	return created_classes

def create_students():
	"""Create sample students"""
	students_data = [
		{
			"first_name": "Ram",
			"last_name": "Sharma",
			"date_of_birth": "2015-05-15",
			"gender": "Male",
			"parent_name": "Krishna Sharma",
			"parent_email": "krishna.sharma@example.com",
			"parent_phone": "9841234567"
		},
		{
			"first_name": "Sita",
			"last_name": "Thapa",
			"date_of_birth": "2015-08-20",
			"gender": "Female",
			"parent_name": "Hari Thapa",
			"parent_email": "hari.thapa@example.com",
			"parent_phone": "9841234568"
		},
		{
			"first_name": "Gita",
			"last_name": "Poudel",
			"date_of_birth": "2015-03-10",
			"gender": "Female",
			"parent_name": "Shyam Poudel",
			"parent_email": "shyam.poudel@example.com",
			"parent_phone": "9841234569"
		}
	]
	
	created_students = []
	
	for student_data in students_data:
		if not frappe.db.exists("Student", {"parent_email": student_data["parent_email"]}):
			doc = frappe.get_doc({
				"doctype": "Student",
				"first_name": student_data["first_name"],
				"last_name": student_data["last_name"],
				"date_of_birth": student_data["date_of_birth"],
				"gender": student_data["gender"],
				"parent_name": student_data["parent_name"],
				"parent_email": student_data["parent_email"],
				"parent_phone": student_data["parent_phone"],
				"admission_date": today(),
				"status": "Active"
			})
			doc.insert(ignore_permissions=True)
			created_students.append(doc.name)
		else:
			created_students.append(frappe.db.get_value("Student", {"parent_email": student_data["parent_email"]}, "name"))
	
	frappe.db.commit()
	return created_students

def create_enrollments(students, class_name, academic_year):
	"""Create student enrollments"""
	for student in students:
		if not frappe.db.exists("Student Enrollment", {"student": student, "academic_year": academic_year}):
			doc = frappe.get_doc({
				"doctype": "Student Enrollment",
				"student": student,
				"academic_year": academic_year,
				"program": frappe.db.get_value("Class", class_name, "program"),
				"class": class_name,
				"section": "A",
				"enrollment_date": today(),
				"status": "Enrolled"
			})
			doc.insert(ignore_permissions=True)
	
	frappe.db.commit()

def create_fee_structure(program, class_name, academic_year):
	"""Create fee structure"""
	fee_structure_name = f"Fee Structure - {class_name}"
	
	if frappe.db.exists("Fee Structure", {"fee_structure_name": fee_structure_name}):
		return fee_structure_name
	
	doc = frappe.get_doc({
		"doctype": "Fee Structure",
		"fee_structure_name": fee_structure_name,
		"program": program,
		"class": class_name,
		"academic_year": academic_year,
		"is_active": 1
	})
	doc.insert(ignore_permissions=True)
	frappe.db.commit()
	
	return doc.name

def create_fee_invoices(students, fee_structure, academic_year):
	"""Create fee invoices"""
	for student in students:
		if not frappe.db.exists("Fee Invoice", {"student": student, "academic_year": academic_year}):
			doc = frappe.get_doc({
				"doctype": "Fee Invoice",
				"student": student,
				"academic_year": academic_year,
				"fee_structure": fee_structure,
				"due_date": add_days(today(), 30),
				"payment_status": "Unpaid"
			})
			doc.insert(ignore_permissions=True)
	
	frappe.db.commit()

def create_books():
	"""Create sample books"""
	books_data = [
		{"book_name": "Mathematics Grade 1", "isbn": "978-1234567890", "author": "John Doe", "total_copies": 10},
		{"book_name": "English Grammar", "isbn": "978-1234567891", "author": "Jane Smith", "total_copies": 15},
		{"book_name": "Science Basics", "isbn": "978-1234567892", "author": "Bob Johnson", "total_copies": 12}
	]
	
	created_books = []
	
	for book_data in books_data:
		if not frappe.db.exists("Book", {"isbn": book_data["isbn"]}):
			doc = frappe.get_doc({
				"doctype": "Book",
				"book_name": book_data["book_name"],
				"isbn": book_data["isbn"],
				"author": book_data["author"],
				"total_copies": book_data["total_copies"],
				"available_copies": book_data["total_copies"]
			})
			doc.insert(ignore_permissions=True)
			created_books.append(doc.name)
		else:
			created_books.append(frappe.db.get_value("Book", {"isbn": book_data["isbn"]}, "name"))
	
	frappe.db.commit()
	return created_books

def create_book_issues(students, books):
	"""Create book issues"""
	if len(students) > 0 and len(books) > 0:
		student = students[0]
		book = books[0]
		
		if not frappe.db.exists("Book Issue", {"student": student, "book": book, "status": "Issued"}):
			doc = frappe.get_doc({
				"doctype": "Book Issue",
				"student": student,
				"book": book,
				"issue_date": today(),
				"due_date": add_days(today(), 14),
				"status": "Issued"
			})
			doc.insert(ignore_permissions=True)
	
	frappe.db.commit()

def create_homework(class_name, subject):
	"""Create sample homework"""
	doc = frappe.get_doc({
		"doctype": "Homework",
		"title": "Complete Chapter 1 Exercises",
		"class": class_name,
		"section": "A",
		"subject": subject,
		"assigned_date": today(),
		"due_date": add_days(today(), 7),
		"description": "<p>Complete all exercises from Chapter 1</p>",
		"status": "Active"
	})
	doc.insert(ignore_permissions=True)
	frappe.db.commit()

def create_attendance(class_name, students):
	"""Create sample attendance"""
	doc = frappe.get_doc({
		"doctype": "Attendance Register",
		"class": class_name,
		"section": "A",
		"date": today()
	})
	doc.insert(ignore_permissions=True)
	frappe.db.commit()

if __name__ == "__main__":
	create_seed_data()
