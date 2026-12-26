import ast
import os
from pathlib import Path
import runpy
import shutil
import subprocess
import sys


def test_import_uses_bundled_data(tmp_path):
    # A wheel may be unpacked with the generator newer than its output.
    source = Path(__file__).parents[1] / "src" / "unicodeitplus"
    package = shutil.copytree(source, tmp_path / "unicodeitplus")
    data = package / "data.py"
    original = data.read_bytes()
    os.utime(data, (1, 1))

    subprocess.run(
        [
            sys.executable,
            "-c",
            r"import unicodeitplus as u; assert u.replace(r'\infty') == '∞'",
        ],
        cwd=tmp_path,
        timeout=10,
        check=True,
    )
    assert data.read_bytes() == original


def test_bundled_data_is_current(capsys):
    source = Path(__file__).parents[1] / "src" / "unicodeitplus"
    runpy.run_path(str(source / "_make_data.py"), run_name="__main__")
    generated = capsys.readouterr().out
    # Python versions differ in which Unicode characters repr() escapes.
    bundled = (source / "data.py").read_text(encoding="utf-8")
    assert ast.dump(ast.parse(bundled)) == ast.dump(ast.parse(generated))
