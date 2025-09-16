from django.urls import path
from . import views

urlpatterns = [
    path('apply/<int:course_id>/', views.submit_application, name='submit_application'),
    path('apply/success/', views.application_success, name='application_success'),
]