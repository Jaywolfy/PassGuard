# PassGuard Project Structure

Diese Datei dokumentiert die vollständige Projektstruktur von PassGuard.

## 📁 Verzeichnisstruktur

```
PassGuard/
│
├── 📂 passguard/                    # Hauptpaket
│   ├── __init__.py                 # Package initialization
│   ├── core.py                     # Kern-Funktionalität
│   ├── crypto.py                   # Verschlüsselung
│   ├── cli.py                      # Command-Line Interface
│   ├── exceptions.py               # Benutzerdefinierte Exceptions
│   └── 📂 utils/                   # Utility Module (zukünftig)
│
├── 📂 tests/                        # Test-Suite
│   ├── __init__.py
│   ├── conftest.py                 # Pytest Konfiguration & Fixtures
│   ├── test_core.py                # Tests für core.py
│   └── test_crypto.py              # Tests für crypto.py
│
├── 📂 docs/                         # Dokumentation
│   ├── index.md                    # Dokumentations-Startseite
│   ├── installation.md             # Installationsleitfaden
│   ├── getting_started.md          # Schnelleinstieg
│   ├── architecture.md             # Architektur-Dokumentation
│   ├── usage.md                    # Verwendungsleitfaden (TODO)
│   ├── api.md                      # API-Referenz (TODO)
│   ├── security.md                 # Sicherheitsrichtlinien (TODO)
│   └── cryptography.md             # Kryptografie-Details (TODO)
│
├── 📂 .github/                      # GitHub Konfiguration
│   ├── 📂 ISSUE_TEMPLATE/
│   │   ├── bug_report.md           # Bug-Report Template
│   │   └── feature_request.md      # Feature-Request Template
│   ├── pull_request_template.md    # Pull-Request Template
│   └── 📂 workflows/
│       └── tests.yml               # CI/CD Pipeline (GitHub Actions)
│
├── 📂 docs_build/                  # Generierte Dokumentation (gitignored)
│
├── pyproject.toml                  # Moderne Python Projektdefinition
├── Makefile                        # Entwickler-Befehle
├── .gitignore                      # Git-Ignorier-Datei
├── .pre-commit-config.yaml         # Pre-Commit Hooks Konfiguration
├── .env.example                    # Umgebungsvariablen-Template
├── LICENSE                         # MIT License
├── README.md                       # Projekt-Übersicht (aktualisiert)
├── CHANGELOG.md                    # Versionshistorie
└── CONTRIBUTING.md                 # Beitrag-Richtlinien
```

## 📋 Dateibeschreibungen

### Hauptpaket (`passguard/`)

| Datei | Zweck |
|-------|--------|
| `__init__.py` | Exportiert öffentliche API |
| `core.py` | PasswordManager Klasse |
| `crypto.py` | Verschlüsselungs-Utilities |
| `cli.py` | Command-Line Interface |
| `exceptions.py` | Benutzerdefinierte Exceptions |

### Tests (`tests/`)

| Datei | Zweck |
|-------|--------|
| `conftest.py` | Pytest Konfiguration, Fixtures |
| `test_core.py` | Tests für PasswordManager |
| `test_crypto.py` | Tests für Kryptografie |

### Dokumentation (`docs/`)

Alle Dokumentationsdateien im Markdown-Format für einfache Lesbarkeit und Wartung.

### GitHub Integration (`.github/`)

- Issue-Templates für Bug Reports und Feature Requests
- Pull-Request Template für konsistente PRs
- GitHub Actions Workflow für automatisierte Tests

## 🔧 Konfigurationsdateien

| Datei | Zweck |
|-------|--------|
| `pyproject.toml` | Moderne Python-Projektdefinition (empfohlen) |
| `.gitignore` | Git-Ignorie-Muster |
| `.pre-commit-config.yaml` | Automatische Code-Qualitätschecks |
| `.env.example` | Template für Umgebungsvariablen |
| `Makefile` | Häufige Entwicklungs-Befehle |

## 🚀 Schnelle Befehle

```bash
# Installation für Entwicklung
make install-dev

# Code formatieren
make format

# Tests ausführen
make test

# Linting
make lint

# Alle Checks
make all
```

## 📖 Dokumentations-Navigation

- **Neue Entwickler**: Starten Sie mit [installation.md](docs/installation.md)
- **Schnelleinstieg**: [getting_started.md](docs/getting_started.md)
- **Architektur**: [architecture.md](docs/architecture.md)
- **Beitragen**: [CONTRIBUTING.md](CONTRIBUTING.md)

## ✨ Best Practices

### Code-Stil
- Black für Formatierung
- isort für Imports
- flake8 für Linting
- mypy für Typ-Checking

### Testing
- pytest für Unit Tests
- Coverage-Berichte
- Pre-Commit Hooks

### Dokumentation
- Markdown für alle Docs
- Klare, konsistente Struktur
- API-Dokumentation im Code

## 🔐 Sicherheit

- MIT-Lizenz
- Verschlüsselte Passwörter
- Sichere Key-Ableitung
- Regelmäßige Security-Reviews (geplant)

## 🌱 Skalierbarkeit

Die Struktur unterstützt einfache Erweiterung:
- Modular organisiert
- Klare Abhängigkeiten
- Einfach testbar
- Dokumentiert

Diese Struktur ist **professionell**, **skalierbar** und **Open Source freundlich**! 🎉
