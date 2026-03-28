import sys
from pathlib import Path
from unittest import mock

# Mock the git module if not installed
try:
    import git
except ImportError:
    sys.modules['git'] = mock.MagicMock()

# Add scripts/import to sys.path for test imports
scripts_import_path = Path(__file__).parent / "scripts" / "import"
sys.path.append(str(scripts_import_path))
