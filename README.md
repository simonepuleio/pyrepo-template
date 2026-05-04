# pyrepo-template

A minimal, modern Python project template to get started quickly with a clean structure and best practices.

## Project Structure
```
pyrepo-template/
├── src/
│   ├── __init__.py
│   ├── filemanager.py
│   └── structures.py
├── tests/
├── data/
├── .env.example
├── .gitignore
├── pyproject.toml
├── README.md
└── requirements.txt
```

## Getting Started

### Prerequisites
- Python 3.11+
- [uv](https://github.com/astral-sh/uv) (recommended) or pip

### Installation

```
# Clone the repository
git clone https://github.com/simonepuleio/pyrepo-template.git
cd pyrepo-template

# Create and activate virtual environment
uv venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
uv sync
```

### Configuration

```
cp .env.example .env
# Edit .env with your local values
```

## Development

```
# Run tests
pytest

# Lint
ruff check src/

# Type check
mypy src/
```