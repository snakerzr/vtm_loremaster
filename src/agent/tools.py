"""Factory for dynamic knowledge-base tools used by experts."""

from __future__ import annotations

from langchain_core.tools import BaseTool, tool
from pydantic import BaseModel, Field


def create_read_tool(available_files: dict[str, str]) -> BaseTool:
    """
    Create a `read_document` tool with a fixed Enum of available files.

    available_files is a dict {document_id: full_filepath}.
    Dynamically builds a Pydantic args schema so the LLM only sees documents
    allowed for this expert.
    """
    if not available_files:
        raise ValueError("Cannot create read tool: available files list is empty.")

    enum_values = list(available_files.keys())

    class ReadDocumentSchema(BaseModel):
        document_id: str = Field(
            description="Unique document (file) identifier",
            json_schema_extra={"enum": enum_values},
        )

    @tool("read_document", args_schema=ReadDocumentSchema)
    def read_document(document_id: str) -> str:
        """
        Use this tool to read the full text of a knowledge-base document.
        You may only request documents whose IDs appear in the parameter enum.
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
