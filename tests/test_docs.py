import re
from pathlib import Path

import pytest


@pytest.mark.parametrize("file", [
    "README.md",
    "research/technical_report.md"
])
def test_links(file):
    p = Path(file)

    for link in re.findall(
        r"\]\(([^)]+)\)",
        p.read_text()
    ):
        if not link.startswith("https://"):
            assert (p.parent/link).exists(), link
