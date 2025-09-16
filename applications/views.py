from django.shortcuts import render, redirect, get_object_or_404
from .forms import ApplicationForm
from courses.models import Course
from urllib.parse import quote_plus # URL үчүн текстти коопсуз форматка өткөрүүчү функция

def submit_application(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    
    if request.method == 'POST':
        form = ApplicationForm(request.POST)
        if form.is_valid():
            application = form.save(commit=False)
            application.course = course
            application.save()
            
            # --- БУЛ ЖЕРГЕ ӨЗГӨРТҮҮ КИРГИЗЕБИЗ ---
            # Колдонуучунун аты-жөнүн жана курстун атын кийинки бетке жөнөтөбүз
            # Бул үчүн Django'нун сессияларын колдонобуз
            request.session['student_name'] = application.student_name
            request.session['course_title'] = course.title
            
            return redirect('application_success')
    else:
        form = ApplicationForm()
        
    context = {
        'form': form,
        'course': course
    }
    return render(request, 'applications/application_form.html', context)

def application_success(request):
    # Сессиядан маалыматтарды алабыз
    student_name = request.session.get('student_name', 'Мен') # Эгер ат жок болсо "Мен" деп коёт
    course_title = request.session.get('course_title', 'сиздин курсуңузга') # Эгер курс жок болсо

    # --- УШУЛ ЖЕРГЕ СИЗДИН WHATSAPP НОМЕРИҢИЗДИ ЖАЗЫҢЫЗ ---
    # Өлкөнүн коду менен, бирок "+" белгиси жок. Мисалы: 996555123456
    admin_phone = "996555123456" 
    
    # Билдирменин текстин даярдайбыз
    text = f"Саламатсызбы! {student_name}, '{course_title}' курсуна жазылдым. Сураныч, мага толук маалымат берип коёсузбу."
    
    # Шилтемени түзөбүз
    whatsapp_url = f"https://wa.me/{+996990686854}?text={quote_plus(text)}"
    
    context = {
        'whatsapp_url': whatsapp_url
    }
    
    # Сессияны тазалап коебуз (милдеттүү эмес, бирок жакшы практика)
    if 'student_name' in request.session:
        del request.session['student_name']
    if 'course_title' in request.session:
        del request.session['course_title']

    return render(request, 'applications/application_success.html', context)