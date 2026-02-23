# Tasks: File Organizer CLI

**Input**: specification.md, plan.md, constitution.md

## Phase 1: Setup

- [ ] T001 Create project structure: `app/`, `tests/`
- [ ] T002 Initialize Python environment (uv/pip) and install `pytest`

## Phase 2: Foundational

- [ ] T003 Create `app/__init__.py` and `app/organizer.py` placeholders
- [ ] T004 Setup base CLI structure in `app/main.py` using `argparse`

## Phase 3: User Story 1 - Basic File Organization (Priority: P1) 🎯 MVP

**Goal**: Organize files into Images, Documents, and Miscellaneous.

**Independent Test**: Create dummy files, run organizer, check if they moved.

### Tests for User Story 1
- [ ] T005 [P] [US1] Write unit tests for extension mapping in `tests/test_organizer.py`
- [ ] T006 [P] [US1] Write integration test for file movement in `tests/test_organizer.py`

### Implementation for User Story 1
- [ ] T007 [US1] Implement `EXTENSION_MAP` and `organize_files` logic in `app/organizer.py`
- [ ] T008 [US1] Connect `organize_files` to `app/main.py`

## Phase 4: User Story 2 - Dry Run Mode (Priority: P2)

**Goal**: Preview changes without moving files.

**Independent Test**: Run with `--dry-run`, verify output shows moves but files remain.

### Tests for User Story 2
- [ ] T009 [P] [US2] Write test for dry-run mode in `tests/test_organizer.py`

### Implementation for User Story 2
- [ ] T010 [US2] Add `dry_run` parameter to `organize_files` and implement print logic
- [ ] T011 [US2] Update `app/main.py` to support `--dry-run` flag

## Phase 5: User Story 3 - Error Handling (Priority: P3)

**Goal**: Handle permission errors gracefully.

**Independent Test**: Run on read-only file, check for error message and continued execution.

### Tests for User Story 3
- [ ] T012 [P] [US3] Write test for permission error handling in `tests/test_organizer.py`

### Implementation for User Story 3
- [ ] T013 [US3] Add try-except blocks around file movement logic in `app/organizer.py`
