from django.db import models

class Instructor(models.Model):
    full_name = models.CharField(max_length=100, verbose_name="Аты-жөнү")
    bio = models.TextField(verbose_name="Өзү жөнүндө")
    photo = models.ImageField(upload_to='instructors/', verbose_name="Сүрөтү")

    def __str__(self):
        return self.full_name

    class Meta:
        verbose_name = "Окутуучу"
        verbose_name_plural = "Окутуучулар"

class Course(models.Model):
    title = models.CharField(max_length=200, verbose_name="Курстун аталышы")
    description = models.TextField(verbose_name="Сүрөттөмөсү")
    instructor = models.ForeignKey(Instructor, on_delete=models.SET_NULL, null=True, related_name='courses', verbose_name="Окутуучу")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Баасы (сом)")
    duration_weeks = models.IntegerField(verbose_name="Узактыгы (жума)")
    start_date = models.DateField(verbose_name="Башталуу күнү", null=True, blank=True)
    # БУЛ ТАЛАА СӨЗСҮЗ УШУЛ ЖЕРДЕ БОЛУШУ КЕРЕК
    image = models.ImageField(upload_to='course_images/', verbose_name="Курстун сүрөтү", null=True, blank=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Курс"
        verbose_name_plural = "Курстар"

class Testimonial(models.Model):
    student_name = models.CharField(max_length=100, verbose_name="Студенттин аты")
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='testimonials', verbose_name="Кайсы курстан")
    review_text = models.TextField(verbose_name="Пикири")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Күнү")

    def __str__(self):
        return f"{self.student_name} - {self.course.title} курсу боюнча"

    class Meta:
        verbose_name = "Бүтүрүүчүнүн пикири"
        verbose_name_plural = "Бүтүрүүчүлөрдүн пикирлери"