# Basic Example

The simplest usage: point `auto-readme` at a project directory and get a README.

## Command

```bash
python3 scripts/run.py /path/to/my-node-app
```

## Sample Project Structure

```
my-node-app/
  package.json    (contains: {"name": "my-node-app", "scripts": {"start": "node index.js"}})
  index.js
  src/
    server.js
    routes.js
  tests/
    server.test.js
```

## Expected Output

```markdown
# my-node-app

A javascript project using npm.

## Getting Started

### Prerequisites

- Node.js (see package.json for version)

### Installation

git clone <repository-url>
cd my-node-app
npm install

### Usage

npm start

## Project Structure

my-node-app/
  package.json
  index.js
  src/
    server.js
    routes.js
  tests/
    server.test.js

## Testing

npm test

## License

See LICENSE file for details.
```
