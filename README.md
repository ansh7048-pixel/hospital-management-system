# Hospital Management System - Academic / Practice Project

> B.Tech final-year level practice project for learning. Uses sample data only; not for real hospital use.

## Problem
Hospitals juggle patients, doctors, appointments, beds and billing. This project models that workflow in one system.

## Features
- Patient registration and medical-history records
- Doctor profiles, departments and availability
- Appointment booking with slot conflict checks
- Bed/ward allocation and discharge summary
- Billing and invoice generation
- Role-based access: admin, doctor, receptionist

## Tech stack
Python, Django, PostgreSQL, HTML/CSS/JavaScript, Bootstrap

## Architecture
Browser -> Django views/templates -> ORM models (Patient, Doctor, Appointment, Bill) -> PostgreSQL. Authentication and role checks sit in middleware.

## Future scope
- Online payment integration (test mode)
- SMS/email appointment reminders
- Reports and analytics dashboard
