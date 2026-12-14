# DemoWebShop

UI-тесты [Demo Web Shop](https://demowebshop.tricentis.com/) на Python, Selenium и pytest. Задания 5 и 6.

## Запуск в Windows

Установите Python 3.12 и Chrome. Откройте PowerShell в папке с conftest.py. Для первого запуска нужен интернет, чтобы Selenium Manager подобрал драйвер.

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest -v
```

Отдельный запуск удаления без окна браузера

```powershell
.\.venv\Scripts\python.exe -m pytest tests/test_cart.py::test_remove_from_cart -v --headless
```

## Структура и проверки

- models/user.py хранит модель пользователя. Фикстуры в conftest.py создают уникальные данные и новый браузер для каждого теста.
- pages содержит локаторы и действия. BasePage использует WebDriverWait для поиска, кликов и заполнения полей.
- tests/test_registration.py проверяет текст Your registration completed.
- tests/test_login.py регистрирует отдельного пользователя в фикстуре, выходит из аккаунта и проверяет видимость Log out после входа. Полный прогон создаёт два тестовых аккаунта на сайте.
- tests/test_cart.py проверяет точное название книги Computing and Internet. Для удаления фикстура сама добавляет книгу и проверяет её наличие. После обновления корзины тест проверяет отсутствие книги.

## Публикация через GitHub CLI

Если вы распаковали исходники без истории Git, выполните в папке проекта следующие команды. Вариант с --public открывает доступ всем. Для закрытого репозитория замените его на --private и предоставьте преподавателю доступ отдельно.

```shell
gh auth login
git init -b main
git add .
git commit -m "Demo Web Shop POM tasks 5 and 6"
gh repo create DemoWebShop --public --source=. --remote=origin --push
gh repo view --json url -q .url
```
