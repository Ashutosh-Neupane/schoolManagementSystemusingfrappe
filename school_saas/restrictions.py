import frappe
from frappe import _

def restrict_developer_access():
    """Restrict non-admin users from accessing developer tools"""
    user = frappe.session.user
    
    # Allow System Manager full access
    if "System Manager" in frappe.get_roles(user):
        return
    
    # Block access to developer tools
    restricted_doctypes = [
        "DocType",
        "Custom Field",
        "Property Setter",
        "Client Script",
        "Server Script",
        "Workflow",
        "Workflow State",
        "Workflow Action",
        "Custom HTML Block",
        "Web Form",
        "Web Page",
        "Portal Settings",
        "Website Settings",
        "System Settings"
    ]
    
    # Check if user is trying to access restricted DocType
    if frappe.form_dict.doctype in restricted_doctypes:
        frappe.throw(_("You don't have permission to access this page"), frappe.PermissionError)

def validate_user_permissions(doc, method):
    """Validate user permissions on document access"""
    user = frappe.session.user
    
    # Skip for System Manager
    if "System Manager" in frappe.get_roles(user):
        return
    
    # Restrict access to system doctypes
    system_doctypes = ["DocType", "Custom Field", "Property Setter", "Server Script", "Client Script"]
    
    if doc.doctype in system_doctypes:
        frappe.throw(_("Access Denied"), frappe.PermissionError)
