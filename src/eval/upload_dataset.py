"""
Скрипт для загрузки локального JSONL-датасета в Langfuse.

Все настройки задаются через константы в начале файла.
Использование:
  uv run python -m src.eval.upload_dataset
"""

from __future__ import annotations

import json
import logging
import sys
from pathlib import Path

from langfuse import Langfuse
from src.config import config

# Настройки датасета
FILE_PATH = Path("data/eval/eval_dataset.jsonl")
DATASET_NAME = "vtm_loremaster_eval"
DESCRIPTION = "Оценочный датасет для VTM Loremaster"

# Настройка логирования
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)


def load_dataset_items(file_path: Path) -> list[dict]:
    """Загружает элементы датасета из JSONL файла."""
    if not file_path.is_file():
        raise FileNotFoundError(f"Файл не найден: {file_path}")

    items = []
    with open(file_path, encoding="utf-8") as f:
        for line_num, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            try:
                item = json.loads(line)
                if "input" not in item and "question" not in item:
                    logger.warning(
                        f"Строка {line_num} пропущена: отсутствует поле 'input' или 'question'"
                    )
                    continue
                items.append(item)
            except json.JSONDecodeError as e:
                logger.error(f"Ошибка декодирования JSON в строке {line_num}: {e}")
                raise

    return items


def upload_to_langfuse(
    file_path: Path,
    dataset_name: str,
    description: str | None = None,
) -> None:
    """Загружает элементы датасета в Langfuse."""
    # Загружаем элементы из файла
    items = load_dataset_items(file_path)
    logger.info(f"Загружено {len(items)} элементов из файла {file_path}")

    # Инициализируем клиент Langfuse
    logger.info("Подключение к Langfuse...")
    langfuse = Langfuse(
        public_key=config.LANGFUSE_PUBLIC_KEY.get_secret_value(),
        secret_key=config.LANGFUSE_SECRET_KEY.get_secret_value(),
        base_url=config.LANGFUSE_BASE_URL.strip(),
    )

    # Проверяем аутентификацию
    if not langfuse.auth_check():
        logger.error("Ошибка аутентификации в Langfuse. Проверьте ключи в файле .env.")
        sys.exit(1)
    logger.info("Успешная аутентификация в Langfuse!")

    # Создаем или получаем датасет
    logger.info(f"Создание/получение датасета '{dataset_name}'...")
    langfuse.create_dataset(
        name=dataset_name,
        description=description or f"Загружено из файла {file_path.name}",
        metadata={"source_file": file_path.name},
    )

    # Загружаем элементы
    logger.info(f"Начало загрузки элементов в датасет '{dataset_name}'...")
    uploaded_count = 0

    for idx, item in enumerate(items, 1):
        item_id = item.get("id")
        # Если ID нет в файле, генерируем на основе индекса
        if not item_id:
            item_id = f"item_{idx}"

        question = (item.get("input") or item.get("question") or "").strip()
        expected_facts = item.get("expected_output") or item.get("expected_facts") or []

        # Собираем метаданные (все поля, кроме основных)
        if "metadata" in item and isinstance(item["metadata"], dict):
            metadata = item["metadata"]
        else:
            metadata = {
                k: v
                for k, v in item.items()
                if k not in ("id", "question", "input", "expected_facts", "expected_output")
            }

        try:
            # create_dataset_item делает upsert, если передан id
            langfuse.create_dataset_item(
                dataset_name=dataset_name,
                id=item_id,
                input=question,
                expected_output=expected_facts,
                metadata=metadata,
            )
            uploaded_count += 1
            if idx % 10 == 0 or idx == len(items):
                logger.info(f"Прогресс: {idx}/{len(items)} элементов обработано")
        except Exception as e:
            logger.error(f"Ошибка при загрузке элемента {item_id}: {e}")

    # Принудительно отправляем все события
    langfuse.flush()
    logger.info(f"Успешно загружено/обновлено элементов: {uploaded_count} из {len(items)}")


def main() -> None:
    try:
        upload_to_langfuse(
            file_path=FILE_PATH,
            dataset_name=DATASET_NAME,
            description=DESCRIPTION,
        )
    except Exception as e:
        logger.error(f"Произошла ошибка во время выполнения скрипта: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
