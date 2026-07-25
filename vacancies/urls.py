from django.urls import path

from . import views

app_name = 'vacancies'

urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('vacancies/', views.VacancyListView.as_view(), name='list'),
    path('vacancies/<slug:slug>/', views.VacancyDetailView.as_view(), name='detail'),
    path('vacancies/<slug:slug>/save/', views.ToggleSaveVacancyView.as_view(), name='toggle_save'),
    path('companies/<slug:slug>/', views.CompanyDetailView.as_view(), name='company_detail'),

    path('dashboard/saved/', views.SavedVacanciesView.as_view(), name='saved_list'),

    path('dashboard/employer/vacancies/', views.EmployerVacancyListView.as_view(), name='employer_list'),
    path('dashboard/employer/vacancies/create/', views.VacancyCreateView.as_view(), name='employer_create'),
    path('dashboard/employer/vacancies/<int:pk>/edit/', views.VacancyUpdateView.as_view(), name='employer_update'),
    path('dashboard/employer/vacancies/<int:pk>/delete/', views.VacancyDeleteView.as_view(), name='employer_delete'),
]
