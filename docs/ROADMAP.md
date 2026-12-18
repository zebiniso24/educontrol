# EduControl implementation roadmap

## Phase 1 — foundation (current)
Project setup, custom user, organization registration, membership roles, tenant-filtered dashboard, initial isolation tests.

## Phase 2 — education operations
Parent and teacher profiles, groups, enrollments, student CRUD, invitations and role-specific permissions.

## Phase 3 — attendance
Attendance model, uniqueness constraints, teacher attendance workflow, statistics and notification events.

## Phase 4 — center billing
Invoices, Decimal-based payments, immutable transaction records, receipts and financial reporting.

## Phase 5 — Telegram
Aiogram bot, server-to-server authentication, secure parent linking and notification delivery.

## Phase 6 — EduControl subscriptions
Plans, trials, limits, renewal state and platform administration, kept separate from student tuition.

## Phase 7 — analytics and public site
Database-backed charts, exports, marketing pages and UI refinement.

## Phase 8 — production readiness
Security review, automated test coverage, PostgreSQL deployment, Docker, Nginx, Gunicorn, backups and operational docs.
