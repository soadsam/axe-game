import argparse
from pathlib import Path
import shutil
import subprocess
import sys

parser = argparse.ArgumentParser(description="Compile the actual source in syntax-only mode; no game launch.")
parser.add_argument("--raylib-include", type=Path, required=True, help="directory containing the installed raylib.h")
parser.add_argument("--compiler", default="g++", help="GCC, Clang, or MSVC cl C++ executable")
args = parser.parse_args()

compiler = shutil.which(args.compiler)
include = args.raylib_include.resolve()
if not compiler:
    sys.exit("BLOCKED: C++ compiler unavailable; provide --compiler.")
if not (include / "raylib.h").is_file():
    sys.exit("BLOCKED: raylib.h unavailable; provide --raylib-include.")
root = Path(__file__).resolve().parents[1]
if Path(compiler).stem.lower() in ("cl", "clang-cl"):
    command = [compiler, "/nologo", "/Zs", "/std:c++14", "/W3", "/I" + str(include), str(root / "axe-game.cpp")]
else:
    command = [compiler, "-fsyntax-only", "-std=c++14", "-Wall", "-I", str(include), str(root / "axe-game.cpp")]
result = subprocess.run(command)
if result.returncode != 0:
    sys.exit(result.returncode)
print("PASS: axe-game.cpp parses against installed raylib.h; link and gameplay remain unverified.")
