from django.contrib import admin
from django.urls import path, include  # Include is needed to include app URLs

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('employees.urls')),  # Include URLs from your employees app
]

