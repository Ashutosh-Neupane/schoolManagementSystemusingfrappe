import frappe
from frappe import _

@frappe.whitelist(allow_guest=True)
def signup_trial(school_name, admin_email, phone, address):
	"""Public API for trial signup"""
	try:
		from school_saas.school_saas.doctype.school_subscription.school_subscription import create_trial_subscription
		result = create_trial_subscription(school_name, admin_email, phone, address)
		return result
	except Exception as e:
		frappe.log_error(frappe.get_traceback(), "Trial Signup Error")
		return {"success": False, "message": str(e)}

@frappe.whitelist()
def get_parent_dashboard():
	"""Get dashboard data for parent"""
	user = frappe.session.user
	
	# Get children
	students = frappe.get_all("Student",
		filters={"parent_user": user},
		fields=["name", "full_name", "student_id"]
	)
	
	dashboard_data = []
	
	for student in students:
		# Get attendance percentage
		total_attendance = frappe.db.count("Attendance Record", {"student": student.name})
		present_count = frappe.db.count("Attendance Record", {
			"student": student.name,
			"status": "Present"
		})
		attendance_percentage = (present_count / total_attendance * 100) if total_attendance > 0 else 0
		
		# Get pending fees
		pending_fees = frappe.db.get_value("Fee Invoice",
			filters={
				"student": student.name,
				"payment_status": ["in", ["Unpaid", "Partially Paid"]]
			},
			fieldname="sum(outstanding_amount)"
		) or 0
		
		# Get recent homework
		homework = frappe.get_all("Homework",
			filters={
				"class": ["in", frappe.get_all("Student Enrollment",
					filters={"student": student.name, "status": "Enrolled"},
					pluck="class"
				)],
				"status": "Active"
			},
			fields=["title", "subject", "due_date"],
			limit=5
		)
		
		dashboard_data.append({
			"student": student,
			"attendance_percentage": round(attendance_percentage, 2),
			"pending_fees": pending_fees,
			"homework": homework
		})
	
	return dashboard_data

@frappe.whitelist()
def get_student_attendance(student):
	"""Get attendance records for a student"""
	if not has_permission_for_student(student):
		frappe.throw(_("Not permitted"), frappe.PermissionError)
	
	attendance = frappe.db.sql("""
		SELECT 
			ar.date,
			ar.subject,
			atr.status,
			atr.remarks
		FROM `tabAttendance Record` atr
		INNER JOIN `tabAttendance Register` ar ON atr.parent = ar.name
		WHERE atr.student = %s
		ORDER BY ar.date DESC
		LIMIT 30
	""", student, as_dict=1)
	
	return attendance

@frappe.whitelist()
def get_student_results(student):
	"""Get result sheets for a student"""
	if not has_permission_for_student(student):
		frappe.throw(_("Not permitted"), frappe.PermissionError)
	
	results = frappe.get_all("Result Sheet",
		filters={"student": student, "published": 1},
		fields=["name", "exam_schedule", "percentage", "grade", "result", "published_date"],
		order_by="published_date desc"
	)
	
	return results

@frappe.whitelist()
def get_student_homework(student):
	"""Get homework for a student"""
	if not has_permission_for_student(student):
		frappe.throw(_("Not permitted"), frappe.PermissionError)
	
	# Get student's classes
	classes = frappe.get_all("Student Enrollment",
		filters={"student": student, "status": "Enrolled"},
		pluck="class"
	)
	
	homework = frappe.get_all("Homework",
		filters={
			"class": ["in", classes],
			"status": "Active"
		},
		fields=["name", "title", "subject", "description", "assigned_date", "due_date"],
		order_by="due_date asc"
	)
	
	return homework

@frappe.whitelist()
def get_fee_invoices(student):
	"""Get fee invoices for a student"""
	if not has_permission_for_student(student):
		frappe.throw(_("Not permitted"), frappe.PermissionError)
	
	invoices = frappe.get_all("Fee Invoice",
		filters={"student": student},
		fields=["name", "net_amount", "paid_amount", "outstanding_amount", 
		        "payment_status", "due_date"],
		order_by="due_date desc"
	)
	
	return invoices

@frappe.whitelist()
def initiate_fee_payment(invoice, gateway):
	"""Initiate fee payment"""
	from school_saas.school_saas.doctype.fee_invoice.fee_invoice import initiate_payment
	return initiate_payment(invoice, gateway)

def has_permission_for_student(student):
	"""Check if current user has permission for student"""
	user = frappe.session.user
	
	if "System Manager" in frappe.get_roles(user):
		return True
	
	if "Parent" in frappe.get_roles(user):
		parent_user = frappe.db.get_value("Student", student, "parent_user")
		return parent_user == user
	
	return False

@frappe.whitelist()
def get_teacher_dashboard():
	"""Get dashboard data for teacher"""
	user = frappe.session.user
	
	# Get today's classes
	from frappe.utils import today
	
	classes = frappe.get_all("Class",
		filters={"class_teacher": user},
		fields=["name", "class_name", "program"]
	)
	
	# Get pending attendance
	pending_attendance = frappe.db.count("Class", {
		"class_teacher": user,
		"name": ["not in", frappe.get_all("Attendance Register",
			filters={"date": today(), "teacher": user},
			pluck="class"
		)]
	})
	
	# Get homework to review
	homework_count = frappe.db.count("Homework", {
		"assigned_by": user,
		"status": "Active"
	})
	
	return {
		"classes": classes,
		"pending_attendance": pending_attendance,
		"homework_count": homework_count
	}

@frappe.whitelist()
def get_school_admin_dashboard():
	"""Get dashboard data for school admin"""
	from frappe.utils import today, add_days
	
	# Total students
	total_students = frappe.db.count("Student", {"status": "Active"})
	
	# Fee collection this month
	from frappe.utils import get_first_day, get_last_day
	first_day = get_first_day(today())
	last_day = get_last_day(today())
	
	fee_collected = frappe.db.get_value("Fee Invoice",
		filters={
			"payment_date": ["between", [first_day, last_day]],
			"payment_status": "Paid"
		},
		fieldname="sum(paid_amount)"
	) or 0
	
	# Pending payments
	pending_payments = frappe.db.get_value("Fee Invoice",
		filters={"payment_status": ["in", ["Unpaid", "Partially Paid"]]},
		fieldname="sum(outstanding_amount)"
	) or 0
	
	# Today's attendance
	today_attendance = frappe.db.count("Attendance Register", {"date": today()})
	
	return {
		"total_students": total_students,
		"fee_collected": fee_collected,
		"pending_payments": pending_payments,
		"today_attendance": today_attendance
	}
