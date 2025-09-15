from django.db import models

# Create your models here.

class Employee(models.Model):
    empl_id = models.CharField(max_length=20)
    emp_name = models.CharField(max_length=50)
    description = models.CharField(max_length=50)

    def __str__(self):
        return self.emp_name
    
class Students(models.Model):
    sdnt_id = models.CharField(max_length=20)
    name = models.CharField(max_length=50)
    branch = models.CharField()

    def __str__(self):
        return self.name    