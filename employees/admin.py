# employee# employees/admin.py
from django.contrib import admin
from .models import Employee

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ['id', 'first_name', 'last_name', 'email', 'phone_number', 'department', 'position']
    search_fields = ['first_name', 'last_name', 'email', 'department', 'position']
