import os

import pytest


@pytest.fixture(scope="session")
def global_random_seed() -> int:
    return int(os.environ.get("erasplit_SEED", "42"))