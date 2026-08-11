"""Resolve torch device for local embedding / rerank models."""

from __future__ import annotations

import logging
import os

logger = logging.getLogger(__name__)


def resolve_torch_device(preference: str = "auto") -> str:
    """
    Return ``cuda`` or ``cpu``.

    Preference:
      - ``auto``: CUDA if ``torch.cuda.is_available()``, else CPU
      - ``cuda`` / ``cpu``: force (falls back to CPU if CUDA requested but missing)
      - override via env ``RAG_TORCH_DEVICE``
    """
    env = os.environ.get("RAG_TORCH_DEVICE", "").strip().lower()
    choice = env or preference.strip().lower() or "auto"

    try:
        import torch
    except ImportError:
        logger.warning("torch not installed; using cpu")
        return "cpu"

    cuda_ok = torch.cuda.is_available()
    if choice == "auto":
        device = "cuda" if cuda_ok else "cpu"
    elif choice == "cuda":
        if not cuda_ok:
            logger.warning("RAG_TORCH_DEVICE=cuda but CUDA unavailable; falling back to cpu")
            device = "cpu"
        else:
            device = "cuda"
    else:
        device = "cpu"

    if device == "cuda":
        logger.info("Using CUDA device: %s", torch.cuda.get_device_name(0))
    else:
        logger.info("Using CPU for local models")
    return device
