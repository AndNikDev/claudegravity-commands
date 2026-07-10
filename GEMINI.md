# Project Specification: claudegravity-commands

This file (`GEMINI.md`) acts as the single source of truth for code standards, conventions, and common tasks in this repository. The AI assistant loads this context during execution to align with local development preferences.

---

## 🛠️ Technology Stack
- **Detected Runtime/Languages**: Python 3, Markdown, JSON
- **Detected Tooling & Frameworks**: Antigravity CLI Plugin Architecture

---

## 💻 Common Commands

Use these standard commands to perform routine development tasks:

| Target Action | Executable Command |
| :--- | :--- |
| **Plugin Validation** | `agy plugin validate .` |
| **Plugin Installation** | `agy plugin install .` |
| **Run Diagnostic Test** | `python3 skills/doctor/scripts/doctor_diagnostics.py` |
| **Run Workspace Init Test** | `python3 skills/init/scripts/init_project.py` |
| **Run Memory Sync Test** | `python3 skills/memory/scripts/sync_memory.py` |
| **Run Session Compact Test** | `python3 skills/compact/scripts/compact_session.py` |
| **Run Workflow Insights Test** | `python3 skills/insights/scripts/generate_insights.py` |

---

## 📐 Architecture & Coding Guidelines
- Maintain skills modularity and write descriptive `SKILL.md` protocols.
- Keep helper scripts in the `scripts/` directory within their respective skill folders.
- Ensure all skill documentation (`SKILL.md`) is written in English.
- Avoid hardcoding external AI branding terms (such as "Claude Code") inside the skill instructions.

---

## 📁 Key Directories & File Layout
- `skills/`: Contains the plugin's slash command skill definitions.
  - `init/`: Workspace scanner and rule initializer skill.
  - `doctor/`: Local environment audit and diagnostic skill.
  - `memory/`: Long-term technical decisions Obsidian sync skill.
  - `compact/`: Conversation history summarization and vault archiving skill.
  - `insights/`: Workflow statistics and interactive dashboard skill.
- `plugin.json`: Production-ready manifest detailing metadata, version, license, and keywords.

---

## 🚀 Best Practices (Do's and Don'ts)
- **Do:** Write platform-independent Python scripts that run flawlessly on both Windows and Linux/macOS.
- **Do:** Explicitly use UTF-8 encoding when writing files in Python scripts to prevent encoding issues on Windows consoles.
- **Don't:** Commit absolute paths or machine-specific environment configurations.
- **Don't:** Leave empty metadata descriptions in `SKILL.md` frontmatter.

---

## 🤖 AI Assistant Optimization Rules
- **Token Conservation**: Read specific files instead of listing whole directories to save context.
- **Continuous Validation**: Always run `agy plugin validate .` immediately after editing code to ensure no regressions are introduced.
- **Standard Tool Usage**: Prefer precise file editing APIs and read operations rather than generic shell execution whenever possible.
