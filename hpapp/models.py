from django.db import models

class Doctor(models.Model):
    name=models.CharField(max_length=100)
    specialization=models.CharField(max_length=50)
    phone=models.IntegerField()
    email=models.CharField(max_length=50)
    experience=models.IntegerField()
    consultation_fee=models.IntegerField()
    Available_time=models.CharField(max_length=20)

    def __str__(self):
        return self.name


class Patient(models.Model):
    name=models.CharField(max_length=100)
    age=models.IntegerField()
    gender = models.CharField(
    max_length=10,
    choices=[
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other')
    ]
)
    phone=models.IntegerField()
    blood=models.CharField(max_length=5)
    date=models.DateField()
    disease=models.CharField(max_length=100)
    doctor=models.ForeignKey(Doctor,on_delete=models.CASCADE)
   
    def __str__(self):
        return self.name
    
class Appointments(models.Model):
    Patient_name=models.CharField(max_length=50)
    dr_name=models.CharField(max_length=50)
    date=models.DateField()
    time=models.TimeField()
    status=models.CharField(max_length=100)

    
    def __str__(self):
        return self.Patient_name

    
class Medicine(models.Model):
    name=models.CharField(max_length=50)
    category=models.CharField(max_length=100)
    price=models.DecimalField(decimal_places=2,max_digits=10)
    qty=models.IntegerField()
    exp_date=models.DateField()

    def __str__(self):
        return self.name
    

class Billing(models.Model):
    patient_id=models.IntegerField()
    patient_name=models.CharField(max_length=100)
    room_charges=models.DecimalField(decimal_places=2,max_digits=10)
    medicine_charges=models.DecimalField(decimal_places=2,max_digits=10)
    dr_fee=models.DecimalField(decimal_places=2,max_digits=10)
    tot_amount=models.DecimalField(decimal_places=2,max_digits=10)
    payment_status=models.CharField(max_length=50)

    def __str__(self):
        return self.patient_id
    

class User_register(models.Model):
    name=models.CharField(max_length=50)
    father_name=models.CharField(max_length=50)
    email=models.CharField(max_length=50)
    
    phone=models.IntegerField()
    username=models.CharField(max_length=40)
    password=models.IntegerField()

    def __str__(self):
        return self.name
    
    



    


