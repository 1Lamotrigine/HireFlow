from django.db import migrations, models


class Migration(migrations.Migration):
    """
    saved_vacancies вынесен в отдельную миграцию: CandidateProfile (accounts)
    ссылается на Vacancy (vacancies), а Vacancy, в свою очередь, ссылается на
    EmployerProfile (accounts) — прямая циклическая зависимость между
    приложениями на уровне "изначального" CreateModel невозможна, поэтому
    M2M-поле добавляется уже после того, как обе модели существуют.
    """

    dependencies = [
        ('accounts', '0001_initial'),
        ('vacancies', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='candidateprofile',
            name='saved_vacancies',
            field=models.ManyToManyField(blank=True, related_name='saved_by', to='vacancies.vacancy'),
        ),
    ]
