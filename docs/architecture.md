# PassGuard Architecture

## Overview

PassGuard is organized with a modular, scalable architecture designed for maintainability and extensibility.

## Project Structure

```
passguard/
├── passguard/              # Main package
│   ├── __init__.py        # Package initialization
│   ├── core.py            # Core password manager
│   ├── crypto.py          # Cryptographic operations
│   ├── cli.py             # Command-line interface
│   ├── exceptions.py      # Custom exceptions
│   └── utils/             # Utility modules (future)
├── tests/                  # Test suite
│   ├── __init__.py
│   ├── conftest.py        # Pytest configuration
│   ├── test_core.py       # Core tests
│   └── test_crypto.py     # Crypto tests
├── docs/                   # Documentation
├── .github/               # GitHub configuration
│   ├── ISSUE_TEMPLATE/   # Issue templates
│   ├── workflows/        # CI/CD workflows
│   └── pull_request_template.md
├── pyproject.toml        # Project configuration
├── Makefile              # Development commands
├── LICENSE               # MIT License
├── CONTRIBUTING.md       # Contribution guidelines
├── CHANGELOG.md          # Version history
└── .pre-commit-config.yaml # Pre-commit hooks
```

## Core Components

### 1. PasswordManager (`core.py`)
Main class that handles password operations:
- `store_password()` - Store credentials
- `retrieve_password()` - Retrieve credentials
- Master password management

### 2. Cryptography (`crypto.py`)
Encryption/decryption utilities:
- `generate_key()` - Derive encryption key from master password
- `encrypt_password()` - Encrypt sensitive data
- `decrypt_password()` - Decrypt encrypted data

### 3. CLI (`cli.py`)
Command-line interface using Click:
- `store` - Add new password
- `retrieve` - Get stored password
- `list_services` - List all stored services

### 4. Exceptions (`exceptions.py`)
Custom exception hierarchy for error handling.

## Design Principles

### Modularity
- Each module has a single responsibility
- Clear separation of concerns
- Easy to test and maintain

### Security
- Encryption for sensitive data
- Secure key derivation
- No plaintext storage

### Scalability
- Modular structure allows easy expansion
- Supports multiple storage backends (future)
- CLI can be extended easily

### Open Source Friendly
- Clear documentation
- Comprehensive tests
- Contributing guidelines
- Issue templates

## Data Flow

```
User Input (CLI)
    ↓
CLI Handler (cli.py)
    ↓
PasswordManager (core.py)
    ↓
Crypto Operations (crypto.py)
    ↓
Storage/Retrieval
```

## Future Enhancements

- [ ] Database backend (SQLite, PostgreSQL)
- [ ] Web interface
- [ ] Cloud synchronization
- [ ] Password strength checking
- [ ] Breach database integration
- [ ] Browser extension
