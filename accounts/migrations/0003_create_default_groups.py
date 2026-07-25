from django.db import migrations


def create_groups(apps, schema_editor):
    Group = apps.get_model('auth', 'Group')
    Group.objects.get_or_create(name='Candidates')
    Group.objects.get_or_create(name='Employers')


def remove_groups(apps, schema_editor):
    Group = apps.get_model('auth', 'Group')
    Group.objects.filter(name__in=['Candidates', 'Employers']).delete()


class Migration(migrations.Migration):
    """
    Группы Candidates/Employers должны существовать до первой регистрации
    (см. RegisterView) — вместо ручного создания в admin делаем это
    data-миграцией, она применяется автоматически вместе с `migrate`.
    """

    dependencies = [
        ('accounts', '0002_candidateprofile_saved_vacancies'),
    ]

    operations = [
        migrations.RunPython(create_groups, remove_groups),
    ]
