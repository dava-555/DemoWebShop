# Demo Web Shop — Selenium и pytest

Четыре UI-теста для https://demowebshop.tricentis.com/. Каждый запускается в своём профиле Chrome. Полный прогон создаёт два тестовых аккаунта с уникальными адресами на example.com. Тест входа регистрирует своего пользователя и выходит перед повторным входом. Тест удаления самостоятельно добавляет книгу и проверяет её наличие.

## Запуск в PowerShell

Установите Python 3.12 и Chrome. Откройте терминал в каталоге с conftest.py. Нужен интернет для магазина и подбора драйвера через Selenium Manager.

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest -v -s
```

Отдельная проверка удаления без окна браузера

```powershell
.\.venv\Scripts\python.exe -m pytest -v -s --headless tests/test_cart.py::TestCart::test_remove_from_cart
```

## Как устроен проект

- В models находится модель пользователя. В pages хранятся локаторы, действия и явные ожидания. Проверки результатов находятся в tests.
- В conftest.py область session задаёт общий журнал, module даёт один слушатель без состояния на модуль, class задаёт название книги для TestCart, function изолирует браузер, аккаунт и подготовку корзины.
- utils/logger_config.py задаёт вывод INFO в консоль и DEBUG в logs. Ключ -s показывает сообщения сразу. utils/selenium_listener.py получает события через EventFiringWebDriver. Значения полей в журнал не записываются.
- При ошибке подготовки (setup) или проверки (call) pytest сохраняет PNG в screenshots, если браузер доступен. Ошибки запуска Chrome и завершения (teardown) остаются без снимка. Не публикуйте снимки с персональными данными.
- Для проверки продолжения временно измените ожидаемый текст регистрации и выполните python -m pytest -v -s tests/test_registration.py tests/test_cart.py в активированном окружении. Проверьте снимок и запуск обоих тестов корзины, затем верните исходный текст. Ключ -x останавливает прогон при первой ошибке, поэтому его использовать не нужно.

## GitHub Actions

При размещении содержимого папки в корне репозитория включите скрытую папку .github. В разделе Actions выберите Demo Web Shop UI → Run workflow. Запуск ручной. Логи и доступные снимки хранятся в ui-results три дня.
