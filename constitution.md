# File Organizer Constitution

## Core Principles

### I. Python-First
The project will use Python 3.11+ as the primary language. All code must adhere to modern Python practices and PEP 8 standards.

### II. Pathlib for Filesystem Operations
All filesystem interactions (file movement, directory creation, extension checking) must use the `pathlib` library. This ensures cross-platform compatibility and readable code.

### III. CLI Interface via Argparse
The application will provide a robust CLI using the standard `argparse` library. It must support subcommands if needed, and always include help documentation.

### IV. Test-Driven Development (TDD)
We will use `pytest` for unit and integration testing. All features must have corresponding tests that verify both the success path and failure modes (e.g., permission errors).

### V. Dry Run Mode
Every operation that modifies the filesystem must support a dry-run mode that previews changes without executing them.

## Technology Stack
- **Language**: Python 3.11+
- **Standard Libraries**: `pathlib`, `argparse`, `shutil`
- **Testing Framework**: `pytest`
- **Linter/Formatter**: `ruff` or `flake8` (implied by PEP 8)

## Governance
This constitution supersedes all other practices within this project. Amendments must be documented and verified against existing code.

**Version**: 1.0.0 | **Ratified**: 2026-02-23 | **Last Amended**: 2026-02-23
