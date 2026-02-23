# Feature Specification: File Organizer CLI

**Feature Branch**: `001-file-organizer`  
**Created**: 2026-02-23  
**Status**: Draft  
**Input**: Create a CLI tool that takes a target directory as input. It should categorize files into folders: Images (.jpg, .png), Documents (.pdf, .docx), and Miscellaneous (everything else). Include a --dry-run flag that prints proposed changes without moving files. Handle permission errors gracefully.

## User Scenarios & Testing

### User Story 1 - Basic File Organization (Priority: P1)

As a user, I want to organize files in a directory into subfolders based on their extensions so that my workspace is clean.

**Why this priority**: Core functionality of the application.

**Independent Test**: Running the tool on a directory with one image and one document and verifying they move to the correct folders.

**Acceptance Scenarios**:

1. **Given** a directory with `photo.jpg`, **When** I run `organize .`, **Then** `photo.jpg` is moved to `./Images/photo.jpg`.
2. **Given** a directory with `report.pdf`, **When** I run `organize .`, **Then** `report.pdf` is moved to `./Documents/report.pdf`.

---

### User Story 2 - Dry Run Mode (Priority: P2)

As a cautious user, I want to see what changes will be made before they happen so that I can prevent accidental file moves.

**Why this priority**: Essential for user trust and safety.

**Independent Test**: Running the tool with `--dry-run` and verifying that no files are actually moved but the output describes the intended moves.

**Acceptance Scenarios**:

1. **Given** a directory with `photo.jpg`, **When** I run `organize . --dry-run`, **Then** the output says "Moving photo.jpg to Images" and the file remains in the root.

---

### User Story 3 - Error Handling (Priority: P3)

As a user, I want the tool to handle permission errors and other issues gracefully so that the process doesn't crash.

**Why this priority**: Reliability and user experience.

**Independent Test**: Attempting to move a file that is locked or in a read-only directory.

**Acceptance Scenarios**:

1. **Given** a read-only file, **When** I run `organize .`, **Then** the tool prints a descriptive error message and continues with other files.

### Edge Cases

- What happens if the target folder already exists? (Should merge/move files into it).
- What happens if a file with the same name already exists in the destination? (Should handle collision, e.g., appending a suffix).
- How does the system handle hidden files or directories? (Should ignore them).

## Requirements

### Functional Requirements

- **FR-001**: The tool MUST accept a positional argument for the target directory.
- **FR-002**: The tool MUST support the following mappings: `.jpg, .png` -> `Images`, `.pdf, .docx` -> `Documents`.
- **FR-003**: The tool MUST move all other files into a `Miscellaneous` folder.
- **FR-004**: The tool MUST support a `--dry-run` flag.
- **FR-005**: The tool MUST create destination folders if they do not exist.
- **FR-006**: The tool MUST NOT move directories, only files.

## Success Criteria

### Measurable Outcomes

- **SC-001**: 100% of supported files are moved to their correct categories.
- **SC-002**: Dry-run mode never modifies the filesystem.
- **SC-003**: The CLI returns a non-zero exit code on critical failures but continues on per-file errors.
