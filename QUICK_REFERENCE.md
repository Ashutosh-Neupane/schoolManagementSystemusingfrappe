# 🚀 School SaaS - Quick Reference Card

## 📦 Installation
```bash
./deploy.sh
```

## 🌐 Access
- **URL**: http://localhost:8080
- **User**: Administrator
- **Pass**: admin

## 🔧 Docker Commands
```bash
# Start
docker compose up -d

# Stop
docker compose stop

# Logs
docker compose logs -f

# Reset
docker compose down -v && docker compose up -d

# Console
docker compose exec backend bench --site localhost console
```

## 📊 Key DocTypes
- **Student** - Student records
- **Student Enrollment** - Class enrollment
- **Attendance Register** - Daily attendance
- **Fee Invoice** - Fee management
- **Homework** - Assignments
- **Result Sheet** - Exam results
- **Book Issue** - Library management
- **School Subscription** - SaaS management

## 🔑 Default Roles
- School Admin
- Teacher
- Accountant
- Librarian
- Parent
- Student

## 💰 Payment Gateways
- eSewa (Nepal)
- Khalti (Nepal)
- FinePay (Nepal)

## 📱 API Endpoints
```
GET  /api/method/school_saas.api.get_parent_dashboard
GET  /api/method/school_saas.api.get_student_attendance
GET  /api/method/school_saas.api.get_student_results
POST /api/method/school_saas.api.initiate_fee_payment
POST /api/method/school_saas.api.signup_trial
```

## 🎨 Branding Files
- Logo: `school_saas/public/images/logo.svg`
- Favicon: `school_saas/public/icons/favicon.svg`
- CSS: `school_saas/public/css/school_saas.css`

## 🔄 Scheduled Tasks
- **Daily**: Trial check, attendance %, fines
- **Hourly**: Notifications

## 📝 Sample Data
```bash
docker compose exec backend bench --site localhost execute school_saas.seed_data.create_seed_data
```

## 🐛 Troubleshooting
```bash
# View all logs
docker compose logs -f

# View specific service
docker compose logs -f backend

# Restart service
docker compose restart backend

# Check service status
docker compose ps
```

## 📚 Documentation
- **README.md** - Main documentation
- **FRAPPE_COMPLETE_GUIDE.md** - Development guide
- **school_saas/README.md** - App documentation

## 🆘 Support
- Issues: GitHub Issues
- Forum: discuss.frappe.io
- Email: support@schoolsaas.com

---
**School SaaS v0.0.1** | Built with ERPNext v16 | Made for Nepal 🇳🇵
