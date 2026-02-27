import frappe
import hashlib
import hmac
import json
import requests
from frappe import _
from frappe.utils import flt

# eSewa Integration
class ESewaPayment:
	def __init__(self):
		self.settings = frappe.get_single("Payment Gateway Settings")
		self.merchant_id = self.settings.esewa_merchant_id
		self.secret_key = self.settings.esewa_secret_key
		self.base_url = "https://esewa.com.np/epay/main" if self.settings.esewa_live_mode else "https://uat.esewa.com.np/epay/main"
	
	def initiate_payment(self, invoice):
		"""Initiate eSewa payment"""
		amount = flt(invoice.outstanding_amount)
		
		payment_data = {
			"amt": amount,
			"psc": 0,
			"pdc": 0,
			"txAmt": 0,
			"tAmt": amount,
			"pid": invoice.name,
			"scd": self.merchant_id,
			"su": f"{frappe.utils.get_url()}/api/method/school_saas.payment.esewa_success",
			"fu": f"{frappe.utils.get_url()}/api/method/school_saas.payment.esewa_failure"
		}
		
		return {
			"gateway": "eSewa",
			"payment_url": self.base_url,
			"payment_data": payment_data
		}
	
	def verify_payment(self, data):
		"""Verify eSewa payment"""
		verify_url = f"{self.base_url}/verification"
		
		params = {
			"amt": data.get("amt"),
			"rid": data.get("refId"),
			"pid": data.get("oid"),
			"scd": self.merchant_id
		}
		
		response = requests.get(verify_url, params=params)
		
		if response.status_code == 200 and "Success" in response.text:
			return True
		return False

# Khalti Integration
class KhaltiPayment:
	def __init__(self):
		self.settings = frappe.get_single("Payment Gateway Settings")
		self.public_key = self.settings.khalti_public_key
		self.secret_key = self.settings.khalti_secret_key
		self.base_url = "https://khalti.com/api/v2/" if self.settings.khalti_live_mode else "https://a.khalti.com/api/v2/"
	
	def initiate_payment(self, invoice):
		"""Initiate Khalti payment"""
		amount = int(flt(invoice.outstanding_amount) * 100)  # Convert to paisa
		
		payment_data = {
			"return_url": f"{frappe.utils.get_url()}/api/method/school_saas.payment.khalti_callback",
			"website_url": frappe.utils.get_url(),
			"amount": amount,
			"purchase_order_id": invoice.name,
			"purchase_order_name": f"Fee Payment - {invoice.student_name}",
			"customer_info": {
				"name": invoice.student_name,
				"email": invoice.parent_user
			}
		}
		
		headers = {
			"Authorization": f"Key {self.secret_key}",
			"Content-Type": "application/json"
		}
		
		response = requests.post(
			f"{self.base_url}epayment/initiate/",
			json=payment_data,
			headers=headers
		)
		
		if response.status_code == 200:
			result = response.json()
			return {
				"gateway": "Khalti",
				"payment_url": result.get("payment_url"),
				"pidx": result.get("pidx")
			}
		else:
			frappe.throw(_("Failed to initiate Khalti payment"))
	
	def verify_payment(self, pidx):
		"""Verify Khalti payment"""
		headers = {
			"Authorization": f"Key {self.secret_key}",
			"Content-Type": "application/json"
		}
		
		response = requests.post(
			f"{self.base_url}epayment/lookup/",
			json={"pidx": pidx},
			headers=headers
		)
		
		if response.status_code == 200:
			result = response.json()
			if result.get("status") == "Completed":
				return True
		return False

# FinePay Integration
class FinePayPayment:
	def __init__(self):
		self.settings = frappe.get_single("Payment Gateway Settings")
		self.merchant_id = self.settings.finepay_merchant_id
		self.api_key = self.settings.finepay_api_key
		self.base_url = "https://finepay.com.np/api/" if self.settings.finepay_live_mode else "https://sandbox.finepay.com.np/api/"
	
	def initiate_payment(self, invoice):
		"""Initiate FinePay payment"""
		amount = flt(invoice.outstanding_amount)
		
		payment_data = {
			"merchant_id": self.merchant_id,
			"amount": amount,
			"order_id": invoice.name,
			"return_url": f"{frappe.utils.get_url()}/api/method/school_saas.payment.finepay_callback"
		}
		
		# Generate signature
		signature_string = f"{self.merchant_id}{invoice.name}{amount}"
		signature = hmac.new(
			self.api_key.encode(),
			signature_string.encode(),
			hashlib.sha256
		).hexdigest()
		
		payment_data["signature"] = signature
		
		return {
			"gateway": "FinePay",
			"payment_url": f"{self.base_url}payment",
			"payment_data": payment_data
		}
	
	def verify_payment(self, transaction_id):
		"""Verify FinePay payment"""
		headers = {
			"Authorization": f"Bearer {self.api_key}",
			"Content-Type": "application/json"
		}
		
		response = requests.get(
			f"{self.base_url}verify/{transaction_id}",
			headers=headers
		)
		
		if response.status_code == 200:
			result = response.json()
			if result.get("status") == "success":
				return True
		return False

# Webhook handlers
@frappe.whitelist(allow_guest=True)
def esewa_success():
	"""eSewa success callback"""
	data = frappe.form_dict
	
	gateway = ESewaPayment()
	if gateway.verify_payment(data):
		invoice_name = data.get("oid")
		update_payment_status(invoice_name, "eSewa", data.get("refId"))
		return {"success": True, "message": "Payment successful"}
	else:
		return {"success": False, "message": "Payment verification failed"}

@frappe.whitelist(allow_guest=True)
def esewa_failure():
	"""eSewa failure callback"""
	return {"success": False, "message": "Payment failed"}

@frappe.whitelist(allow_guest=True)
def khalti_callback():
	"""Khalti callback"""
	data = frappe.form_dict
	pidx = data.get("pidx")
	
	gateway = KhaltiPayment()
	if gateway.verify_payment(pidx):
		invoice_name = data.get("purchase_order_id")
		update_payment_status(invoice_name, "Khalti", pidx)
		return {"success": True, "message": "Payment successful"}
	else:
		return {"success": False, "message": "Payment verification failed"}

@frappe.whitelist(allow_guest=True)
def finepay_callback():
	"""FinePay callback"""
	data = frappe.form_dict
	transaction_id = data.get("transaction_id")
	
	gateway = FinePayPayment()
	if gateway.verify_payment(transaction_id):
		invoice_name = data.get("order_id")
		update_payment_status(invoice_name, "FinePay", transaction_id)
		return {"success": True, "message": "Payment successful"}
	else:
		return {"success": False, "message": "Payment verification failed"}

def update_payment_status(invoice_name, gateway, transaction_id):
	"""Update fee invoice payment status"""
	from frappe.utils import today
	
	invoice = frappe.get_doc("Fee Invoice", invoice_name)
	invoice.paid_amount = invoice.outstanding_amount
	invoice.payment_status = "Paid"
	invoice.payment_method = gateway
	invoice.payment_gateway = gateway
	invoice.transaction_id = transaction_id
	invoice.payment_date = today()
	invoice.save(ignore_permissions=True)
	
	# Log payment
	frappe.get_doc({
		"doctype": "Payment Gateway Log",
		"invoice": invoice_name,
		"gateway": gateway,
		"transaction_id": transaction_id,
		"amount": invoice.paid_amount,
		"status": "Success"
	}).insert(ignore_permissions=True)
	
	# Send notification
	from school_saas.notifications import send_notification
	if invoice.parent_user:
		send_notification(
			invoice.parent_user,
			"Payment Successful",
			f"Payment of NPR {invoice.paid_amount} received successfully for invoice {invoice_name}",
			"Success"
		)
