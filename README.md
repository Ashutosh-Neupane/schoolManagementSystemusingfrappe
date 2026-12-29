# School SaaS

A school management app for Nepal, built on Frappe and ERPNext v16. It covers enrolment, attendance, homework, results, fees and a library, and comes with a Docker setup that runs it next to ERPNext.

> **Status: in development.** Read [Known gaps](#known-gaps) before using it with real students or payments.

## What it does

| Area | Details |
|---|---|
| Academics | Academic years, programs, classes, sections, subjects, student enrolment |
| Attendance | Attendance registers with per-student records; a daily job works out percentages |
| Homework and results | Homework per class and subject, result sheets |
| Fees | Fee structures and invoices, with eSewa, Khalti and FinePay payment code |
| Library | Books, issue and return, a fine of NPR 5 per overdue day; a student is blocked once a fine passes NPR 100 |
| Subscriptions | Trial sign-up and a daily trial status check per school |
| Notifications | Email, plus SMS code for Sparrow SMS and Aakash SMS |
| Roles | Separate workspaces for school admin, teacher, parent, student, accountant and librarian |

## Stack

- Frappe / ERPNext v16 (`frappe/erpnext:v16.63.0` image)
- MariaDB 10.6 and Redis
- Docker Compose

## Run it locally

You need Docker with Compose.

```bash
git clone https://github.com/Ashutosh-Neupane/schoolManagementSystemusingfrappe.git
cd schoolManagementSystemusingfrappe
docker compose build
docker compose up -d
docker compose logs -f create-site   # the first run creates the site and builds assets
```

Then open <http://localhost:8080>. The site is called `school.local`. The development login is set in `docker-compose.yml`; change it before the site can be reached by anyone else.

> **`deploy.sh` deletes data.** It runs `docker compose down -v` and `docker volume prune -f`, which removes this project's database and can also remove unused volumes of other projects. Use it only for a clean rebuild.

### Sample data

```bash
docker compose exec backend bench --site school.local execute school_saas.seed_data.create_seed_data
```

This creates roles, an academic year, programs, subjects, classes, students, enrolments, fees, books, homework and attendance.

## Configuration

Payment credentials (eSewa, Khalti, FinePay) are entered in Desk under **Payment Gateway Settings**, each with its own live-mode switch. They are not read from environment variables.

## API

All methods are under `/api/method/` and need a signed-in user unless noted.

| Method | Purpose |
|---|---|
| `school_saas.api.signup_trial` | Start a trial subscription (public) |
| `school_saas.api.get_parent_dashboard` | Dashboard of the signed-in parent's children |
| `school_saas.api.get_student_attendance` | Attendance of one student |
| `school_saas.api.get_student_results` | Results of one student |
| `school_saas.api.get_student_homework` | Homework of one student |
| `school_saas.api.get_fee_invoices` | Fee invoices of one student |
| `school_saas.api.initiate_fee_payment` | Start a payment for an invoice |
| `school_saas.api.get_teacher_dashboard` | Teacher dashboard |
| `school_saas.api.get_school_admin_dashboard` | School admin dashboard |

## Structure

```
├── Dockerfile               ERPNext image with this app installed
├── docker-compose.yml       Site, database, Redis, workers and web
├── deploy.sh                Clean rebuild (deletes data, see above)
└── school_saas/             The Frappe app
    ├── api.py               Portal and dashboard API
    ├── payment.py           Payment gateways and callbacks
    ├── notifications.py     Email and SMS
    ├── restrictions.py      Desk access limits
    ├── workspaces.py        Workspace per role
    ├── seed_data.py         Sample data
    └── school_saas/doctype/ DocTypes
```

## Known gaps

- Payment callbacks check the transaction with the gateway, but do not check that it belongs to the invoice named in the request. Do not take live payments until that is fixed.
- `payment.py` writes to a `Payment Gateway Log` DocType that is not in this repository.
- `hooks.py` schedules `school_saas.tasks.send_pending_notifications`, but there is no `tasks.py`; the function is in `notifications.py`.
- There are no automated tests yet.

## License

MIT, see [license.txt](school_saas/license.txt).
