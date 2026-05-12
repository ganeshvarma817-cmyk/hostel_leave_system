from django.contrib import admin
from .models import LeaveApplication

# Register your models here.


@admin.register(LeaveApplication)
class LeaveApplicationAdmin(admin.ModelAdmin):
    list_display = ('student', 'start_date', 'end_date', 'status', 'applied_on')
    list_filter = ('status', 'start_date')
    search_fields = ('student__username', 'reason')