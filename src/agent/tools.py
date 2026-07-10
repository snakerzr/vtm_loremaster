"""Фабрика динамических инструментов для экспертов базы знаний."""

from __future__ import annotations

from langchain_core.tools import BaseTool, tool
from pydantic import BaseModel, Field


def create_read_tool(available_files: dict[str, str]) -> BaseTool:
    """
    Создает инструмент `read_document` с жестко заданным Enum доступных файлов.

    available_files - словарь {document_id: full_filepath}.
    Динамически формирует Pydantic-схему аргументов, чтобы LLM видела
    только разрешенные для этого эксперта документы.
    """
    if not available_files:
        raise ValueError("Невозможно создать инструмент чтения: список доступных файлов пуст.")

    enum_values = list(available_files.keys())

    class ReadDocumentSchema(BaseModel):
        document_id: str = Field(
            description="Уникальный идентификатор документа (файла)",
            json_schema_extra={"enum": enum_values},
        )

    @tool("read_document", args_schema=ReadDocumentSchema)
    def read_document(document_id: str) -> str:
        """
        Используй этот инструмент для чтения полного текста документа из базы знаний.
        Ты можешь запрашивать только те документы, ID которых перечислены в параметрах (enum).
        """
        if document_id not in available_files:
            return f"Error: Document with ID '{document_id}' not found."

        filepath = available_files[document_id]

        try:
            with open(filepath, encoding="utf-8") as f:
                return f.read()
        except OSError as e:
            return f"Error reading file {filepath}: {e}"

    return read_document
