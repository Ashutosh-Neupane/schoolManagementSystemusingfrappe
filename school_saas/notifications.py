import frappe
from frappe import _
from frappe.utils import now_datetime

def send_notification(user, subject, message, notification_type="Alert", document_type=None, document_name=None):
	"""Send notification to user"""
	
	# Create Notification Log
	notification = frappe.get_doc({
		"doctype": "Notification Log",
		"subject": subject,
		"email_content": message,
		"for_user": user,
		"type": notification_type,
		"document_type": document_type,
		"document_name": document_name
	})
	notification.insert(ignore_permissions=True)
	
	# Send email
	send_email_notification(user, subject, message)
	
	# Send SMS if configured
	if should_send_sms(notification_type):
		send_sms_notification(user, message)

def send_email_notification(user, subject, message):
	"""Send email notification"""
	try:
		frappe.sendmail(
			recipients=[user],
			subject=subject,
			message=message,
			delayed=False
		)
	except Exception as e:
		frappe.log_error(f"Email notification failed: {str(e)}", "Email Notification Error")

def send_sms_notification(user, message):
	"""Send SMS notification - Pluggable for Nepal SMS providers"""
	# Get user's phone number
	phone = frappe.db.get_value("User", user, "mobile_no")
	
	if not phone:
		return
	
	# SMS Gateway configuration
	sms_settings = frappe.get_single("SMS Settings")
	
	if not sms_settings.enabled:
		return
	
	try:
		# Integrate with Nepal SMS providers
		# Example: Sparrow SMS, Aakash SMS, etc.
		send_sms_via_gateway(phone, message, sms_settings)
	except Exception as e:
		frappe.log_error(f"SMS notification failed: {str(e)}", "SMS Notification Error")

def send_sms_via_gateway(phone, message, settings):
	"""Send SMS via configured gateway"""
	# This is a placeholder for actual SMS gateway integration
	# Each SMS provider in Nepal has different APIs
	
	import requests
	
	if settings.provider == "Sparrow SMS":
		# Sparrow SMS API
		url = "http://api.sparrowsms.com/v2/sms/"
		payload = {
			"token": settings.api_token,
			"from": settings.sender_id,
			"to": phone,
			"text": message
		}
		response = requests.post(url, data=payload)
		
	elif settings.provider == "Aakash SMS":
		# Aakash SMS API
		pass
	
	frappe.log_error(f"SMS sent to {phone}", "SMS Notification")

def should_send_sms(notification_type):
	"""Determine if SMS should be sent based on notification type"""
	sms_types = ["Alert", "Critical", "Payment"]
	return notification_type in sms_types

def send_bulk_notification(users, subject, message, notification_type="Alert"):
	"""Send notification to multiple users"""
	for user in users:
		send_notification(user, subject, message, notification_type)

def send_class_notification(class_name, section, subject, message):
	"""Send notification to all students in a class"""
	enrollments = frappe.get_all("Student Enrollment",
		filters={
			"class": class_name,
			"section": section,
			"status": "Enrolled"
		},
		fields=["student"]
	)
	
	for enrollment in enrollments:
		student = frappe.get_doc("Student", enrollment.student)
		if student.parent_user:
			send_notification(student.parent_user, subject, message)

def send_fee_reminder():
	"""Send fee reminder to parents with pending payments"""
	from frappe.utils import today, add_days
	
	# Get invoices due in next 7 days
	due_date = add_days(today(), 7)
	
	invoices = frappe.get_all("Fee Invoice",
		filters={
			"payment_status": ["in", ["Unpaid", "Partially Paid"]],
			"due_date": ["<=", due_date]
		},
		fields=["name", "student", "parent_user", "net_amount", "outstanding_amount", "due_date"]
	)
	
	for invoice in invoices:
		if invoice.parent_user:
			message = f"""
				<h3>Fee Payment Reminder</h3>
				<p>Invoice: {invoice.name}</p>
				<p>Amount Due: NPR {invoice.outstanding_amount}</p>
				<p>Due Date: {invoice.due_date}</p>
				<p><a href="/app/fee-invoice/{invoice.name}">Pay Now</a></p>
			"""
			send_notification(
				invoice.parent_user,
				f"Fee Payment Reminder - Due {invoice.due_date}",
				message,
				"Alert"
			)

def send_homework_notification(homework):
	"""Send homework notification to parents"""
	send_class_notification(
		homework.class_name,
		homework.section,
		f"New Homework: {homework.title}",
		f"""
			<h3>New Homework Assigned</h3>
			<p><strong>Subject:</strong> {homework.subject}</p>
			<p><strong>Due Date:</strong> {homework.due_date}</p>
			<p>{homework.description}</p>
		"""
	)

def send_result_notification(result_sheet):
	"""Send result notification to parent"""
	student = frappe.get_doc("Student", result_sheet.student)
	if student.parent_user:
		message = f"""
			<h3>Result Published</h3>
			<p><strong>Student:</strong> {student.full_name}</p>
			<p><strong>Exam:</strong> {result_sheet.exam_schedule}</p>
			<p><strong>Percentage:</strong> {result_sheet.percentage}%</p>
			<p><strong>Grade:</strong> {result_sheet.grade}</p>
			<p><strong>Result:</strong> {result_sheet.result}</p>
		"""
		send_notification(
			student.parent_user,
			f"Result Published - {result_sheet.exam_schedule}",
			message,
			"Alert"
		)

def send_low_attendance_alert(student, percentage):
	"""Send low attendance alert to parent"""
	student_doc = frappe.get_doc("Student", student)
	if student_doc.parent_user:
		message = f"""
			<h3>Low Attendance Alert</h3>
			<p><strong>Student:</strong> {student_doc.full_name}</p>
			<p><strong>Current Attendance:</strong> {percentage:.1f}%</p>
			<p>Your child's attendance is below the required 75%.</p>
		"""
		send_notification(
			student_doc.parent_user,
			f"Low Attendance Alert - {percentage:.1f}%",
			message,
			"Alert"
		)

def send_pending_notifications():
	"""Scheduled task to send pending notifications"""
	# Send fee reminders
	send_fee_reminder()
	
	# Other scheduled notifications can be added here
