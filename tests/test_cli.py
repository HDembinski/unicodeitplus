from unicodeitplus.cli import main
import sys
import io

def test_cli(capsys):
    sys.argv = ["prog", "foo $x^3$", "bar"]
    assert main() == 0
    out, err = capsys.readouterr()
    assert out == "foo 𝑥³ bar\n"
    assert err == ""

def test_cli_stdin(capsys, monkeypatch):
    sys.argv = ["prog"]
    monkeypatch.setattr("sys.stdin", io.StringIO("foo $x^3$\nbar $y$\n"))
    monkeypatch.setattr("sys.stdin.isatty", lambda: False)
    assert main() == 0
    out, err = capsys.readouterr()
    assert out == "foo 𝑥³\nbar 𝑦\n"
    assert err == ""
