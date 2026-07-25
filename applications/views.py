from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import get_object_or_404, redirect
from django.utils.functional import cached_property
from django.views import View
from django.views.generic import CreateView, ListView

from accounts.mixins import RoleRequiredMixin
from vacancies.models import Vacancy

from .forms import ApplicationForm
from .models import Application, ApplicationStatus


class ApplicationCreateView(LoginRequiredMixin, RoleRequiredMixin, CreateView):
    required_group = 'Candidates'
    model = Application
    form_class = ApplicationForm
    template_name = 'applications/application_form.html'

    @cached_property
    def vacancy(self):
        # cached_property, а не dispatch(): значение считается лениво, только
        # при первом обращении внутри get_context_data/form_valid — то есть
        # уже ПОСЛЕ того, как LoginRequiredMixin/RoleRequiredMixin пропустили
        # запрос дальше. Если бы вакансия доставалась в dispatch() до
        # super().dispatch(), проверка прав срабатывала бы позже неё.
        return get_object_or_404(Vacancy, slug=self.kwargs['slug'], is_active=True)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['vacancy'] = self.vacancy
        return context

    def form_valid(self, form):
        profile = self.request.user.candidate_profile
        if Application.objects.filter(vacancy=self.vacancy, candidate=profile).exists():
            messages.warning(self.request, 'Вы уже откликались на эту вакансию')
            return redirect(self.vacancy.get_absolute_url())

        form.instance.vacancy = self.vacancy
        form.instance.candidate = profile
        messages.success(self.request, 'Отклик отправлен')
        return super().form_valid(form)

    def get_success_url(self):
        return self.vacancy.get_absolute_url()


class MyApplicationsView(LoginRequiredMixin, RoleRequiredMixin, ListView):
    required_group = 'Candidates'
    template_name = 'applications/my_applications.html'
    context_object_name = 'applications'

    def get_queryset(self):
        return (
            Application.objects
            .filter(candidate=self.request.user.candidate_profile)
            .select_related('vacancy', 'vacancy__employer')
        )


class VacancyApplicationsView(LoginRequiredMixin, RoleRequiredMixin, ListView):
    required_group = 'Employers'
    template_name = 'applications/vacancy_applications.html'
    context_object_name = 'applications'

    @cached_property
    def vacancy(self):
        return get_object_or_404(
            Vacancy, pk=self.kwargs['pk'], employer=self.request.user.employer_profile,
        )

    def get_queryset(self):
        return Application.objects.filter(vacancy=self.vacancy).select_related('candidate', 'candidate__user')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['vacancy'] = self.vacancy
        context['status_choices'] = ApplicationStatus.choices
        return context


class UpdateApplicationStatusView(LoginRequiredMixin, RoleRequiredMixin, View):
    required_group = 'Employers'

    def post(self, request, pk):
        application = get_object_or_404(
            Application, pk=pk, vacancy__employer=request.user.employer_profile,
        )
        new_status = request.POST.get('status')
        if new_status in ApplicationStatus.values:
            application.status = new_status
            application.save(update_fields=['status'])
            messages.success(request, 'Статус отклика обновлён')
        return redirect('applications:vacancy_applications', pk=application.vacancy.pk)
