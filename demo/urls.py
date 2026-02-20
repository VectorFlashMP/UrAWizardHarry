from django.urls import path
from . import views
#connecting to functions in views
urlpatterns = [
    path('wizard-search/', views.wizard_search, name='wizard_search'), #name so that instead of hardcoding urls I can
#<a href="{% url 'wizard_search' %}"> to avoid an error if I change the url name
    path('schedule/', views.student_schedule, name='student_schedule'),
    path('class-roster/', views.class_roster, name='class_roster'),
]
