from django.db import models
from datetime import date

class Medicine(models.Model):

    MEDICINE_TYPE_CHOICES = [
        ('Tablet', 'Tablet'),
        ('Capsule', 'Capsule'),
        ('Syrup', 'Syrup'),
        ('Injection', 'Injection'),
        ('Cream', 'Cream'),
    ]

    name = models.CharField(max_length=100)
    medicine_type = models.CharField(
        max_length=20,
        choices=MEDICINE_TYPE_CHOICES
    )
    stock = models.IntegerField()
    expiry_date = models.DateField()
    price = models.FloatField()

    def is_expired(self):
        return self.expiry_date < date.today()

    def is_near_expiry(self):
        return 0 <= (self.expiry_date - date.today()).days <= 30

    def __str__(self):
        return f"{self.name} ({self.medicine_type})"




class Patient(models.Model):
    name = models.CharField(max_length=100)
    contact = models.CharField(max_length=15)
    doctor_name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    

class Supplier(models.Model):
    name = models.CharField(max_length=100)
    contact = models.CharField(max_length=15)
    address = models.TextField()

    def __str__(self):
        return self.name
    

class Bill(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    bill_date = models.DateField(auto_now_add=True)
    total_amount = models.FloatField()

    def __str__(self):
        return f"Bill {self.id} - {self.patient.name}"


class BillItem(models.Model):
    bill = models.ForeignKey(Bill, on_delete=models.CASCADE)
    medicine = models.ForeignKey(Medicine, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    price = models.FloatField()
    subtotal = models.FloatField()

    def __str__(self):
        return self.medicine.name

