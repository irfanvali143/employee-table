# employees/views.py
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Employee
from .forms import EmployeeForm
from django.core.paginator import Paginator

def employee_list(request):
    query = request.GET.get('q', '')
    employees = Employee.objects.all().order_by('id')
    
    if query:
        employees = employees.filter(
            first_name__icontains=query
        ) | employees.filter(
            last_name__icontains=query
        ) | employees.filter(
            email__icontains=query
        ) | employees.filter(
            position__icontains=query
        ) | employees.filter(
            department__icontains=query
        )

    paginator = Paginator(employees, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    form = EmployeeForm()
    return render(request, 'employees/employee_list.html', {
        'employees': page_obj,
        'form': form,
        'query': query,
    })

def employee_add(request):
    if request.method == 'POST':
        form = EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Employee added successfully")
        else:
            messages.error(request, "Please correct the errors")
    return redirect('employee_list')

def employee_update(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    if request.method == 'POST':
        form = EmployeeForm(request.POST, instance=employee)
        if form.is_valid():
            form.save()
            messages.success(request, "Employee updated successfully")
            return redirect('employee_list')
        else:
            messages.error(request, "Please correct the errors")
    return redirect('employee_list')

def employee_delete(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    if request.method == 'POST':
        employee.delete()
        messages.success(request, "Employee deleted successfully")
    return redirect('employee_list')
