from django.db import models

# Create your models here.
from django.db import models

from django.db import models

class Doctor(models.Model):
    name = models.CharField(max_length=100)
    specialization = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    image = models.ImageField(upload_to='doctors/', blank=True, null=True)

    def __str__(self):
        return self.name
class Patient(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    disease = models.CharField(max_length=200)

class Appointment(models.Model):
    doctor = models.ForeignKey(Doctor,on_delete=models.CASCADE)
    patient = models.ForeignKey(Patient,on_delete=models.CASCADE)
    date = models.DateField()
from django.db import models

class MedicalReport(models.Model):

    patient = models.ForeignKey('Patient', on_delete=models.CASCADE)

    report_name = models.CharField(max_length=100)

    report_file = models.FileField(upload_to='reports/')

    uploaded_at = models.DateTimeField(auto_now_add=True)
class DoctorSchedule(models.Model):

    doctor = models.ForeignKey('Doctor', on_delete=models.CASCADE)

    day = models.CharField(max_length=20)

    start_time = models.TimeField()

    end_time = models.TimeField()