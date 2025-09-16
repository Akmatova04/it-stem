from django.contrib import admin
from .models import Instructor, Course, Testimonial

@admin.register(Instructor)
class InstructorAdmin(admin.ModelAdmin):
    list_display = ('full_name',)
    search_fields = ('full_name',)

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('title', 'instructor', 'price', 'duration_weeks', 'image')
    list_filter = ('instructor', 'start_date')
    search_fields = ('title', 'description')

@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ('student_name', 'course', 'created_at')
    list_filter = ('course', 'created_at')
    search_fields = ('student_name', 'review_text')