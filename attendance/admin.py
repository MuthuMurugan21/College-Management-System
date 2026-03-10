from django.contrib import admin
from .models import AttendanceRecord, LeaveRequest

admin.site.register(AttendanceRecord)
admin.site.register(LeaveRequest)
