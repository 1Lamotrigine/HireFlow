from django import forms

from .models import Application

TAILWIND_INPUT = 'w-full rounded-lg border-gray-300 shadow-sm focus:border-indigo-500 focus:ring-indigo-500'


class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = ['cover_letter']
        widgets = {
            'cover_letter': forms.Textarea(attrs={
                'class': TAILWIND_INPUT,
                'rows': 5,
                'placeholder': 'Сопроводительное письмо (необязательно)',
            }),
        }
        labels = {
            'cover_letter': 'Сопроводительное письмо',
        }
