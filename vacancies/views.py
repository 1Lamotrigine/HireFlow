from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import CreateView, DeleteView, DetailView, ListView, TemplateView, UpdateView

from accounts.mixins import RoleRequiredMixin
from accounts.models import EmployerProfile

from .forms import VacancyFilterForm, VacancyForm
from .models import EmploymentType, Vacancy


class HomeView(TemplateView):
    template_name = 'vacancies/home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['latest_vacancies'] = Vacancy.objects.filter(is_active=True).select_related('employer')[:6]
        context['employment_type_choices'] = EmploymentType.choices
        return context


class VacancyListView(ListView):
    model = Vacancy
    template_name = 'vacancies/vacancy_list.html'
    context_object_name = 'vacancies'
    paginate_by = 10

    def get_queryset(self):
        queryset = Vacancy.objects.filter(is_active=True).select_related('employer')
        form = VacancyFilterForm(self.request.GET)
        if form.is_valid():
            q = form.cleaned_data.get('q')
            city = form.cleaned_data.get('city')
            employment_type = form.cleaned_data.get('employment_type')
            salary_from = form.cleaned_data.get('salary_from')

            if q:
                queryset = queryset.filter(Q(title__icontains=q) | Q(description__icontains=q))
            if city:
                queryset = queryset.filter(city__icontains=city)
            if employment_type:
                queryset = queryset.filter(employment_type=employment_type)
            if salary_from:
                queryset = queryset.filter(salary_from__gte=salary_from)

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['filter_form'] = VacancyFilterForm(self.request.GET)

        # Пагинация + фильтр вместе: чтобы не терять параметры фильтра на
        # ?page=2, кладём в контекст querystring без "page", а в шаблоне
        # пагинации сами дописываем нужный номер страницы.
        querydict = self.request.GET.copy()
        querydict.pop('page', None)
        context['querystring'] = querydict.urlencode()
        return context


class VacancyDetailView(DetailView):
    model = Vacancy
    template_name = 'vacancies/vacancy_detail.html'
    context_object_name = 'vacancy'

    def get_queryset(self):
        return Vacancy.objects.filter(is_active=True).select_related('employer')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        context['already_applied'] = False
        context['is_saved'] = False
        if user.is_authenticated and user.groups.filter(name='Candidates').exists():
            profile = user.candidate_profile
            context['already_applied'] = self.object.applications.filter(candidate=profile).exists()
            context['is_saved'] = profile.saved_vacancies.filter(pk=self.object.pk).exists()
        return context


class CompanyDetailView(DetailView):
    model = EmployerProfile
    template_name = 'vacancies/company_detail.html'
    context_object_name = 'company'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['vacancies'] = self.object.vacancies.filter(is_active=True)
        return context


class ToggleSaveVacancyView(LoginRequiredMixin, RoleRequiredMixin, View):
    required_group = 'Candidates'

    def post(self, request, slug):
        vacancy = get_object_or_404(Vacancy, slug=slug)
        profile = request.user.candidate_profile
        if profile.saved_vacancies.filter(pk=vacancy.pk).exists():
            profile.saved_vacancies.remove(vacancy)
            messages.info(request, 'Вакансия удалена из избранного')
        else:
            profile.saved_vacancies.add(vacancy)
            messages.success(request, 'Вакансия добавлена в избранное')
        return redirect(vacancy.get_absolute_url())


class SavedVacanciesView(LoginRequiredMixin, RoleRequiredMixin, ListView):
    required_group = 'Candidates'
    template_name = 'vacancies/saved_list.html'
    context_object_name = 'vacancies'

    def get_queryset(self):
        return self.request.user.candidate_profile.saved_vacancies.select_related('employer').all()


class EmployerVacancyListView(LoginRequiredMixin, RoleRequiredMixin, ListView):
    required_group = 'Employers'
    template_name = 'vacancies/employer_vacancy_list.html'
    context_object_name = 'vacancies'

    def get_queryset(self):
        return Vacancy.objects.filter(employer=self.request.user.employer_profile)


class VacancyCreateView(LoginRequiredMixin, RoleRequiredMixin, CreateView):
    required_group = 'Employers'
    model = Vacancy
    form_class = VacancyForm
    template_name = 'vacancies/vacancy_form.html'
    success_url = reverse_lazy('vacancies:employer_list')

    def form_valid(self, form):
        form.instance.employer = self.request.user.employer_profile
        messages.success(self.request, 'Вакансия создана')
        return super().form_valid(form)


class VacancyUpdateView(LoginRequiredMixin, RoleRequiredMixin, UpdateView):
    required_group = 'Employers'
    model = Vacancy
    form_class = VacancyForm
    template_name = 'vacancies/vacancy_form.html'
    success_url = reverse_lazy('vacancies:employer_list')

    def get_queryset(self):
        # Object-level permission: чужой pk должен давать Http404, а не 403 —
        # встроенные Django permissions не per-object "из коробки", поэтому
        # владение проверяется фильтром в самом queryset.
        return Vacancy.objects.filter(employer=self.request.user.employer_profile)

    def form_valid(self, form):
        messages.success(self.request, 'Вакансия обновлена')
        return super().form_valid(form)


class VacancyDeleteView(LoginRequiredMixin, RoleRequiredMixin, DeleteView):
    required_group = 'Employers'
    model = Vacancy
    template_name = 'vacancies/vacancy_confirm_delete.html'
    success_url = reverse_lazy('vacancies:employer_list')

    def get_queryset(self):
        return Vacancy.objects.filter(employer=self.request.user.employer_profile)

    def form_valid(self, form):
        messages.success(self.request, 'Вакансия удалена')
        return super().form_valid(form)
