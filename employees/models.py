# employees/models.py
from django.db import models  # Make sure this line is present!

class Employee(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=15, default="0000000000")  # Default for existing rows
    department = models.CharField(max_length=50, default="General")        # Default for existing rows
    position = models.CharField(max_length=50, default="Employee")         # Default for existing rows
    hire_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
