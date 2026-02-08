#!/usr/bin/env python3
"""Generate a README.md by analyzing a project directory."""

import json
import os
import sys
from pathlib import Path

EXT_MAP = {
    ".py": "python", ".js": "javascript", ".jsx": "javascript", ".mjs": "javascript",
    ".ts": "typescript", ".tsx": "typescript", ".go": "go", ".rs": "rust",
    ".java": "java", ".rb": "ruby", ".php": "php", ".c": "c", ".h": "c",
    ".cpp": "cpp", ".cc": "cpp", ".cs": "csharp", ".swift": "swift",
    ".kt": "kotlin", ".sh": "shell",
}

SKIP_EXTS = {".md", ".txt", ".json", ".yaml", ".yml", ".toml", ".xml", ".html", ".css", ".lock", ".svg", ".png", ".jpg", ".gif"}

SKIP_DIRS = {".git", "node_modules", "vendor", "__pycache__", "target", "dist", "build", ".next", ".cache", "venv", ".venv"}

BUILD_MAP = [
    ("package.json", "npm"),
    ("Cargo.toml", "cargo"),
    ("go.mod", "go-mod"),
    ("pyproject.toml", "pip"),
    ("setup.py", "pip"),
    ("requirements.txt", "pip"),
    ("Gemfile", "bundler"),
    ("pom.xml", "maven"),
    ("build.gradle", "gradle"),
    ("build.gradle.kts", "gradle"),
    ("CMakeLists.txt", "cmake"),
    ("Makefile", "make"),
    ("composer.json", "composer"),
]

INSTALL_CMDS = {
    "npm": "npm install",
    "cargo": "cargo build",
    "go-mod": "go build ./...",
    "pip": "pip install -r requirements.txt",
    "bundler": "bundle install",
    "maven": "mvn install",
    "gradle": "gradle build",
    "cmake": "mkdir build && cd build && cmake .. && make",
    "make": "make",
    "composer": "composer install",
}

RUN_CMDS = {
    "npm": "npm start",
    "cargo": "cargo run",
    "go-mod": "go run .",
    "pip": "python main.py",
    "bundler": "bundle exec ruby main.rb",
    "maven": "mvn exec:java",
    "gradle": "gradle run",
    "make": "make run",
}

TEST_CMDS = {
    "npm": "npm test",
    "cargo": "cargo test",
    "go-mod": "go test ./...",
    "pip": "pytest",
    "bundler": "bundle exec rspec",
    "maven": "mvn test",
    "gradle": "gradle test",
}


def detect_language(project_dir: Path) -> str:
    counts: dict[str, int] = {}
    for root, dirs, files in os.walk(project_dir):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for f in files:
            ext = Path(f).suffix.lower()
            if ext in SKIP_EXTS or ext not in EXT_MAP:
                continue
            lang = EXT_MAP[ext]
            counts[lang] = counts.get(lang, 0) + 1
    if not counts:
        return "unknown"
    return max(counts, key=counts.get)


def detect_build(project_dir: Path) -> str:
    for filename, system in BUILD_MAP:
        if (project_dir / filename).exists():
            return system
    return "none"


def build_tree(project_dir: Path, max_depth: int) -> str:
    lines = [project_dir.name + "/"]

    def walk(path: Path, prefix: str, depth: int):
        if depth >= max_depth:
            return
        entries = sorted(path.iterdir(), key=lambda p: (not p.is_dir(), p.name))
        entries = [e for e in entries if e.name not in SKIP_DIRS and not e.name.startswith(".")]
        for entry in entries:
            name = entry.name + ("/" if entry.is_dir() else "")
            lines.append(f"{prefix}{name}")
            if entry.is_dir():
                walk(entry, prefix + "  ", depth + 1)

    walk(project_dir, "  ", 0)
    return "\n".join(lines)


def generate_markdown(name: str, lang: str, build: str, tree: str) -> str:
    install = INSTALL_CMDS.get(build, "# See project documentation")
    run = RUN_CMDS.get(build, "# See project documentation")
    test = TEST_CMDS.get(build, "")

    sections = [
        f"# {name}\n",
        f"A {lang} project using {build}.\n",
        "## Getting Started\n",
        "### Prerequisites\n",
        f"- {lang.capitalize()} runtime installed\n",
        "### Installation\n",
        "```bash",
        "git clone <repository-url>",
        f"cd {name}",
        install,
        "```\n",
        "### Usage\n",
        "```bash",
        run,
        "```\n",
        "## Project Structure\n",
        "```",
        tree,
        "```\n",
    ]

    if test:
        sections.extend([
            "## Testing\n",
            "```bash",
            test,
            "```\n",
        ])

    sections.append("## License\n")
    sections.append("See LICENSE file for details.\n")

    return "\n".join(sections)


def generate_json(name: str, lang: str, build: str, tree: str) -> str:
    return json.dumps({
        "name": name,
        "language": lang,
        "build_system": build,
        "install_command": INSTALL_CMDS.get(build, ""),
        "run_command": RUN_CMDS.get(build, ""),
        "test_command": TEST_CMDS.get(build, ""),
        "structure": tree,
    }, indent=2) + "\n"


def main():
    args = sys.argv[1:]
    if "--help" in args or "-h" in args:
        print("Usage: run.py [OPTIONS] <project-dir>")
        print()
        print("Generate a README.md by analyzing a project directory.")
        print()
        print("Options:")
        print("  --name NAME        Override project name")
        print("  --format FORMAT    Output: markdown or json (default: markdown)")
        print("  --output PATH      Write to file instead of stdout")
        print("  --max-depth N      Max directory tree depth (default: 3)")
        print("  -h, --help         Show this help")
        sys.exit(0)

    name = None
    fmt = "markdown"
    output_path = None
    max_depth = 3
    project_dir = None

    i = 0
    while i < len(args):
        if args[i] == "--name" and i + 1 < len(args):
            name = args[i + 1]; i += 2
        elif args[i] == "--format" and i + 1 < len(args):
            fmt = args[i + 1]; i += 2
        elif args[i] == "--output" and i + 1 < len(args):
            output_path = args[i + 1]; i += 2
        elif args[i] == "--max-depth" and i + 1 < len(args):
            max_depth = int(args[i + 1]); i += 2
        else:
            project_dir = args[i]; i += 1

    if not project_dir:
        print("Error: project directory path is required.", file=sys.stderr)
        sys.exit(1)

    path = Path(project_dir)
    if not path.is_dir():
        print(f"Error: directory not found: {project_dir}", file=sys.stderr)
        sys.exit(1)

    if not name:
        name = path.name

    lang = detect_language(path)
    build = detect_build(path)
    tree = build_tree(path, max_depth)

    if fmt == "json":
        result = generate_json(name, lang, build, tree)
    else:
        result = generate_markdown(name, lang, build, tree)

    if output_path:
        Path(output_path).write_text(result)
        print(f"README written to {output_path}", file=sys.stderr)
    else:
        print(result, end="")


if __name__ == "__main__":
    main()
