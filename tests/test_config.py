import pytest

from src.config import ConfigError, load_config


def write_config(tmp_path, text):
    path = tmp_path / "config.yaml"
    path.write_text(text, encoding="utf-8")
    return path


def test_loads_valid_unlisted_config(tmp_path):
    path = write_config(
        tmp_path,
        """
project: {}
content: {}
publishing:
  privacy_status: unlisted
  require_human_review: true
storage: {}
""",
    )
    config = load_config(str(path))
    assert config["publishing"]["privacy_status"] == "unlisted"


def test_blocks_public_publishing(tmp_path):
    path = write_config(
        tmp_path,
        """
project: {}
content: {}
publishing:
  privacy_status: public
  require_human_review: true
storage: {}
""",
    )
    with pytest.raises(ConfigError, match="Public publishing is disabled"):
        load_config(str(path))


def test_blocks_disabled_human_review(tmp_path):
    path = write_config(
        tmp_path,
        """
project: {}
content: {}
publishing:
  privacy_status: unlisted
  require_human_review: false
storage: {}
""",
    )
    with pytest.raises(ConfigError, match="Human review must remain enabled"):
        load_config(str(path))
