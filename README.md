# PY → APK Builder

Приложение Android для отправки Python/Kivy-кода в GitHub Actions и получения APK.

## Как пользоваться

1. Создай fine-grained GitHub Personal Access Token для репозитория `uyura2013-svg/pyconventor`.
2. Выдай разрешение **Contents: Read and write**. Доступ Actions нужен для ручного запуска workflow, но здесь сборка стартует автоматически от push.
3. Открой приложение, вставь token и свой Kivy-код.
4. Нажми **СОБРАТЬ APK**. Приложение обновит `main.py` в репозитории. Push автоматически запускает GitHub Actions.
5. Нажми «Открыть сборки GitHub», выбери последний запуск и скачай artifact `python-android-apk` после успешной сборки.

Token используется только в оперативной памяти приложения и не записывается в файл или репозиторий. Не передавай его другим людям. Если token скомпрометирован, отзови его в GitHub Settings → Developer settings.

## Требования к коду

Нужен код Android-приложения с интерфейсом **Kivy**. Обычный скрипт для терминала или программа с tkinter не превратится автоматически в Android-приложение. Дополнительные библиотеки нужно добавлять в `requirements` в `buildozer.spec`, если они поддерживаются python-for-android.

Сборка выполняется в облаке GitHub Actions; приложение не компилирует APK локально.
