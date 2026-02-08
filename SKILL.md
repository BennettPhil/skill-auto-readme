---
name: auto-readme
description: Generate a structured README.md by analyzing a project directory for language, build system, and structure.
version: 0.1.0
license: Apache-2.0
---

# Auto README

## Purpose

Analyzes a project directory and generates a well-structured README.md. Detects the primary programming language, build system, testing framework, and directory layout to produce a complete README with installation, usage, structure, and testing sections.

## See It in Action

Start with [examples/basic-example.md](examples/basic-example.md) to see what the tool produces for a typical Node.js project.

## Examples Index

- [examples/basic-example.md](examples/basic-example.md) — Simplest usage: one command, one README
- [examples/common-patterns.md](examples/common-patterns.md) — Python, Go, custom names, JSON output, file output
- [examples/edge-cases.md](examples/edge-cases.md) — Empty dirs, missing build systems, errors

## Reference

```
python3 scripts/run.py [OPTIONS] <project-dir>

Options:
  --name NAME        Override project name (default: directory basename)
  --format FORMAT    Output format: markdown or json (default: markdown)
  --output PATH      Write to file instead of stdout
  --max-depth N      Max directory tree depth (default: 3)
  -h, --help         Show help
```

Exit codes: 0 = success, 1 = error.

## Installation

Python 3.10+. No external dependencies.
