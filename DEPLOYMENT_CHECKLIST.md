# 🚀 School SaaS - Deployment Checklist

## Pre-Deployment

### System Requirements
- [ ] Docker installed (version 20.10+)
- [ ] Docker Compose installed (version 2.0+)
- [ ] 4GB RAM minimum
- [ ] 20GB disk space
- [ ] Port 8080 available

### Credentials Ready
- [ ] eSewa merchant ID & secret key
- [ ] Khalti public & secret keys
- [ ] FinePay merchant ID & API key
- [ ] SMTP email credentials
- [ ] SMS gateway API token

---

## Deployment Steps

### 1. Initial Setup
```bash
- [ ] cd /Users/ashutoshneupane/Desktop/ERP_Next
- [ ] chmod +x deploy.sh
- [ ] ./deploy.sh
- [ ] Wait 5-10 minutes for setup
```

### 2. Verify Services
```bash
- [ ] docker compose ps (all services running)
- [ ] Open http://localhost:8080
- [ ] Login with Administrator/admin
```

### 3. Configure Payment Gateways
```
- [ ] Go to: Payment Gateway Settings
- [ ] Enable eSewa
- [ ] Add eSewa merchant ID
- [ ] Add eSewa secret key
- [ ] Set live mode (if production)
- [ ] Enable Khalti
- [ ] Add Khalti public key
- [ ] Add Khalti secret key
- [ ] Set live mode (if production)
- [ ] Save settings
```

### 4. Configure Email
```
- [ ] Go to: Email Account
- [ ] Add SMTP server
- [ ] Add email credentials
- [ ] Test email sending
```

### 5. Configure SMS (Optional)
```
- [ ] Go to: SMS Settings
- [ ] Enable SMS
- [ ] Select provider
- [ ] Add API token
- [ ] Add sender ID
- [ ] Save settings
```

### 6. Create Academic Structure
```
- [ ] Create Academic Year (2024-2025)
- [ ] Create Programs (Primary, Secondary, etc.)
- [ ] Create Subjects (Math, English, etc.)
- [ ] Create Classes (Class 1, Class 2, etc.)
```

### 7. Add Sample Data (Optional)
```bash
- [ ] docker compose exec backend bench --site localhost execute school_saas.seed_data.create_seed_data
- [ ] Verify data created
```

### 8. Test Core Features
```
- [ ] Create a student
- [ ] Verify parent user created
- [ ] Enroll student (check roll number)
- [ ] Create fee invoice
- [ ] Test payment gateway
- [ ] Mark attendance
- [ ] Assign homework
- [ ] Check notifications
```

---

## Production Deployment

### Security
- [ ] Change Administrator password
- [ ] Create strong passwords for all users
- [ ] Setup SSL certificate
- [ ] Configure firewall rules
- [ ] Enable rate limiting
- [ ] Review user permissions

### Performance
- [ ] Enable Redis caching
- [ ] Configure CDN for static assets
- [ ] Setup load balancer (if needed)
- [ ] Optimize database indexes
- [ ] Configure backup schedule

### Monitoring
- [ ] Setup error logging (Sentry)
- [ ] Configure uptime monitoring
- [ ] Setup performance monitoring
- [ ] Configure alert notifications
- [ ] Test backup restoration

### Payment Gateways
- [ ] Switch to live mode
- [ ] Test live payments
- [ ] Verify webhook URLs
- [ ] Test payment failures
- [ ] Test refund process

### Email & SMS
- [ ] Test email delivery
- [ ] Test SMS delivery
- [ ] Configure email templates
- [ ] Test notification triggers
- [ ] Verify spam settings

### Backup
- [ ] Configure daily backups
- [ ] Test backup restoration
- [ ] Setup off-site storage
- [ ] Document backup procedure
- [ ] Test disaster recovery

---

## Post-Deployment

### User Training
- [ ] Train school admins
- [ ] Train teachers
- [ ] Train accountants
- [ ] Train librarians
- [ ] Create user guides

### Documentation
- [ ] Update README with production URLs
- [ ] Document custom configurations
- [ ] Create troubleshooting guide
- [ ] Document backup procedures
- [ ] Create user manuals

### Support
- [ ] Setup support email
- [ ] Create support ticket system
- [ ] Document common issues
- [ ] Create FAQ
- [ ] Setup user forum

---

## Verification Tests

### Academic Module
- [ ] Create student
- [ ] Enroll student
- [ ] Mark attendance
- [ ] Assign homework
- [ ] Enter exam results
- [ ] Publish results
- [ ] Verify parent notifications

### Finance Module
- [ ] Create fee structure
- [ ] Generate fee invoice
- [ ] Test eSewa payment
- [ ] Test Khalti payment
- [ ] Apply discount
- [ ] Generate payment receipt
- [ ] Verify payment notifications

### Library Module
- [ ] Add book
- [ ] Issue book to student
- [ ] Return book
- [ ] Calculate fine
- [ ] Test student blocking
- [ ] Verify fine payment

### Parent Portal
- [ ] Login as parent
- [ ] View children
- [ ] Check attendance
- [ ] View results
- [ ] View homework
- [ ] Pay fee online
- [ ] Verify notifications

### SaaS Management
- [ ] Create trial subscription
- [ ] Verify welcome email
- [ ] Test trial expiry
- [ ] Test grace period
- [ ] Test suspension
- [ ] Test renewal

---

## Troubleshooting

### Common Issues

#### Services not starting
```bash
- [ ] Check logs: docker compose logs -f
- [ ] Check disk space: df -h
- [ ] Check memory: free -h
- [ ] Restart: docker compose restart
```

#### Database connection error
```bash
- [ ] Check MariaDB: docker compose logs db
- [ ] Verify credentials in common_site_config.json
- [ ] Restart database: docker compose restart db
```

#### Payment gateway not working
```bash
- [ ] Verify credentials
- [ ] Check webhook URLs
- [ ] Test with sandbox mode first
- [ ] Check payment gateway logs
```

#### Emails not sending
```bash
- [ ] Verify SMTP settings
- [ ] Check firewall (port 587/465)
- [ ] Test with Gmail app password
- [ ] Check email queue
```

---

## Maintenance

### Daily
- [ ] Check service status
- [ ] Review error logs
- [ ] Monitor disk space
- [ ] Verify backups

### Weekly
- [ ] Review user activity
- [ ] Check payment transactions
- [ ] Review notification delivery
- [ ] Update documentation

### Monthly
- [ ] Update system packages
- [ ] Review security logs
- [ ] Optimize database
- [ ] Archive old data
- [ ] Review performance metrics

---

## Emergency Contacts

```
System Admin: ___________________
Email: ___________________
Phone: ___________________

Payment Gateway Support:
- eSewa: support@esewa.com.np
- Khalti: support@khalti.com
- FinePay: support@finepay.com.np

Hosting Provider: ___________________
Support Email: ___________________
Support Phone: ___________________
```

---

## Rollback Plan

### If deployment fails:
```bash
1. Stop services
   docker compose down

2. Restore previous backup
   # Restore database
   # Restore files

3. Start services
   docker compose up -d

4. Verify system
   # Test core features
   # Check data integrity
```

---

## Success Criteria

Deployment is successful when:
- [ ] All services running
- [ ] Login working
- [ ] Payment gateways configured
- [ ] Email/SMS working
- [ ] Sample data created
- [ ] All tests passing
- [ ] Documentation updated
- [ ] Users trained
- [ ] Backups configured
- [ ] Monitoring active

---

## Sign-Off

```
Deployed By: ___________________
Date: ___________________
Time: ___________________
Version: v0.0.1

Verified By: ___________________
Date: ___________________

Production Ready: [ ] Yes  [ ] No

Notes:
_________________________________
_________________________________
_________________________________
```

---

**School SaaS Deployment Checklist v1.0**
