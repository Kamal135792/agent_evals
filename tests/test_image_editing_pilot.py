import subprocess
import sys
from pathlib import Path

SCRIPT = Path(__file__).parents[1] / "experiments" / "image_editing_baseline" / "pilot.py"


def test_pilot_cli_has_commands() -> None:
    result = subprocess.run([sys.executable, str(SCRIPT), "--help"], capture_output=True, text=True)
    assert result.returncode == 0
    assert "prepare" in result.stdout
    assert "summarize" in result.stdout
