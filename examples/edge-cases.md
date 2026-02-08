# Edge Cases

## Empty Directory

```bash
python3 scripts/run.py /tmp/empty-dir
```

Output still generates a minimal README with project name and "unknown" language.

## No Build System Detected

When no `package.json`, `Cargo.toml`, etc. is found, the build system is reported as "none" and generic instructions are shown.

## Deeply Nested Project

```bash
python3 scripts/run.py --max-depth 2 /path/to/large-project
```

Limits the directory tree depth in the output to avoid overwhelming output.

## Non-Existent Directory

```bash
python3 scripts/run.py /nonexistent
```

```
Error: directory not found: /nonexistent
Exit code: 1
```

## No Arguments

```bash
python3 scripts/run.py
```

```
Error: project directory path is required.
Exit code: 1
```
