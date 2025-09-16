from django import forms
from .models import Application

class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        # Колдонуучуга кайсы талааларды көрсөтөбүз
        fields = ['student_name', 'student_phone']
        # Талаалардын аталышын кыргызчалоо (милдеттүү эмес, бирок жакшы)
        labels = {
            'student_name': 'Сиздин аты-жөнүңүз',
            'student_phone': 'Сиздин телефон номериңиз (мис: 0777123456)',
        }
        # Талаалардын ичине жардамчы тексттерди коюу
        widgets = {
            'student_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Асанов Үсөн'}),
            'student_phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+996...'}),
        }