import hashlib
import os
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main import LINE

HERE = os.path.dirname(os.path.abspath(__file__))


def run_once(out_dir):
    env = dict(os.environ, MAKEFUN_OUTPUT_DIR=out_dir)
    result = subprocess.run(
        [sys.executable, "main.py"], capture_output=True, text=True,
        env=env, cwd=HERE,
    )
    assert result.returncode == 0, result.stderr
    with open(os.path.join(out_dir, "entry.txt"), "rb") as fh:
        return result.stdout, fh.read()


def test_line():
    assert LINE.strip() == LINE and "\n" not in LINE
    assert 1 <= len(LINE) <= 159, len(LINE)
    print(len(LINE), "chars:", LINE)


def test_deterministic():
    with tempfile.TemporaryDirectory() as a, tempfile.TemporaryDirectory() as b:
        out_a, file_a = run_once(a)
        out_b, file_b = run_once(b)
    assert out_a == out_b and file_a == file_b, "output must be byte-identical"
    assert file_a.decode("utf-8").strip() == LINE
    print("sha256:", hashlib.sha256(file_a).hexdigest())


if __name__ == "__main__":
    test_line()
    test_deterministic()
    print("OK")
