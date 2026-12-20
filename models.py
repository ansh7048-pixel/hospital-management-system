"""Academic practice project: hospital management models (Django-style).
Sample schema only - no real patient data.
"""
from django.db import models

class Patient(models.Model):
    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    phone = models.CharField(max_length=15)
    created_at = models.DateTimeField(auto_now_add=True)

class Doctor(models.Model):
    name = models.CharField(max_length=100)
    department = models.CharField(max_length=80)
    fee = models.DecimalField(max_digits=8, decimal_places=2)

class Appointment(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    slot = models.DateTimeField()
    status = models.CharField(max_length=20, default="booked")

    class Meta:
        unique_together = ("doctor", "slot")
