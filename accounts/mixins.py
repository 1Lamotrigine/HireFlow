from django.contrib.auth.mixins import UserPassesTestMixin


class RoleRequiredMixin(UserPassesTestMixin):
    """
    Пускает только пользователей из указанной группы (required_group).

    Всегда ставится ПОСЛЕ LoginRequiredMixin в списке базовых классов:
    LoginRequiredMixin должен первым отработать dispatch() и отсеять
    анонимов, иначе test_func() ниже упадёт с AttributeError на
    request.user.groups (AnonymousUser не имеет менеджера groups в
    привычном виде для fetch'а из БД).
    """
    required_group = None  # переопределяется во View: 'Employers' или 'Candidates'

    def test_func(self):
        if self.required_group is None:
            raise NotImplementedError('Укажи required_group во View')
        return self.request.user.groups.filter(name=self.required_group).exists()
