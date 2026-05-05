from django.db import models


# Create your models here.
class Department(models.Model):

    name = models.CharField(max_length = 100)
    description = models.TextField()

    def __str__(self):
        return self.name

class Doctor(models.Model):
    name = models.CharField(max_length = 100)
    specialization = models.CharField(max_length = 100)
    department = models.ForeignKey('Department', on_delete=models.CASCADE)
    image = models.ImageField(upload_to='doctors/') 

    def __str__(self):
        return self.name

class Booking(models.Model):
    patient_name = models.CharField(max_length = 100)
    phone_number = models.CharField(max_length = 100)
    email = models.EmailField()
    doctor = models.ForeignKey('Doctor', on_delete=models.CASCADE)
    booking_date = models.DateField()
    booked_on = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.patient_name

class ContactInfo(models.Model):
    title = models.CharField(max_length = 100)
    line1 = models.CharField(max_length=200)
    line2 = models.CharField(max_length=200, blank=True)
    line3 = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return self.title
