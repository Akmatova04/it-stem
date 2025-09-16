from django.db import models
from courses.models import Course

class Application(models.Model):
    # Катталуунун абалын тандоо үчүн
    STATUS_CHOICES = [
        ('Жаңы', 'Жаңы'),
        ('Байланышылды', 'Байланышылды'),
        ('Жокко чыгарылды', 'Жокко чыгарылды'),
    ]

    student_name = models.CharField(max_length=100, verbose_name="Студенттин аты-жөнү")
    student_phone = models.CharField(max_length=20, verbose_name="Телефон номери")
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="applications", verbose_name="Тандалган курс")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Жаңы', verbose_name="Абалы")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Келип түшкөн убакыт")

    def __str__(self):
        return f"{self.student_name} - {self.course.title}"

    class Meta:
        verbose_name = "Курска жазылуу билдирмеси"
        verbose_name_plural = "Курска жазылуу билдирмелери"
        ordering = ['-created_at'] # Эң жаңылары үстүндө турат