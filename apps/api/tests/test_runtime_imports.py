"""The request and worker paths must not need the evaluation-only `anthropic` package."""

import subprocess
import sys

SCRIPT = """
import sys
sys.modules["anthropic"] = None  # any import of it now raises ImportError
import api.main, api.worker, api.processing, api.review  # noqa: F401
"""


def test_runtime_modules_import_without_the_evaluation_dependency() -> None:
    result = subprocess.run(
        [sys.executable, "-c", SCRIPT], capture_output=True, text=True, timeout=60, check=False
    )
    assert result.returncode == 0, result.stderr
