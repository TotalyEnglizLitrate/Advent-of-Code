#!/usr/bin/env python3
"""Create and run solutions in src/<year>/day_<day>/, in Python or Rust."""

import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LANGS = {"py": "soln.py", "rs": "soln.rs"}
TEMPLATES = {
    "py": 'data = open("input").read().strip()\n',
    "rs": """fn main() {
    let data = std::fs::read_to_string("input").expect("missing input file");
    let data = data.trim();
    println!("{}", data.len());
}
""",
}


def register_bin(year: int, day: int) -> str:
    """Make sure Cargo.toml has a [[bin]] for this day and return its name."""
    name = f"y{year}d{day}"
    manifest = ROOT / "Cargo.toml"
    if f'name = "{name}"' not in manifest.read_text():
        with manifest.open("a") as f:
            f.write(f'\n[[bin]]\nname = "{name}"\npath = "src/{year}/day_{day}/soln.rs"\n')
    return name


def new(day_dir: Path, args: argparse.Namespace) -> None:
    lang = args.lang or "py"
    source = day_dir / LANGS[lang]
    if source.exists():
        sys.exit(f"{source.relative_to(ROOT)} already exists")
    day_dir.mkdir(parents=True, exist_ok=True)
    source.write_text(TEMPLATES[lang])
    (day_dir / "input").touch()
    if lang == "rs":
        register_bin(args.year, args.day)
    print(f"Created {source.relative_to(ROOT)}")


def run(day_dir: Path, args: argparse.Namespace) -> None:
    found = [lang for lang, file in LANGS.items() if (day_dir / file).exists()]
    if args.lang:
        found = [lang for lang in found if lang == args.lang]
    if not found:
        sys.exit(f"No solution found in {day_dir.relative_to(ROOT)}")
    if len(found) > 1:
        sys.exit("Both Python and Rust solutions exist: pass py or rs")

    if found == ["py"]:
        command = ["uv", "run", "--project", str(ROOT), "python", "soln.py"]
    else:
        name = register_bin(args.year, args.day)
        command = ["cargo", "run", "--release", "--quiet",
                   "--manifest-path", str(ROOT / "Cargo.toml"), "--bin", name]

    input_file = day_dir / ("test_input" if args.test else "input")
    if not input_file.exists():
        sys.exit(f"Missing {input_file.relative_to(ROOT)}")
    # Run inside the day folder, with the input also available on stdin.
    with input_file.open() as stdin:
        sys.exit(subprocess.run(command, cwd=day_dir, stdin=stdin).returncode)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["new", "run"])
    parser.add_argument("year", type=int)
    parser.add_argument("day", type=int)
    parser.add_argument("lang", nargs="?", choices=LANGS)
    parser.add_argument("-t", "--test", action="store_true",
                        help="feed test_input on stdin instead of input")
    args = parser.parse_args()
    day_dir = ROOT / "src" / str(args.year) / f"day_{args.day}"
    {"new": new, "run": run}[args.command](day_dir, args)


if __name__ == "__main__":
    main()
