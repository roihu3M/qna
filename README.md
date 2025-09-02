# QnA приложение
Руководство по запуску:

1. Отредактируйте docker-compose.yml и qnaservice/settings.py, установите желаемые IP, название БД, логин и пароль для подключения к ней

2. В терминале перейдите в корневую директорию приложения и запустите docker-compose:
```sh
docker-compose up
```
3. Выполните миграции:
```sh
docker-compose run django python manage.py migrate
```
