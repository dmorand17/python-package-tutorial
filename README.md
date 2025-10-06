# pkg_tutorial

A Python package tutorial demonstrating decorators and package structure.

## Features

- Custom decorators for function enhancement:
  - `@simple`: Adds before/after execution messages
  - `@timeit`: Measures function execution time
  - `@debug_function`: Logs function calls and return values
- CLI entry point via `main` command

## Installation

```bash
# Install dependencies
uv sync

# Install package in development mode
uv pip install -e .
```

## Usage

### Command Line
```bash
uv run main
```

## Development

```bash
# Install requirements
uv sync

# Build package
uv build

# Run pre-commit hooks
pre-commit run --all-files
```

## Publishing

Package is configured to publish to TestPyPI:

```bash
# uv publish --index pkg-tutorial-dmorand17
uv publish --index testpypi --token your_token_here
```
