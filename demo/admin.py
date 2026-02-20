from django.contrib import admin

# Register your models here.
from .models import Wizard, Enrollment, Courses

@admin.register(Wizard)
class WizardAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'house')
    search_fields = ('first_name', 'last_name', 'house')
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ('course_code', 'course_title')
    search_fields = ('course_code', 'course_title')

    
