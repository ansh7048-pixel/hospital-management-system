# Hospital Management System - Academic / Practice Project

> B.Tech final-year level practice project for learning. Sample data only; not for real hospital use.

## Overview
A web system modelling core hospital operations: patient registration, doctor schedules, appointments, bed allocation and billing in one place.

## Problem
Hospitals juggle patients, doctors, appointments, beds and billing, often across disconnected registers. This project models that workflow digitally with role-based access.

## Features
- Patient registration and medical-history records
- Doctor profiles, departments and availability
- Appointment booking with slot-conflict checks
- Bed/ward allocation and discharge summary
- Billing and invoice generation
- Role-based access: admin, doctor, receptionist

## Tech stack
Python, Django, PostgreSQL, HTML/CSS/JavaScript, Bootstrap

## Architecture
Browser -> Django views/templates -> ORM models (Patient, Doctor, Appointment, Bill) -> PostgreSQL. Authentication and role checks sit in middleware. models.py contains the starter schema.

## Setup
1. Clone the repository and create a virtual environment.
2. Install Django: pip install django psycopg2-binary
3. Configure PostgreSQL in settings, run migrations: python manage.py migrate
4. Start: python manage.py runserver

## Future scope
- Online payments in test mode
- SMS/email appointment reminders
- Analytics dashboard for occupancy and revenue
