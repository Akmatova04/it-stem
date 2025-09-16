from django.contrib import admin
from .models import Application

@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ('student_name', 'student_phone', 'course', 'status', 'created_at')
    list_filter = ('status', 'course', 'created_at')
    search_fields = ('student_name', 'student_phone')
    list_editable = ('status',) # Админ-панелден статусту дароо өзгөртүү үчүн