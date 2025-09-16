from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_page, name='home'),
    path('courses/', views.course_list, name='course_list'),
    path('courses/<int:pk>/', views.course_detail, name='course_detail'),
    path('instructors/', views.instructor_list, name='instructor_list'),

]