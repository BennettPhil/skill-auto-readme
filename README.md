# auto-readme

Generate a structured README.md from any project directory.

```bash
python3 scripts/run.py /path/to/my-project
```

Detects language, build system, and project structure automatically.

## Quick Start

```bash
# Generate README to stdout
python3 scripts/run.py ./my-project

# Write directly to file
python3 scripts/run.py --output README.md ./my-project

# JSON output for tooling
python3 scripts/run.py --format json ./my-project
```

## More Examples

See [examples/](examples/) for patterns, edge cases, and advanced usage.

## Prerequisites

- Python 3.10+
- No external dependencies
