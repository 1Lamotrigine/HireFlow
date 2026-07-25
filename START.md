
## 1. Прописываем эти команды, если только распаковали архив:

# 1. Создаем виртуальное окружение
python3 -m venv venv

# 2. Устанавливаем необходимые для проекта зависимости
pip install -r requirements.txt

# 3. Проверяем, что Django не видит ошибок в связях и настройках
python manage.py check

# 4. Применяем миграции (создаст БД и автоматически заполнит группы Candidates/Employers)
python manage.py migrate

# 5. Создаем учетку админа
python manage.py createsuperuser





## 2. Если все зависимости установлены, то запустуть проект можно так:

# 1. Активируем виртуальное окружение
source venv/bin/activate

# 2. Запускаем сервер
python manage.py runserver




