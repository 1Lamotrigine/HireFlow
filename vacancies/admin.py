from django.contrib import admin

from .models import Vacancy


@admin.register(Vacancy)
class VacancyAdmin(admin.ModelAdmin):
    list_display = ('title', 'employer', 'employment_type', 'is_active', 'created_at')
    list_filter = ('is_active', 'employment_type', 'city')
    search_fields = ('title', 'description')
    actions = ['deactivate_vacancies']

    @admin.action(description='Скрыть выбранные вакансии')
    def deactivate_vacancies(self, request, queryset):
        queryset.update(is_active=False)
