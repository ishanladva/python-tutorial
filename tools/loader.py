"""Load a learner's file, or the official solution, for a test file.

Every topic has a file called ``exercises.py``. Because the names are the
same, a normal ``import exercises`` would always find the first one. This
helper loads the file by its path, so each topic gets its own module.

Set the environment variable ``USE_SOLUTIONS=1`` to test the official
solutions instead of the learner's work.
"""

import importlib.util
import os
import sys
from pathlib import Path
from types import ModuleType


def using_solutions() -> bool:
    """Return True when the tests should check the official solutions."""
    return os.environ.get("USE_SOLUTIONS") == "1"


def load(
    test_file: str,
    learner: str = "exercises.py",
    solution: str = "solutions/solutions.py",
) -> ModuleType:
    """Load the learner file or the solution file next to ``test_file``."""
    folder = Path(test_file).resolve().parent
    target = folder / (solution if using_solutions() else learner)
    name = f"{folder.parent.name}_{folder.name}_{target.stem}"
    spec = importlib.util.spec_from_file_location(name, target)
    if spec is None or spec.loader is None:
        raise ImportError(f"Cannot load {target}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module
