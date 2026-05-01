from django.contrib import admin
from .models import Student, Attendance, Mark


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['roll_number', 'name', 'department', 'phone', 'email']
    search_fields = ['name', 'roll_number', 'department']
    list_filter = ['department', 'gender']


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ['student', 'date', 'status']
    list_filter = ['status', 'date']


@admin.register(Mark)
class MarkAdmin(admin.ModelAdmin):
    list_display = ['student', 'subject', 'marks_obtained', 'total_marks', 'exam_date']
    list_filter = ['subject', 'exam_date']
