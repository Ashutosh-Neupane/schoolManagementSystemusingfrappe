from . import __version__ as app_version

app_name = "school_saas"
app_title = "School SaaS"
app_publisher = "Your Company"
app_description = "Production-Ready Multi-Tenant School Management SaaS"
app_email = "info@yourcompany.com"
app_license = "MIT"

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
app_include_css = "/assets/school_saas/css/school_saas.css"
# app_include_js = "/assets/school_saas/js/school_saas.js"

# App logo
app_logo_url = "/assets/school_saas/images/logo-small.svg"
website_context = {
    "favicon": "/assets/school_saas/icons/favicon.svg",
    "splash_image": "/assets/school_saas/images/logo.svg"
}

# include js, css files in header of web template
# web_include_css = "/assets/school_saas/css/school_saas.css"
# web_include_js = "/assets/school_saas/js/school_saas.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "school_saas/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
doctype_js = {
    "Student Enrollment": "public/js/student_enrollment.js",
    "Fee Invoice": "public/js/fee_invoice.js"
}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# generators = []

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "school_saas.utils.jinja_methods",
# 	"filters": "school_saas.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "school_saas.install.before_install"
# after_install = "school_saas.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "school_saas.uninstall.before_uninstall"
# after_uninstall = "school_saas.uninstall.after_uninstall"

# Desk Notifications
# -------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "school_saas.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

permission_query_conditions = {
    "Student": "school_saas.school_saas.doctype.student.student.get_permission_query_conditions",
    "Student Enrollment": "school_saas.school_saas.doctype.student_enrollment.student_enrollment.get_permission_query_conditions",
    "Attendance Register": "school_saas.school_saas.doctype.attendance_register.attendance_register.get_permission_query_conditions",
    "Result Sheet": "school_saas.school_saas.doctype.result_sheet.result_sheet.get_permission_query_conditions",
    "Homework": "school_saas.school_saas.doctype.homework.homework.get_permission_query_conditions",
    "Fee Invoice": "school_saas.school_saas.doctype.fee_invoice.fee_invoice.get_permission_query_conditions",
}

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

doc_events = {
    "*": {
        "before_insert": "school_saas.restrictions.validate_user_permissions",
        "before_save": "school_saas.restrictions.validate_user_permissions"
    },
    "Student Enrollment": {
        "after_insert": "school_saas.school_saas.doctype.student_enrollment.student_enrollment.create_parent_user",
        "validate": "school_saas.school_saas.doctype.student_enrollment.student_enrollment.auto_assign_roll_number"
    },
    "Fee Invoice": {
        "on_payment_authorized": "school_saas.school_saas.doctype.fee_invoice.fee_invoice.on_payment_success"
    }
}

# Scheduled Tasks
# ---------------

scheduler_events = {
    "daily": [
        "school_saas.school_saas.doctype.school_subscription.school_subscription.check_trial_status",
        "school_saas.school_saas.doctype.attendance_register.attendance_register.calculate_attendance_percentage",
        "school_saas.school_saas.doctype.book_issue.book_issue.calculate_late_fines"
    ],
    "hourly": [
        "school_saas.tasks.send_pending_notifications"
    ]
}

# Testing
# -------

# before_tests = "school_saas.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "school_saas.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "school_saas.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
before_request = ["school_saas.restrictions.restrict_developer_access"]
# after_request = ["school_saas.utils.after_request"]

# Job Events
# ----------
# before_job = ["school_saas.utils.before_job"]
# after_job = ["school_saas.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"school_saas.auth.validate"
# ]

# Fixtures
# --------
fixtures = [
    {"dt": "Role", "filters": [["name", "in", ["School Admin", "Teacher", "Accountant", "Librarian", "Parent", "Student"]]]},
    {"dt": "Custom Field"},
    {"dt": "Property Setter"},
]
