from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[1] / "scripts" / "validate_repo_state.py"
SPEC = spec_from_file_location("validate_repo_state", MODULE_PATH)
assert SPEC and SPEC.loader
MODULE = module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_empty_like_repo_without_source(tmp_path: Path) -> None:
    (tmp_path / ".gitkeep").write_text("")
    (tmp_path / ".gitignore").write_text("*.pyc\n")
    assert MODULE.has_meaningful_files(tmp_path) is False


def test_repo_with_source_file(tmp_path: Path) -> None:
    pkg = tmp_path / "src"
    pkg.mkdir()
    (pkg / "main.py").write_text("print('ok')\n")
    assert MODULE.has_meaningful_files(tmp_path) is True
