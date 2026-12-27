"""Load and validate the project's YAML configuration."""
from pathlib import Path
from typing import Any

import yaml


class ConfigError(ValueError):
    """Raised when project configuration is missing or invalid."""


def load_config(path: str = "config.yaml") -> dict[str, Any]:
    config_path = Path(path)
    if not config_path.is_file():
        raise ConfigError(
            f"Configuration file not found: {config_path}. "
            "Copy config.example.yaml to config.yaml and edit it."
        )

    with config_path.open("r", encoding="utf-8") as file:
        data = yaml.safe_load(file) or {}

    required_sections = ("project", "content", "publishing", "storage")
    missing = [section for section in required_sections if section not in data]
    if missing:
        raise ConfigError(f"Missing configuration sections: {', '.join(missing)}")

    publishing = data["publishing"]
    if publishing.get("privacy_status") not in {"private", "unlisted", "public"}:
        raise ConfigError("publishing.privacy_status must be private, unlisted, or public")

    if publishing.get("privacy_status") == "public":
        raise ConfigError("Public publishing is disabled in the initial project stage")

    if not publishing.get("require_human_review", True):
        raise ConfigError("Human review must remain enabled during the initial project stage")

    return data
