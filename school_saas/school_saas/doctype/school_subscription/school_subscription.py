import frappe
from frappe.model.document import Document
from frappe.utils import add_days, getdate, today, now_datetime
from datetime import datetime

class SchoolSubscription(Document):
	def before_insert(self):
		if self.status == "Trial":
			self.trial_start_date = today()
			self.trial_end_date = add_days(today(), 30)
			self.grace_end_date = add_days(today(), 40)
	
	def after_insert(self):
		# Create the school site
		self.create_school_site()
	
	def create_school_site(self):
		"""Create a new ERPNext site for the school"""
		# This would integrate with bench commands
		# For now, we'll just log it
		frappe.log_error(
			f"Site creation requested for {self.site_name}",
			"School Site Creation"
		)
		
		# Send welcome email
		self.send_welcome_email()
	
	def send_welcome_email(self):
		"""Send welcome email to school admin"""
		frappe.sendmail(
			recipients=[self.admin_email],
			subject=f"Welcome to School SaaS - {self.school_name}",
			message=f"""
				<h2>Welcome to School SaaS!</h2>
				<p>Your school site has been created successfully.</p>
				<p><strong>Site URL:</strong> https://{self.site_name}.schoolsaas.com</p>
				<p><strong>Trial Period:</strong> 30 days (until {self.trial_end_date})</p>
				<p><strong>Username:</strong> {self.admin_email}</p>
				<p>Please check your email for login credentials.</p>
			"""
		)

def check_trial_status():
	"""Scheduled task to check trial status daily"""
	subscriptions = frappe.get_all("School Subscription", 
		filters={"status": ["in", ["Trial", "Grace"]]},
		fields=["name", "status", "trial_end_date", "grace_end_date", "school_name", "admin_email"]
	)
	
	for sub in subscriptions:
		doc = frappe.get_doc("School Subscription", sub.name)
		current_date = getdate(today())
		
		if doc.status == "Trial":
			trial_end = getdate(doc.trial_end_date)
			days_remaining = (trial_end - current_date).days
			
			# Day 25 - Send reminder
			if days_remaining == 5:
				send_trial_reminder(doc, days_remaining)
			
			# Day 30 - Move to Grace
			elif days_remaining <= 0:
				doc.status = "Grace"
				doc.save(ignore_permissions=True)
				send_grace_notification(doc)
		
		elif doc.status == "Grace":
			grace_end = getdate(doc.grace_end_date)
			days_remaining = (grace_end - current_date).days
			
			# Day 35 - Soft block warning
			if days_remaining == 5:
				send_suspension_warning(doc)
			
			# Day 40 - Suspend
			elif days_remaining <= 0:
				doc.status = "Suspended"
				doc.suspension_date = today()
				doc.save(ignore_permissions=True)
				suspend_site(doc)

def send_trial_reminder(doc, days_remaining):
	"""Send trial expiry reminder"""
	frappe.sendmail(
		recipients=[doc.admin_email],
		subject=f"Trial Ending Soon - {doc.school_name}",
		message=f"""
			<h2>Your trial is ending in {days_remaining} days</h2>
			<p>Your trial period for {doc.school_name} will end on {doc.trial_end_date}.</p>
			<p>Please subscribe to continue using our services.</p>
			<p><a href="/subscription/upgrade">Upgrade Now</a></p>
		"""
	)

def send_grace_notification(doc):
	"""Send grace period notification"""
	frappe.sendmail(
		recipients=[doc.admin_email],
		subject=f"Trial Expired - Grace Period Active",
		message=f"""
			<h2>Your trial has expired</h2>
			<p>You are now in a 10-day grace period until {doc.grace_end_date}.</p>
			<p>Please subscribe to avoid service interruption.</p>
			<p><a href="/subscription/upgrade">Subscribe Now</a></p>
		"""
	)

def send_suspension_warning(doc):
	"""Send suspension warning"""
	frappe.sendmail(
		recipients=[doc.admin_email],
		subject=f"URGENT: Account Will Be Suspended",
		message=f"""
			<h2>Your account will be suspended in 5 days</h2>
			<p>Please subscribe immediately to avoid suspension.</p>
			<p><a href="/subscription/upgrade">Subscribe Now</a></p>
		"""
	)

def suspend_site(doc):
	"""Suspend the school site"""
	frappe.sendmail(
		recipients=[doc.admin_email],
		subject=f"Account Suspended - {doc.school_name}",
		message=f"""
			<h2>Your account has been suspended</h2>
			<p>Your site has been suspended due to non-payment.</p>
			<p>Subscribe now to restore access.</p>
			<p><a href="/subscription/renew">Renew Subscription</a></p>
		"""
	)
	
	# Log suspension
	frappe.log_error(
		f"Site suspended: {doc.site_name}",
		"Site Suspension"
	)

@frappe.whitelist()
def create_trial_subscription(school_name, admin_email, phone, address):
	"""API endpoint to create trial subscription"""
	# Check if email already exists
	if frappe.db.exists("School Subscription", {"admin_email": admin_email}):
		frappe.throw("An account with this email already exists")
	
	# Generate site name
	site_name = school_name.lower().replace(" ", "-")
	counter = 1
	original_site_name = site_name
	while frappe.db.exists("School Subscription", {"site_name": site_name}):
		site_name = f"{original_site_name}-{counter}"
		counter += 1
	
	# Create subscription
	doc = frappe.get_doc({
		"doctype": "School Subscription",
		"school_name": school_name,
		"site_name": site_name,
		"admin_email": admin_email,
		"phone": phone,
		"address": address,
		"plan": "Trial",
		"status": "Trial",
		"max_students": 50,
		"max_teachers": 5
	})
	doc.insert(ignore_permissions=True)
	
	return {
		"success": True,
		"site_name": site_name,
		"message": "Trial account created successfully"
	}
