from django.contrib import admin
from .models import FeeDetail

class FeeDetailAdmin(admin.ModelAdmin):
    list_display = ('student', 'semester_fee', 'lab_fee', 'hostel_fee', 'transport_fee', 'fine', 'other_fee', 'due_date', 'status')
    list_filter = ('status',)
    search_fields = ('student__register_number', 'student__user__first_name')

admin.site.register(FeeDetail, FeeDetailAdmin)
