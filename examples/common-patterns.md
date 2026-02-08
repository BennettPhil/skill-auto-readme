# Common Patterns

## 1. Python Project with pip

```bash
python3 scripts/run.py /path/to/my-flask-app
```

Detects `requirements.txt` or `pyproject.toml` and generates pip install instructions.

## 2. Go Module Project

```bash
python3 scripts/run.py /path/to/my-go-service
```

Detects `go.mod` and generates `go build` instructions.

## 3. Custom Project Name

```bash
python3 scripts/run.py --name "My Awesome App" /path/to/project
```

Overrides the auto-detected name (defaults to directory basename).

## 4. JSON Output Instead of Markdown

```bash
python3 scripts/run.py --format json /path/to/project
```

Returns structured JSON with language, build system, and structure data for programmatic use.

## 5. Write Directly to File

```bash
python3 scripts/run.py --output README.md /path/to/project
```

Writes the generated README to the specified file instead of stdout.
