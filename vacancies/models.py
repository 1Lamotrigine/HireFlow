from uuid import uuid4

from django.db import models
from django.urls import reverse
from django.utils.text import slugify


class EmploymentType(models.TextChoices):
    FULL_TIME = 'full_time', 'Полная занятость'
    PART_TIME = 'part_time', 'Частичная занятость'
    REMOTE = 'remote', 'Удалённо'
    INTERNSHIP = 'internship', 'Стажировка'


class Vacancy(models.Model):
    employer = models.ForeignKey('accounts.EmployerProfile', on_delete=models.CASCADE, related_name='vacancies')
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    description = models.TextField()
    requirements = models.TextField(blank=True)
    city = models.CharField(max_length=100, blank=True)
    employment_type = models.CharField(max_length=20, choices=EmploymentType.choices, default=EmploymentType.FULL_TIME)
    salary_from = models.PositiveIntegerField(null=True, blank=True)
    salary_to = models.PositiveIntegerField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'вакансия'
        verbose_name_plural = 'вакансии'

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(f"{self.title}-{uuid4().hex[:6]}")
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('vacancies:detail', kwargs={'slug': self.slug})

    def __str__(self):
        return self.title
