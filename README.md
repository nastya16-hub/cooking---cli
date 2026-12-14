# CookingCLI

**CookingCLI** — консольное приложение на Python для обработки ингредиентов с помощью последовательности операций.

## Возможности

- Нарезка ингредиентов с заданной толщиной.
- Маринование в выбранном соусе.
- Нагрев до заданной температуры.
- Последовательная обработка ингредиентов через конвейер.
- Подсчёт вызовов функций.
- Логирование операций.
- Повторный запуск функций при возникновении ошибок.
- Чтение входных данных и сохранение результата в файлы.

## Структура проекта

```text
cooking - cli/
├── data/
│   ├── input.txt
│   ├── output.txt
│   └── app.log
├── examples/
│   └── demo_usage.sh
├── src/
│   └── cookingcli/
│       ├── factories/
│       ├── decorators/
│       ├── analyzers/
│       └── pipeline/
├── tests/
│   ├── test_factories.py
│   ├── test_decorators.py
│   ├── test_analyzers.py
│   └── test_pipeline.py
├── main.py
├── README.md
├── LICENSE
├── requirements.txt
└── .gitignore
```

## Требования

- Python 3.10 или новее.
- Дополнительные библиотеки не требуются.

## Запуск

В PowerShell из корневой папки проекта выполни:

```powershell
$env:PYTHONPATH="src"
python main.py
```

## Параметры командной строки

| Параметр | Описание | Значение по умолчанию |
|---|---|---|
| `--input` | Входной файл | `data/input.txt` |
| `--output` | Выходной файл | `data/output.txt` |
| `--thickness` | Толщина нарезки | `2.0` |
| `--sauce` | Соус для маринования | `соевый соус` |
| `--temperature` | Температура нагрева | `180` |

Пример запуска с параметрами:

```powershell
python main.py --input data/input.txt --output data/output.txt --thickness 3 --sauce "терияки" --temperature 200
```

## Запуск тестов

```powershell
$env:PYTHONPATH="src"
python -m unittest discover tests -v
```

## Лицензия

Проект распространяется под лицензией MIT. Подробности находятся в файле `LICENSE`.

## Архитектура проекта

- `factories` — создание операций обработки ингредиентов.
- `decorators` — декораторы для подсчёта вызовов, логирования и повторных попыток.
- `analyzers` — класс `Recipe` для работы с рецептом.
- `pipeline` — последовательная обработка ингредиентов.