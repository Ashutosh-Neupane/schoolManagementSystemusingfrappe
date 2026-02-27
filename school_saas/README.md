# School SaaS - Production-Ready Multi-Tenant School Management System

A complete cloud-based School Management System built on ERPNext v16 for Nepal's education sector.

## 🎯 Overview

School SaaS is an enterprise-grade, multi-tenant school management platform designed specifically for Nepal. It supports 100+ schools with complete academic, financial, library, and operational management.

## ✨ Key Features

### 🏫 Multi-Tenant SaaS Architecture
- Each school = separate ERPNext site
- Central SaaS controller for subscription management
- Automated site creation and provisioning
- 30-day free trial with automated lifecycle management

### 📚 Academic Management
- **Programs & Classes**: Organize by program, class, and section
- **Student Enrollment**: Auto roll number assignment, parent user creation
- **Attendance**: Digital attendance with percentage tracking
- **Homework**: Assignment management with parent notifications
- **Exams & Results**: Grade calculation, result publishing, rank generation
- **Subjects**: Subject management and teacher assignment

### 💰 Finance Management
- **Fee Structure**: Flexible fee components per class/program
- **Fee Invoices**: Automated invoice generation
- **Payment Gateways**: 
  - eSewa integration
  - Khalti integration
  - FinePay integration
- **Discounts & Scholarships**: Rule-based discount application
- **Payment Tracking**: Real-time payment status

### 📖 Library Management
- **Book Catalog**: ISBN tracking, category management
- **Issue/Return**: Digital book lending
- **Fine Calculation**: Automatic late fee calculation (NPR 5/day)
- **Student Blocking**: Auto-block on NPR 100+ fine

### 👥 Role-Based Access Control

#### School Admin
- Complete system access
- Dashboard with analytics
- Student/teacher management
- Fee collection reports

#### Teacher
- Class management
- Attendance marking
- Homework assignment
- Grade entry
- View assigned students only

#### Parent
- View children's records only
- Attendance tracking
- Result viewing
- Homework monitoring
- Online fee payment
- Receive notifications

#### Student
- View own records
- Check attendance
- View results
- Access homework
- Library book status

#### Accountant
- Fee management
- Payment processing
- Financial reports

#### Librarian
- Book management
- Issue/return processing
- Fine management

### 🔔 Notification System
- **Email Notifications**: Automated email alerts
- **SMS Integration**: Pluggable SMS gateway (Sparrow SMS, Aakash SMS)
- **Notification Types**:
  - Fee reminders
  - Homework assignments
  - Result publication
  - Low attendance alerts
  - Trial expiry warnings
  - Payment confirmations

### 📊 Subscription Management

#### Trial Lifecycle
- **Day 0-30**: Trial period (full access)
- **Day 25**: Reminder email sent
- **Day 30**: Grace period begins
- **Day 35**: Suspension warning
- **Day 40**: Account suspended

#### Subscription Plans
- **Trial**: 50 students, 5 teachers, 30 days
- **Basic**: 100 students, 10 teachers
- **Standard**: 500 students, 50 teachers
- **Premium**: Unlimited students/teachers

### 📱 Parent Portal (PWA-Ready)
- Mobile-first responsive design
- Dashboard with key metrics
- Real-time updates
- Offline capability (PWA)
- Push notifications support

## 🏗 Architecture

```
school_saas/
├── school_saas/              # Main module
│   ├── doctype/             # All DocTypes
│   │   ├── student/
│   │   ├── student_enrollment/
│   │   ├── attendance_register/
│   │   ├── fee_invoice/
│   │   ├── school_subscription/
│   │   └── ...
│   └── ...
├── api.py                   # REST API endpoints
├── payment.py               # Payment gateway integration
├── notifications.py         # Notification engine
├── workspaces.py           # Role-based workspaces
├── seed_data.py            # Sample data generator
├── hooks.py                # Frappe hooks
└── install.py              # Installation script
```

## 📦 Installation

### Prerequisites
- ERPNext v16
- Python 3.10+
- MariaDB 10.6+
- Redis
- Node.js 18+

### Install App

```bash
# Get the app
cd ~/frappe-bench
bench get-app https://github.com/yourusername/school_saas

# Install on site
bench --site your-site.local install-app school_saas

# Run migrations
bench --site your-site.local migrate

# Create seed data (optional)
bench --site your-site.local execute school_saas.seed_data.create_seed_data
```

## 🚀 Quick Start

### 1. Create Trial Subscription

```python
# Via API
POST /api/method/school_saas.api.signup_trial
{
    "school_name": "ABC School",
    "admin_email": "admin@abcschool.com",
    "phone": "9841234567",
    "address": "Kathmandu, Nepal"
}
```

### 2. Access School Site

After signup, school admin receives:
- Site URL: `https://abc-school.schoolsaas.com`
- Login credentials via email
- 30-day trial access

### 3. Setup School

1. Login as School Admin
2. Create Academic Year
3. Create Programs & Classes
4. Add Students (auto-creates parent users)
5. Enroll Students (auto-assigns roll numbers)
6. Create Fee Structure
7. Generate Fee Invoices

## 🔧 Configuration

### Payment Gateway Setup

Create "Payment Gateway Settings" single DocType with:

```python
# eSewa
esewa_merchant_id = "EPAYTEST"
esewa_secret_key = "8gBm/:&EnhH.1/q"
esewa_live_mode = 0

# Khalti
khalti_public_key = "test_public_key_..."
khalti_secret_key = "test_secret_key_..."
khalti_live_mode = 0

# FinePay
finepay_merchant_id = "merchant_id"
finepay_api_key = "api_key"
finepay_live_mode = 0
```

### SMS Gateway Setup

Create "SMS Settings" single DocType with:

```python
enabled = 1
provider = "Sparrow SMS"
api_token = "your_token"
sender_id = "SchoolSMS"
```

## 📊 API Endpoints

### Parent Portal APIs

```python
# Get parent dashboard
GET /api/method/school_saas.api.get_parent_dashboard

# Get student attendance
GET /api/method/school_saas.api.get_student_attendance?student=STU-2024-00001

# Get student results
GET /api/method/school_saas.api.get_student_results?student=STU-2024-00001

# Get student homework
GET /api/method/school_saas.api.get_student_homework?student=STU-2024-00001

# Get fee invoices
GET /api/method/school_saas.api.get_fee_invoices?student=STU-2024-00001

# Initiate payment
POST /api/method/school_saas.api.initiate_fee_payment
{
    "invoice": "FEE-2024-00001",
    "gateway": "Khalti"
}
```

### Teacher APIs

```python
# Get teacher dashboard
GET /api/method/school_saas.api.get_teacher_dashboard
```

### School Admin APIs

```python
# Get admin dashboard
GET /api/method/school_saas.api.get_school_admin_dashboard
```

## 🔐 Security Features

- Role-based permission system
- Parent can only see their children's records
- Teacher can only see assigned classes
- API authentication required
- Payment webhook validation
- Rate limiting on public APIs
- SQL injection prevention
- XSS protection

## 📈 Scalability

- Supports 100+ schools
- Site-level isolation
- Redis caching enabled
- Load balancer ready
- Horizontal scaling support
- Daily automated backups
- Database optimization

## 🔄 Scheduled Tasks

### Daily Tasks
- Check trial status and send reminders
- Calculate attendance percentages
- Calculate library late fines
- Send fee reminders

### Hourly Tasks
- Send pending notifications
- Process payment webhooks

## 🧪 Testing

```bash
# Run tests
bench --site your-site.local run-tests --app school_saas

# Create test data
bench --site your-site.local execute school_saas.seed_data.create_seed_data
```

## 📝 Sample Data

The app includes seed data generator:

```bash
bench --site your-site.local execute school_saas.seed_data.create_seed_data
```

Creates:
- 3 students with parent users
- 1 academic year
- 3 programs
- 5 subjects
- 3 classes
- Student enrollments
- Fee structure & invoices
- Library books
- Sample homework
- Attendance records

## 🌐 Deployment

### Production Checklist

- [ ] Configure payment gateways with live credentials
- [ ] Setup SSL certificates
- [ ] Configure email server (SMTP)
- [ ] Setup SMS gateway
- [ ] Enable Redis caching
- [ ] Configure backup schedule
- [ ] Setup monitoring (New Relic, Sentry)
- [ ] Configure CDN for static assets
- [ ] Setup load balancer
- [ ] Configure firewall rules

### Environment Variables

```bash
# Payment Gateways
ESEWA_MERCHANT_ID=live_merchant_id
ESEWA_SECRET_KEY=live_secret_key
KHALTI_PUBLIC_KEY=live_public_key
KHALTI_SECRET_KEY=live_secret_key

# SMS Gateway
SMS_API_TOKEN=live_token
SMS_SENDER_ID=SchoolSMS
```

## 🤝 Contributing

Contributions welcome! Please read CONTRIBUTING.md first.

## 📄 License

MIT License - see LICENSE file

## 🆘 Support

- Documentation: https://docs.schoolsaas.com
- Email: support@schoolsaas.com
- Issues: https://github.com/yourusername/school_saas/issues

## 🎓 Built For Nepal

Designed specifically for Nepal's education system with:
- Nepal payment gateway integration (eSewa, Khalti, FinePay)
- NPR currency support
- Nepal SMS provider integration
- Nepal-specific grading system
- Nepali language support (coming soon)

## 🚀 Roadmap

- [ ] WhatsApp notification integration
- [ ] Mobile app (React Native)
- [ ] Biometric attendance
- [ ] Transport management
- [ ] Hostel management
- [ ] Exam hall allocation
- [ ] Certificate generation
- [ ] Alumni management
- [ ] Online admission portal
- [ ] Video conferencing integration

---

**Made with ❤️ for Nepal's Education Sector**
