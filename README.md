# Электронный журнал

## Запуск

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Настройки `DJANGO_SECRET_KEY`, `DJANGO_DEBUG` и `DJANGO_ALLOWED_HOSTS` читаются из `.env`. Для нового окружения скопируйте `.env.example` в `.env` и задайте собственный секретный ключ.

## Пользователи и группы

Откройте `/admin/`, создайте две учетные записи преподавателей и три учетные записи студентов. У преподавателей назначьте группу `Teacher`. Студентам назначьте группу `Student` и создайте профиль `Student` с учебной группой. Группы `Teacher` и `Student` создаются миграцией.

## API

- `GET /api/grades/`: оценки преподавателя или только оценки вошедшего студента.
- `POST /api/grades/`: доступен участникам `Teacher`; значение оценки должно быть от 1 до 5.
- `GET /api/grades/average/`: средний балл по предметам в области видимости пользователя.

Для отката и повторного применения миграции групп выполните `python manage.py migrate journal 0001`, затем `python manage.py migrate journal`.