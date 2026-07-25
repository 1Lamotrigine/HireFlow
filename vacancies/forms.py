from django import forms

from .models import EmploymentType, Vacancy

TAILWIND_INPUT = 'w-full rounded-lg border-gray-300 shadow-sm focus:border-indigo-500 focus:ring-indigo-500'


class VacancyForm(forms.ModelForm):
    class Meta:
        model = Vacancy
        fields = ['title', 'description', 'requirements', 'city', 'employment_type', 'salary_from', 'salary_to']
        widgets = {
            'title': forms.TextInput(attrs={'class': TAILWIND_INPUT}),
            'description': forms.Textarea(attrs={'class': TAILWIND_INPUT, 'rows': 5}),
            'requirements': forms.Textarea(attrs={'class': TAILWIND_INPUT, 'rows': 3}),
            'city': forms.TextInput(attrs={'class': TAILWIND_INPUT}),
            'employment_type': forms.Select(attrs={'class': TAILWIND_INPUT}),
            'salary_from': forms.NumberInput(attrs={'class': TAILWIND_INPUT}),
            'salary_to': forms.NumberInput(attrs={'class': TAILWIND_INPUT}),
        }

    def clean(self):
        cleaned = super().clean()
        salary_from, salary_to = cleaned.get('salary_from'), cleaned.get('salary_to')
        if salary_from and salary_to and salary_from > salary_to:
            raise forms.ValidationError('«Зарплата от» не может быть больше «Зарплата до»')
        return cleaned


class VacancyFilterForm(forms.Form):
    q = forms.CharField(
        required=False,
        label='Поиск',
        widget=forms.TextInput(attrs={'class': TAILWIND_INPUT, 'placeholder': 'Должность...'}),
    )
    city = forms.CharField(required=False, label='Город', widget=forms.TextInput(attrs={'class': TAILWIND_INPUT}))
    employment_type = forms.ChoiceField(
        required=False,
        label='Тип занятости',
        choices=[('', 'Любой')] + EmploymentType.choices,
        widget=forms.Select(attrs={'class': TAILWIND_INPUT}),
    )
    salary_from = forms.IntegerField(
        required=False,
        label='Зарплата от',
        widget=forms.NumberInput(attrs={'class': TAILWIND_INPUT}),
    )
