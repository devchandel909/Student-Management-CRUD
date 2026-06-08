from django.contrib import admin
from .models import Course, Student


class CourseAdmin(admin.ModelAdmin):

    list_display = [
        'id',
        'course_name',
        'amount',
        'duration'
    ]

    search_fields = [
        'course_name'
    ]

    list_filter = [
        'duration',
        'amount'
    ]

admin.site.register(Course, CourseAdmin)

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):

    list_display = [
        'id',
        'name',
        'email',
        'contact',
        'course'
    ]

    search_fields = [
        'name',
        'email'
    ]

    list_filter = [
        'course'
    ]