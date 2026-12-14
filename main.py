"""Главный модуль командной строки CookingCLI."""

import argparse
import logging
import sys
from pathlib import Path

from cookingcli import (
    create_slicer,
    create_marinator,
    create_heater,
    CookingPipeline,
)

def setup_logging(data_dir: Path) -> None:
    """Настраивает запись логов в файл app.log."""
    data_dir.mkdir(parents=True, exist_ok=True)

    logging.basicConfig(
        filename=data_dir / "app.log",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        encoding="utf-8",
        force=True,
    )

def parse_arguments():
    """Создаёт и обрабатывает аргументы командной строки."""
    parser = argparse.ArgumentParser(
        description="Программа для обработки ингредиентов."
    )

    parser.add_argument(
        "--input",
        type=Path,
        default=Path("data/input.txt"),
        help="Путь к входному файлу.",
    )

    parser.add_argument(
        "--output",
        type=Path,
        default=Path("data/output.txt"),
        help="Путь к выходному файлу.",
    )

    parser.add_argument(
        "--thickness",
        type=float,
        default=2.0,
        help="Толщина нарезки в миллиметрах.",
    )

    parser.add_argument(
        "--sauce",
        type=str,
        default="соевый соус",
        help="Название соуса для маринования.",
    )

    parser.add_argument(
        "--temperature",
        type=int,
        default=180,
        help="Температура нагрева в градусах Цельсия.",
    )

    return parser.parse_args()

def main() -> int:
    """Запускает обработку ингредиентов."""
    args = parse_arguments()

    data_dir = Path("data")

    try:
        setup_logging(data_dir)

        if not args.input.exists():
            message = f"Входной файл не найден: {args.input}"
            print(f"Ошибка: {message}", file=sys.stderr)
            logging.error(message)
            return 1

        ingredients = [
            line.strip()
            for line in args.input.read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]

        if not ingredients:
            print("Предупреждение: входной файл пуст.")
            logging.warning("Входной файл пуст.")

        operations = [
            create_slicer(args.thickness),
            create_marinator(args.sauce),
            create_heater(args.temperature),
        ]

        pipeline = CookingPipeline(operations)
        result = pipeline.process(ingredients)

        args.output.parent.mkdir(parents=True, exist_ok=True)

        args.output.write_text(
            "\n".join(result) + ("\n" if result else ""),
            encoding="utf-8",
        )

        print(f"Обработка завершена. Результат сохранён: {args.output}")
        logging.info("Обработка успешно завершена.")

        return 0

    except PermissionError as error:
        message = f"Недостаточно прав для работы с файлом: {error}"
        print(f"Ошибка: {message}", file=sys.stderr)
        logging.error(message)
        return 2

    except OSError as error:
        message = f"Ошибка работы с файлами: {error}"
        print(f"Ошибка: {message}", file=sys.stderr)
        logging.error(message)
        return 2

if __name__ == "__main__":
    sys.exit(main())