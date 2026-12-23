import re

from build_buddy import __version__, main


def test_version_is_semver() -> None:
    assert re.fullmatch(r"\d+\.\d+\.\d+", __version__)


def test_main_prints_version(capsys) -> None:
    main()
    captured = capsys.readouterr()
    assert captured.out.strip() == f"build-buddy {__version__}"
