"""Check the replacement and preservation of the rest of the README."""

import re
from pathlib import Path

ORIGINAL_README = Path("/opt/original_README.md")


def test_readme_has_only_the_requested_replacements() -> None:
    readme = Path("/app/README.md")
    assert readme.is_file(), "Keep the README at /app/README.md"
    expected = re.sub(rb"\bsmall\b", b"simple", ORIGINAL_README.read_bytes())
    assert readme.read_bytes() == expected
