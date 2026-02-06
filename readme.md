# QR-based Browser Authentication Automation (PoC)

Proof-of-concept проект, демонстрирующий автоматизацию браузера и работу с QR-based authentication flow
с использованием Selenium, remote debugging и обработки QR-кодов.

Проект носит **исследовательский и учебный характер** и предназначен для изучения:
- управления браузером через remote debugging
- автоматизации сложных UI-флоу
- обработки QR-кодов
- взаимодействия с HTTP API

---

Что делает скрипт:

- Запускает браузер Chrome с временным пользовательским профилем
- Подключается к нему через Selenium (remote debugging)
- Открывает страницу авторизации с QR-кодом
- Считывает QR-код с экрана
- Декодирует QR-данные
- Выполняет HTTP-запросы в рамках демонстрационного auth-flow

---
Установка: 
- pip install selenium webdriver-manager pyzbar Pillow

- Ubuntu: sudo apt-get install libzbar0
  macOS: brew install zbar
  Windows: Установите zbar shared library.
---
Запуск (bash)
- export DISCORD_TOKEN="ваш_токен"
- python main.py
---
Технологии:

- Python
- Selenium WebDriver
- Chrome Remote Debugging
- pyzbar (QR decoding)
- Pillow
- HTTP API (urllib)
- Linux / macOS

---

Зачем это может быть полезно:

Проект может быть полезен как пример для:
- автоматизации браузерных сценариев
- тестирования QR-based login flow
- исследований UX и auth-механизмов
- построения инструментов автоматизации без ручного взаимодействия

---

## Ограничения и ответственность

⚠️ Проект **не предназначен** для:
- несанкционированного доступа к аккаунтам
- обхода ограничений сервисов
- использования с чужими учетными данными

Используйте **только с аккаунтами и сервисами, на которые у вас есть разрешение**,
и в соответствии с правилами используемых платформ.

---

## Статус проекта

Proof of Concept / Research project.

