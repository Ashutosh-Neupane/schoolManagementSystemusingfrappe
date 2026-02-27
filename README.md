# 🏫 School SaaS - Production-Ready Multi-Tenant School Management System

<div align="center">

![School SaaS Logo](school_saas/public/images/logo.svg)

**Complete Cloud-Based School Management System for Nepal**

[![ERPNext](https://img.shields.io/badge/ERPNext-v16.3.0-blue)](https://erpnext.com)
[![Frappe](https://img.shields.io/badge/Frappe-Framework-orange)](https://frappeframework.com)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)
[![Docker](https://img.shields.io/badge/Docker-Ready-blue)](docker-compose.yml)

[Features](#-features) • [Quick Start](#-quick-start) • [Documentation](#-documentation) • [Demo](#-demo) • [Support](#-support)

</div>

---

## 🎯 Overview

School SaaS is an enterprise-grade, multi-tenant school management platform built on ERPNext v16, specifically designed for Nepal's education sector. It supports 100+ schools with complete academic, financial, library, and operational management capabilities.

### Why School SaaS?

✅ **Multi-Tenant Architecture** - Each school gets isolated site  
✅ **Nepal Payment Gateways** - eSewa, Khalti, FinePay integrated  
✅ **30-Day Free Trial** - Automated lifecycle management  
✅ **Parent Portal** - PWA-ready mobile interface  
✅ **Role-Based Access** - 6 different user roles  
✅ **Automated Workflows** - Roll numbers, notifications, fines  
✅ **Production Ready** - Docker deployment, scalable to 100+ schools  

---

## ✨ Features

### 🏫 Multi-Tenant SaaS
- Automated site creation and provisioning
- Central subscription management
- Trial → Grace → Suspension lifecycle
- Per-school isolation and security

### 📚 Academic Management
- Programs, Classes, Sections
- Student Enrollment (auto roll number)
- Digital Attendance (% tracking)
- Homework Management
- Exam & Result Publishing
- Grade Calculation & Ranking

### 💰 Finance Management
- Flexible Fee Structures
- Automated Invoice Generation
- **Nepal Payment Gateways:**
  - 🟢 eSewa Integration
  - 🟣 Khalti Integration
  - 🟠 FinePay Integration
- Discount & Scholarship Rules
- Real-time Payment Tracking

### 📖 Library Management
- Book Catalog (ISBN tracking)
- Issue/Return System
- Auto Fine Calculation (NPR 5/day)
- Student Blocking (NPR 100+ fine)

### 👥 Role-Based Dashboards

| Role | Access |
|------|--------|
| **School Admin** | Full system access, analytics, reports |
| **Teacher** | Classes, attendance, homework, grades |
| **Parent** | Children's records, fee payment, notifications |
| **Student** | Own records, homework, results |
| **Accountant** | Fee management, payments, reports |
| **Librarian** | Books, issue/return, fines |

### 🔔 Notification System
- Email notifications
- SMS integration (Sparrow SMS, Aakash SMS)
- Fee reminders
- Homework alerts
- Result publication
- Low attendance warnings

### 📱 Parent Portal (PWA)
- Mobile-first design
- Real-time dashboard
- Online fee payment
- Attendance tracking
- Result viewing
- Homework monitoring

---

## 🚀 Quick Start

### Prerequisites
- Docker & Docker Compose
- 4GB RAM minimum
- 20GB disk space

### Installation (5 minutes)

```bash
# Clone repository
git clone https://github.com/yourusername/school-saas.git
cd school-saas

# Deploy with Docker
./deploy.sh

# Wait 5-10 minutes for setup...
```

### Access System

```
URL: http://localhost:8080
Username: Administrator
Password: admin
```

### First Steps

1. **Configure Payment Gateways**
   - Go to: Payment Gateway Settings
   - Add your eSewa/Khalti/FinePay credentials

2. **Create Academic Year**
   - Academic Year → New
   - Set dates: 2024-04-01 to 2025-03-31

3. **Add Programs & Classes**
   - Program → New (e.g., "Primary Education")
   - Class → New (e.g., "Class 1")

4. **Enroll Students**
   - Student → New
   - Student Enrollment → New (auto-assigns roll number)

5. **Generate Sample Data** (Optional)
   ```bash
   docker compose exec backend bench --site localhost execute school_saas.seed_data.create_seed_data
   ```

---

## 📦 What's Included

```
ERP_Next/
├── school_saas/                    # Main App
│   ├── school_saas/
│   │   ├── doctype/               # 30+ DocTypes
│   │   │   ├── student/
│   │   │   ├── student_enrollment/
│   │   │   ├── attendance_register/
│   │   │   ├── fee_invoice/
│   │   │   ├── school_subscription/
│   │   │   ├── book/
│   │   │   ├── homework/
│   │   │   ├── result_sheet/
│   │   │   └── ...
│   │   └── ...
│   ├── public/
│   │   ├── images/                # Logos & branding
│   │   ├── icons/                 # Favicon
│   │   ├── css/                   # Custom styling
│   │   └── splash.html            # Loading screen
│   ├── api.py                     # REST API endpoints
│   ├── payment.py                 # Payment gateways
│   ├── notifications.py           # Notification engine
│   ├── workspaces.py              # Role dashboards
│   ├── seed_data.py               # Sample data
│   ├── hooks.py                   # Frappe hooks
│   └── README.md                  # App documentation
├── docker-compose.yml             # Docker setup
├── Dockerfile                     # Custom image
├── deploy.sh                      # Deployment script
├── README.md                      # This file
└── FRAPPE_COMPLETE_GUIDE.md      # Development guide
```

---

## 🔧 Configuration

### Payment Gateway Setup

1. **Get API Credentials**
   - eSewa: https://developer.esewa.com.np
   - Khalti: https://khalti.com/join/merchant
   - FinePay: https://finepay.com.np

2. **Configure in System**
   ```
   Desk → Payment Gateway Settings
   
   eSewa:
   - Merchant ID: EPAYTEST (test) / your_merchant_id (live)
   - Secret Key: your_secret_key
   - Live Mode: ☐ (test) / ☑ (production)
   
   Khalti:
   - Public Key: test_public_key_xxx
   - Secret Key: test_secret_key_xxx
   - Live Mode: ☐ (test) / ☑ (production)
   ```

3. **Test Payment**
   - Create fee invoice
   - Click "Pay Online"
   - Select gateway
   - Complete test payment

### SMS Gateway Setup

```
Desk → SMS Settings

Provider: Sparrow SMS
API Token: your_api_token
Sender ID: SchoolSMS
Enabled: ☑
```

---

## 📊 API Documentation

### Parent Portal APIs

```bash
# Get dashboard
GET /api/method/school_saas.api.get_parent_dashboard

# Get student attendance
GET /api/method/school_saas.api.get_student_attendance?student=STU-2024-00001

# Get results
GET /api/method/school_saas.api.get_student_results?student=STU-2024-00001

# Initiate payment
POST /api/method/school_saas.api.initiate_fee_payment
{
  "invoice": "FEE-2024-00001",
  "gateway": "Khalti"
}
```

### Trial Signup API

```bash
POST /api/method/school_saas.api.signup_trial
{
  "school_name": "ABC School",
  "admin_email": "admin@abcschool.com",
  "phone": "9841234567",
  "address": "Kathmandu, Nepal"
}
```

---

## 🎨 Branding & Customization

### Logo Files
- **Main Logo**: `school_saas/public/images/logo.svg`
- **Small Logo**: `school_saas/public/images/logo-small.svg`
- **Favicon**: `school_saas/public/icons/favicon.svg`
- **Splash Screen**: `school_saas/public/splash.html`

### Custom CSS
Edit: `school_saas/public/css/school_saas.css`

### Colors
```css
--primary-color: #2563eb;    /* Blue */
--secondary-color: #10b981;  /* Green */
--accent-color: #f59e0b;     /* Orange */
--danger-color: #dc2626;     /* Red */
```

---

## 🔐 Security Features

✅ Role-based permission system  
✅ User permission filtering (parents see only their children)  
✅ API authentication required  
✅ Payment webhook validation  
✅ SQL injection prevention  
✅ XSS protection  
✅ Rate limiting on public APIs  
✅ Site-level isolation  

---

## 📈 Scalability

- ✅ Supports 100+ schools
- ✅ Redis caching enabled
- ✅ Load balancer ready
- ✅ Horizontal scaling support
- ✅ Daily automated backups
- ✅ Database optimization
- ✅ CDN-ready static assets

---

## 🔄 Scheduled Tasks

### Daily (Midnight)
- Check trial status & send reminders
- Calculate attendance percentages
- Calculate library late fines
- Send fee reminders

### Hourly
- Process pending notifications
- Send queued emails/SMS

---

## 📝 Documentation

- **[README.md](school_saas/README.md)** - App documentation
- **[FRAPPE_COMPLETE_GUIDE.md](FRAPPE_COMPLETE_GUIDE.md)** - Development guide
- **[API Documentation](#-api-documentation)** - REST API reference

---

## 🧪 Testing

### Create Sample Data
```bash
docker compose exec backend bench --site localhost execute school_saas.seed_data.create_seed_data
```

Creates:
- 3 students with parent users
- 1 academic year (2024-2025)
- 3 programs
- 5 subjects
- 3 classes
- Student enrollments
- Fee structures & invoices
- Library books
- Sample homework
- Attendance records

### Run Tests
```bash
docker compose exec backend bench --site localhost run-tests --app school_saas
```

---

## 🌐 Production Deployment

### Environment Variables

Create `.env` file:
```bash
# Payment Gateways
ESEWA_MERCHANT_ID=live_merchant_id
ESEWA_SECRET_KEY=live_secret_key
KHALTI_PUBLIC_KEY=live_public_key
KHALTI_SECRET_KEY=live_secret_key

# SMS Gateway
SMS_API_TOKEN=live_token
SMS_SENDER_ID=SchoolSMS

# Email
MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USERNAME=your_email@gmail.com
MAIL_PASSWORD=your_app_password
```

### Production Checklist

- [ ] Configure payment gateways with live credentials
- [ ] Setup SSL certificates (Let's Encrypt)
- [ ] Configure email server (SMTP)
- [ ] Setup SMS gateway
- [ ] Enable Redis caching
- [ ] Configure daily backups
- [ ] Setup monitoring (New Relic, Sentry)
- [ ] Configure CDN for static assets
- [ ] Setup load balancer (if needed)
- [ ] Configure firewall rules
- [ ] Test payment flows
- [ ] Test notification delivery

---

## 🐛 Troubleshooting

### Issue: Site not loading

```bash
# Check logs
docker compose logs -f

# Restart services
docker compose restart

# Full reset
docker compose down -v
docker compose up -d
```

### Issue: Payment gateway not working

1. Check credentials in Payment Gateway Settings
2. Verify webhook URLs are accessible
3. Check payment gateway logs
4. Test with sandbox credentials first

### Issue: Emails not sending

1. Check SMTP settings
2. Verify email credentials
3. Check firewall rules (port 587/465)
4. Test with Gmail app password

---

## 🤝 Contributing

Contributions welcome! Please:

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

---

## 📄 License

MIT License - see [LICENSE](school_saas/license.txt) file

---

## 🆘 Support

- **Documentation**: [FRAPPE_COMPLETE_GUIDE.md](FRAPPE_COMPLETE_GUIDE.md)
- **Issues**: [GitHub Issues](https://github.com/yourusername/school-saas/issues)
- **Email**: support@schoolsaas.com
- **Forum**: [Frappe Forum](https://discuss.frappe.io)

---

## 🎓 Built For Nepal

Designed specifically for Nepal's education system:

🇳🇵 Nepal payment gateways (eSewa, Khalti, FinePay)  
🇳🇵 NPR currency support  
🇳🇵 Nepal SMS providers  
🇳🇵 Nepal-specific grading system  
🇳🇵 Nepali language support (coming soon)  

---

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
- [ ] Nepali language UI
- [ ] Multi-currency support

---

## 📸 Screenshots

### Dashboard
![Dashboard](https://via.placeholder.com/800x400?text=School+Admin+Dashboard)

### Parent Portal
![Parent Portal](https://via.placeholder.com/800x400?text=Parent+Portal)

### Fee Payment
![Payment](https://via.placeholder.com/800x400?text=Payment+Gateway)

---

## 🌟 Star History

[![Star History Chart](https://api.star-history.com/svg?repos=yourusername/school-saas&type=Date)](https://star-history.com/#yourusername/school-saas&Date)

---

<div align="center">

**Made with ❤️ for Nepal's Education Sector**

[⬆ Back to Top](#-school-saas---production-ready-multi-tenant-school-management-system)

</div>
# schoolManagementSystemusingfrappe
