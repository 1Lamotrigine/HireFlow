from django.urls import path

from . import views

app_name = 'applications'

urlpatterns = [
    path('vacancies/<slug:slug>/apply/', views.ApplicationCreateView.as_view(), name='apply'),
    path('dashboard/applications/', views.MyApplicationsView.as_view(), name='my_applications'),
    path(
        'dashboard/employer/vacancies/<int:pk>/applications/',
        views.VacancyApplicationsView.as_view(),
        name='vacancy_applications',
    ),
    path(
        'dashboard/employer/applications/<int:pk>/status/',
        views.UpdateApplicationStatusView.as_view(),
        name='update_status',
    ),
]
