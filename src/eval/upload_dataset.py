"""
Upload a local JSONL dataset to Langfuse.

All settings are defined as constants at the beginning of the file.
Usage:
  uv run python -m src.eval.upload_dataset
"""

from __future__ import annotations

import json
import logging
import sys
from pathlib import Path

from langfuse import Langfuse
from src.config import config

# Dataset settings
FILE_PATH = Path("data/eval/eval_dataset.jsonl")
DATASET_NAME = "vtm_loremaster_eval"
DESCRIPTION = "Evaluation dataset for VTM Loremaster"

# Logging configuration
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)


def load_dataset_items(file_path: Path) -> list[dict]:
    """Load dataset items from a JSONL file."""
    if not file_path.is_file():
        raise FileNotFoundError(f"File not found: {file_path}")

    items = []
    with open(file_path, encoding="utf-8") as f:
        for line_num, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            try:
                item = json.loads(line)
                if "input" not in item and "question" not in item:
                    logger.warning(f"Skipping line {line_num}: missing 'input' or 'question' field")
                    continue
                items.append(item)
            except json.JSONDecodeError as e:
                logger.error(f"JSON decoding error on line {line_num}: {e}")
                raise

    return items


def upload_to_langfuse(
    file_path: Path,
    dataset_name: str,
    description: str | None = None,
) -> None:
    """Upload dataset items to Langfuse."""
    # Load items from the file
    items = load_dataset_items(file_path)
    logger.info(f"Loaded {len(items)} items from {file_path}")

    # Initialize the Langfuse client
    logger.info("Connecting to Langfuse...")
    langfuse = Langfuse(
        public_key=config.LANGFUSE_PUBLIC_KEY.get_secret_value(),
        secret_key=config.LANGFUSE_SECRET_KEY.get_secret_value(),
        base_url=config.LANGFUSE_BASE_URL.strip(),
    )

    # Verify authentication
    if not langfuse.auth_check():
        logger.error("Langfuse authentication failed. Check the keys in the .env file.")
        sys.exit(1)
    logger.info("Successfully authenticated with Langfuse.")

    # Create or retrieve the dataset
    logger.info(f"Creating or retrieving dataset '{dataset_name}'...")
    langfuse.create_dataset(
        name=dataset_name,
        description=description or f"Uploaded from {file_path.name}",
        metadata={"source_file": file_path.name},
    )

    # Upload items
    logger.info(f"Uploading items to dataset '{dataset_name}'...")
    uploaded_count = 0

    for idx, item in enumerate(items, 1):
        item_id = item.get("id")
        # If the file does not provide an ID, generate one from the index
        if not item_id:
            item_id = f"item_{idx}"

        question = (item.get("input") or item.get("question") or "").strip()
        expected_facts = item.get("expected_output") or item.get("expected_facts") or []

        # Collect metadata (all fields except the primary fields)
        if "metadata" in item and isinstance(item["metadata"], dict):
            metadata = item["metadata"]
        else:
            metadata = {
                k: v
                for k, v in item.items()
                if k not in ("id", "question", "input", "expected_facts", "expected_output")
            }

        try:
            # create_dataset_item performs an upsert when an ID is provided
            langfuse.create_dataset_item(
                dataset_name=dataset_name,
                id=item_id,
                input=question,
                expected_output=expected_facts,
                metadata=metadata,
            )
            uploaded_count += 1
            if idx % 10 == 0 or idx == len(items):
                logger.info(f"Progress: {idx}/{len(items)} items processed")
        except Exception as e:
            logger.error(f"Error uploading item {item_id}: {e}")

    # Flush all pending events
    langfuse.flush()
    logger.info(f"Successfully uploaded or updated {uploaded_count} of {len(items)} items")


def main() -> None:
    try:
        upload_to_langfuse(
            file_path=FILE_PATH,
            dataset_name=DATASET_NAME,
            description=DESCRIPTION,
        )
    except Exception as e:
        logger.error(f"An error occurred while running the script: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
