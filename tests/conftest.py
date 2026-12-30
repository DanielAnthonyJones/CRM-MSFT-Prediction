from pathlib import Path

import pytest
import yaml

PROJECT_ROOT = Path(__file__).resolve().parent.parent


@pytest.fixture(scope="module")
def cfg():
    with open(PROJECT_ROOT / "config.yaml") as f:
        return yaml.safe_load(f)
