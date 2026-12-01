import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import make_pages  # noqa: E402


def test_person_pages_match_index():
    html = (make_pages.DOCS / "index.html").read_text(encoding="utf-8")
    for who, name in make_pages.PEOPLE.items():
        built = (make_pages.DOCS / f"{who}.html").read_text(encoding="utf-8")
        assert built == make_pages.page(who, name, html), "run: python3 tools/make_pages.py"
