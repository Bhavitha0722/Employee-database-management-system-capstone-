from django.db import models

# Create your models here. edhi oka database
class Employee(models.Model): #models =col. Model=row ,Employee=table name
    firstname=models.CharField(max_length=100)
    last_name=models.CharField(max_length=100)
    photo=models.ImageField(upload_to='photos/',blank=True,null=True)
    designation=models.CharField(max_length=100)
    email_address=models.CharField(max_length=100)
    phone_number=models.CharField(max_length=100)
