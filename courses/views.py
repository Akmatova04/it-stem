from django.shortcuts import render, get_object_or_404
from .models import Course, Instructor, Testimonial

def home_page(request):
    # Башкы бетке эң акыркы 3 курсту жана 3 пикирди чыгарабыз
    latest_courses = Course.objects.order_by('-start_date')[:3]
    testimonials = Testimonial.objects.order_by('-created_at')[:3]
    
    context = {
        'courses': latest_courses,
        'testimonials': testimonials
    }
    return render(request, 'courses/home.html', context)

def course_list(request):
    # Бардык курстарды базадан алып, тизмелеп чыгарабыз
    all_courses = Course.objects.all()
    context = {
        'courses': all_courses
    }
    return render(request, 'courses/course_list.html', context)

def course_detail(request, pk):
    # Бир курсту ID (pk) номери боюнча таап, толук маалыматын чыгарабыз
    course = get_object_or_404(Course, pk=pk)
    context = {
        'course': course
    }
    return render(request, 'courses/course_detail.html', context)
def instructor_list(request):
    instructors = Instructor.objects.all()
    context = {
        'instructors': instructors
    }
    return render(request, 'courses/instructor_list.html', context)