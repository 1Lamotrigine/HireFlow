from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.models import Group
from django.urls import reverse_lazy
from django.views.generic import FormView, UpdateView

from .forms import CandidateProfileForm, CompanyForm, RegisterForm
from .mixins import RoleRequiredMixin
from .models import CandidateProfile, EmployerProfile


class RegisterView(FormView):
    """
    Создание User + добавление в нужную Group + создание профиля —
    целиком здесь, без post_save-сигналов (так проще дебажить: весь
    сценарий регистрации виден в одном месте).
    """
    template_name = 'accounts/register.html'
    form_class = RegisterForm
    success_url = reverse_lazy('vacancies:home')

    def form_valid(self, form):
        user = form.save()
        role = form.cleaned_data['role']

        if role == 'employer':
            group, _ = Group.objects.get_or_create(name='Employers')
            user.groups.add(group)
            EmployerProfile.objects.create(
                user=user,
                company_name=form.cleaned_data.get('company_name', ''),
            )
        else:
            group, _ = Group.objects.get_or_create(name='Candidates')
            user.groups.add(group)
            CandidateProfile.objects.create(user=user)

        login(self.request, user)
        messages.success(self.request, 'Регистрация прошла успешно. Добро пожаловать!')
        return super().form_valid(form)


class CandidateProfileUpdateView(LoginRequiredMixin, RoleRequiredMixin, UpdateView):
    required_group = 'Candidates'
    model = CandidateProfile
    form_class = CandidateProfileForm
    template_name = 'accounts/candidate_profile_form.html'
    success_url = reverse_lazy('accounts:candidate_profile')

    def get_object(self, queryset=None):
        return self.request.user.candidate_profile

    def form_valid(self, form):
        messages.success(self.request, 'Профиль обновлён')
        return super().form_valid(form)


class CompanyUpdateView(LoginRequiredMixin, RoleRequiredMixin, UpdateView):
    required_group = 'Employers'
    model = EmployerProfile
    form_class = CompanyForm
    template_name = 'accounts/company_form.html'
    success_url = reverse_lazy('accounts:company_profile')

    def get_object(self, queryset=None):
        return self.request.user.employer_profile

    def form_valid(self, form):
        messages.success(self.request, 'Данные компании обновлены')
        return super().form_valid(form)
