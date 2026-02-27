import frappe
from frappe.model.document import Document
from frappe.utils import getdate, today

class FeeInvoice(Document):
	def validate(self):
		self.calculate_totals()
		self.update_payment_status()
	
	def calculate_totals(self):
		gross = 0
		for item in self.fee_items:
			gross += item.amount or 0
		
		self.gross_amount = gross
		self.net_amount = gross - (self.discount_amount or 0)
		self.outstanding_amount = self.net_amount - (self.paid_amount or 0)
	
	def update_payment_status(self):
		if self.outstanding_amount <= 0:
			self.payment_status = "Paid"
		elif self.paid_amount > 0:
			self.payment_status = "Partially Paid"
		elif getdate(self.due_date) < getdate(today()):
			self.payment_status = "Overdue"
		else:
			self.payment_status = "Unpaid"
	
	def after_insert(self):
		self.notify_parent()
	
	def notify_parent(self):
		if self.parent_user:
			frappe.get_doc({
				"doctype": "Notification Log",
				"subject": f"Fee Invoice Generated - NPR {self.net_amount}",
				"email_content": f"Fee invoice for {self.student_name}<br>Amount: NPR {self.net_amount}<br>Due Date: {self.due_date}",
				"for_user": self.parent_user,
				"document_type": "Fee Invoice",
				"document_name": self.name,
				"type": "Alert"
			}).insert(ignore_permissions=True)

@frappe.whitelist()
def initiate_payment(invoice_name, gateway):
	"""Initiate payment through selected gateway"""
	invoice = frappe.get_doc("Fee Invoice", invoice_name)
	
	if gateway == "eSewa":
		return initiate_esewa_payment(invoice)
	elif gateway == "Khalti":
		return initiate_khalti_payment(invoice)
	elif gateway == "FinePay":
		return initiate_finepay_payment(invoice)
	else:
		frappe.throw("Invalid payment gateway")

def initiate_esewa_payment(invoice):
	"""Initialize eSewa payment"""
	# eSewa integration logic
	return {
		"gateway": "eSewa",
		"amount": invoice.outstanding_amount,
		"invoice": invoice.name,
		"redirect_url": f"/api/method/school_saas.payment.esewa_callback"
	}

def initiate_khalti_payment(invoice):
	"""Initialize Khalti payment"""
	# Khalti integration logic
	return {
		"gateway": "Khalti",
		"amount": invoice.outstanding_amount,
		"invoice": invoice.name,
		"redirect_url": f"/api/method/school_saas.payment.khalti_callback"
	}

def initiate_finepay_payment(invoice):
	"""Initialize FinePay payment"""
	# FinePay integration logic
	return {
		"gateway": "FinePay",
		"amount": invoice.outstanding_amount,
		"invoice": invoice.name,
		"redirect_url": f"/api/method/school_saas.payment.finepay_callback"
	}

def on_payment_success(doc, method):
	"""Hook called when payment is successful"""
	if doc.payment_status == "Paid":
		# Send success notification
		if doc.parent_user:
			frappe.get_doc({
				"doctype": "Notification Log",
				"subject": f"Payment Successful - {doc.name}",
				"email_content": f"Payment of NPR {doc.paid_amount} received successfully",
				"for_user": doc.parent_user,
				"type": "Success"
			}).insert(ignore_permissions=True)

def get_permission_query_conditions(user):
	if not user:
		user = frappe.session.user
	
	if "Parent" in frappe.get_roles(user):
		return f"""(`tabFee Invoice`.`parent_user` = {frappe.db.escape(user)})"""
	
	return None
