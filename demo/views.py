from django.shortcuts import render
from .models import Wizard, Enrollment
from django.db.models import Q

# Wizard Search 
def wizard_search(request):
    first_name = request.GET.get('first_name', '').strip()
    last_name = request.GET.get('last_name', '').strip()
    house_name = request.GET.get('house_name', '').strip()

    wizards = Wizard.objects.all()  #just print all by default

    if first_name: #if they get entered then they are no longer null
        wizards = wizards.filter(first_name__icontains=first_name)
    if last_name:
        wizards = wizards.filter(last_name__icontains=last_name)
    if house_name:
        wizards = wizards.filter(house__icontains=house_name)

    return render(request, 'demo/wizard_search.html', {
        'wizards': wizards,
        'background_url': '/static/demo/hogwarts.jpg'
    })


#  Student Schedule, well not a "schedule" yet but yeah it'll show courses
def student_schedule(request):
    first_name = request.GET.get('first_name', '').strip()
    last_name = request.GET.get('last_name', '').strip()

    wizard = None
    courses = []

    if first_name and last_name:
        try:
            wizard = Wizard.objects.get(
                first_name__iexact=first_name,
                last_name__iexact=last_name
            )
            enrollment = Enrollment.objects.get(student_id=wizard.student_id)
            courses = [enrollment.course_1, enrollment.course_2, enrollment.course_3]
        except (Wizard.DoesNotExist, Enrollment.DoesNotExist): #fallback, I know I won't enter a wrong name obviously
            wizard = None
            courses = []

    return render(request, 'demo/student_schedule.html', {
        'wizard': wizard,
        'courses': courses
    })

# Class Roster 
def class_roster(request):
    course_title = request.GET.get('course', '').strip()
    students = []

    if course_title:
        enrollments = Enrollment.objects.filter(
            Q(course_1__iexact=course_title) |
            Q(course_2__iexact=course_title) |
            Q(course_3__iexact=course_title)
        )
        student_ids = enrollments.values_list('student_id', flat=True)
        students = Wizard.objects.filter(student_id__in=student_ids)

    return render(request, 'demo/class_roster.html', {
        'course_title': course_title,
        'students': students
    })


