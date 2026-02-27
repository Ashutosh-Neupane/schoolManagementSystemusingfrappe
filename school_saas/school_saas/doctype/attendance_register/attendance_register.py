import frappe
from frappe.model.document import Document

class AttendanceRegister(Document):
	pass

def calculate_attendance_percentage():
	"""Scheduled task to calculate attendance percentage for all students"""
	students = frappe.get_all("Student", filters={"status": "Active"})
	
	for student in students:
		total = frappe.db.count("Attendance Record", {
			"student": student.name
		})
		
		present = frappe.db.count("Attendance Record", {
			"student": student.name,
			"status": "Present"
		})
		
		if total > 0:
			percentage = (present / total) * 100
			
			# Send notification if below threshold
			if percentage < 75:
				send_low_attendance_notification(student.name, percentage)

def send_low_attendance_notification(student, percentage):
	student_doc = frappe.get_doc("Student", student)
	if student_doc.parent_user:
		# Create notification
		frappe.get_doc({
			"doctype": "Notification Log",
			"subject": f"Low Attendance Alert - {percentage:.1f}%",
			"email_content": f"Your child's attendance is below 75%. Current: {percentage:.1f}%",
			"for_user": student_doc.parent_user,
			"type": "Alert"
		}).insert(ignore_permissions=True)

def get_permission_query_conditions(user):
	if not user:
		user = frappe.session.user
	
	if "Parent" in frappe.get_roles(user):
		return f"""(`tabAttendance Register`.`name` IN (
			SELECT DISTINCT parent FROM `tabAttendance Record` 
			WHERE student IN (
				SELECT name FROM `tabStudent` WHERE parent_user = {frappe.db.escape(user)}
			)
		))"""
	
	return None
