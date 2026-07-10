---
name: init
description: Run this skill to initialize the current project workspace with developer guidelines, project-specific rules, auto-detected commands, and coding standards in a GEMINI.md file.
---

# Workspace Initialization Protocol

This skill provides an advanced, automated workspace scanner and rule initializer designed to compile a comprehensive `GEMINI.md` file at the root of a project. This file functions as a persistent context ledger, ensuring the AI assistant always understands the project structure, toolchains, build targets, and development standards.

## Execution Rules & Steps

### Phase 1: Workspace Scan & Command Discovery
1. Run the workspace configuration analyzer script. Choose the correct runner command based on the host operating system:
   - **Unix/Linux/macOS**: `python3 [init_project.py](./scripts/init_project.py)`
   - **Windows**: `python [init_project.py](./scripts/init_project.py)` or `python3 [init_project.py](./scripts/init_project.py)`
2. Read the newly generated `GEMINI.md` file.

### Phase 2: Codebase Exploration & Deep Analysis
To elevate the quality of the initialized rule set beyond standard template generation:
1. Examine the root directory for standard configuration files (`tsconfig.json`, `pyproject.toml`, `.eslintrc.*`, `.prettierrc.*`, `Cargo.toml`, etc.) to extract custom settings.
2. Read 2-3 core files in the main directory (e.g., source entry points or configuration files) to grasp:
   - Indentation style (spaces vs. tabs, size).
   - Naming conventions (camelCase, snake_case, PascalCase).
   - Coding patterns (e.g., standard error handling, library choice, design patterns).
3. If necessary, scan testing folders (`/tests`, `/test`, or files named `*.test.*`) to understand how test suites are structured.

### Phase 3: Guidelines Refinement & Customization
Integrate your findings directly into `GEMINI.md`:
- Under **Common Commands**, ensure all parameters match the project's exact package manager or tooling version.
- Under **Architecture & Coding Guidelines**, add concrete instructions reflecting the codebase's actual styling (e.g., "Use 2-space indentation", "Use PascalCase for component filenames").
- Add any critical rules or constraints specific to the repository.

### Phase 4: Verification & Presentation
1. Verify the `GEMINI.md` is complete, readable, and perfectly formatted.
2. Output a summary to the user indicating:
   - What stack and configurations were detected.
   - What specific code standards and styling rules were derived.
   - The final contents of `GEMINI.md`.