from django.db import models


class ApplicationStatus(models.TextChoices):
    NEW = 'new', 'Новый'
    VIEWED = 'viewed', 'Просмотрен'
    INVITATION = 'invitation', 'Приглашение'
    REJECTED = 'rejected', 'Отказ'


class Application(models.Model):
    vacancy = models.ForeignKey('vacancies.Vacancy', on_delete=models.CASCADE, related_name='applications')
    candidate = models.ForeignKey('accounts.CandidateProfile', on_delete=models.CASCADE, related_name='applications')
    cover_letter = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=ApplicationStatus.choices, default=ApplicationStatus.NEW)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['vacancy', 'candidate'], name='unique_application_per_vacancy')
        ]
        ordering = ['-created_at']
        verbose_name = 'отклик'
        verbose_name_plural = 'отклики'

    def __str__(self):
        return f'{self.candidate} → {self.vacancy}'
