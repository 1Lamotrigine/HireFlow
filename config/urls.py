"""
URL configuration for job_board project.

Каждое приложение подключается на "" (без общего префикса): полные пути
уже прописаны внутри urls.py каждого приложения — так удобнее держать
дашборд-урлы (/dashboard/...) рядом с "родными" урлами вакансий/откликов,
не разбивая их между include()'ами с разными префиксами.
"""
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('vacancies.urls')),
    path('', include('accounts.urls')),
    path('', include('applications.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
