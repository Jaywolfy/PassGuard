# Installation

## Requirements

- Python 3.8 or higher
- pip (Python package manager)

## Install from PyPI

```bash
pip install passguard
```

## Install from Source

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/passguard.git
   cd passguard
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install in development mode:
   ```bash
   pip install -e .
   ```

4. Verify installation:
   ```bash
   passguard --version
   ```

## Development Setup

For development, install with dev dependencies:

```bash
pip install -e ".[dev]"
```

This includes testing and linting tools.
