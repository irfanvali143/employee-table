# employees/forms.py
from django import forms
from .models import Employee
import re

class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = [
            'first_name', 'last_name', 'email',
            'phone_number', 'department', 'position'
        ]

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if email and not forms.EmailField().clean(email):
            raise forms.ValidationError("Enter a valid email address")
        return email

    def clean_phone_number(self):
        phone = self.cleaned_data.get('phone_number')
        if not re.match(r'^\d{10,15}$', phone):
            raise forms.ValidationError("Phone number must be numeric (10-15 digits)")
        return phone
