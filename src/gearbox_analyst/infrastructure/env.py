"""Load project .env into process environment."""

from __future__ import annotations

from pathlib import Path

from src.gearbox_analyst.domain.constants import PROJECT_ROOT


def load_project_env(env_path: Path | None = None) -> bool:
    """
    Load ``.env`` from the repository root if present.

    Uses python-dotenv when installed; no-op otherwise.
    """
    path = env_path or (PROJECT_ROOT / ".env")
    if not path.is_file():
        return False

    try:
        from dotenv import load_dotenv
    except ImportError:
        return False

    load_dotenv(path, override=False)
    return True
