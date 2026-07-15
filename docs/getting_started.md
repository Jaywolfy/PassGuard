# Getting Started

## Quick Start Guide

### 1. Installation
See [Installation Guide](installation.md) for detailed instructions.

```bash
pip install passguard
```

### 2. Basic Usage

```bash
# Initialize with master password
passguard init

# Store a password
passguard store --service gmail --username john@example.com

# Retrieve a password
passguard retrieve --service gmail --username john@example.com

# List all services
passguard list
```

## Development Setup

### Prerequisites
- Python 3.8+
- git
- pip

### Setup Steps

```bash
# Clone the repository
git clone https://github.com/yourusername/passguard.git
cd passguard

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install in development mode
pip install -e ".[dev]"

# Run tests
make test

# Format code
make format
```

## Project Structure

See [Architecture Guide](architecture.md) for detailed architecture information.

## Next Steps

- Read the [API Reference](api.md)
- Check [Contributing Guidelines](../CONTRIBUTING.md)
- Explore example usage in the documentation
