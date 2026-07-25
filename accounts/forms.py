from django import forms
from django.contrib.auth.forms import AuthenticationForm, PasswordResetForm, SetPasswordForm, UserCreationForm
from django.contrib.auth.models import User

from .models import CandidateProfile, EmployerProfile

TAILWIND_INPUT = 'w-full rounded-lg border-gray-300 shadow-sm focus:border-indigo-500 focus:ring-indigo-500'

ROLE_CHOICES = [
    ('candidate', 'Соискатель'),
    ('employer', 'Работодатель'),
]


def _style(form):
    """Проставляет TAILWIND_INPUT всем виджетам формы (кроме чекбоксов)."""
    for field in form.fields.values():
        existing = field.widget.attrs.get('class', '')
        field.widget.attrs['class'] = (existing + ' ' + TAILWIND_INPUT).strip()
    return form


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    role = forms.ChoiceField(choices=ROLE_CHOICES, label='Я хочу зарегистрироваться как')
    company_name = forms.CharField(
        required=False,
        label='Название компании',
        help_text='Обязательно для работодателя — можно будет уточнить позже в профиле компании',
    )

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2', 'role', 'company_name']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _style(self)

    def clean(self):
        cleaned = super().clean()
        role = cleaned.get('role')
        company_name = cleaned.get('company_name')
        if role == 'employer' and not company_name:
            self.add_error('company_name', 'Укажите название компании')
        return cleaned


class StyledAuthenticationForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _style(self)


class StyledPasswordResetForm(PasswordResetForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _style(self)


class StyledSetPasswordForm(SetPasswordForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _style(self)


class CandidateProfileForm(forms.ModelForm):
    class Meta:
        model = CandidateProfile
        fields = ['full_name', 'bio', 'resume']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _style(self)


class CompanyForm(forms.ModelForm):
    class Meta:
        model = EmployerProfile
        fields = ['company_name', 'company_description', 'company_logo', 'website']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _style(self)
