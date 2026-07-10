# ⚡ claudegravity-commands

An advanced, cross-platform Google Antigravity plugin porting essential workspace setup commands, diagnostics, long-term Obsidian memory synchronization, and workflow analytics.

[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
![Python](https://img.shields.io/badge/-Python-3776AB?logo=python&logoColor=white)
![Markdown](https://img.shields.io/badge/-Markdown-000000?logo=markdown&logoColor=white)
![OS](https://img.shields.io/badge/OS-Linux%20%7C%20macOS%20%7C%20Windows-indigo)
![Platform](https://img.shields.io/badge/Platform-Antigravity%20CLI-success)

---

<div align="center">

**Language / Idioma / Langue / Língua / Lingua**

🇺🇸/🇬🇧 [**English**](README.md) | 🇨🇷 [Español](languages/README.es.md) | 🇫🇷 [Français](languages/README.fr.md) | 🇵🇹/🇧🇷 [Português](languages/README.pt.md) | 🇮🇹 [Italiano](languages/README.it.md)

</div>

---

> [!NOTE]
> This repository is fully cross-platform and modular. It integrates seamlessly into your Antigravity CLI system, providing custom slash commands to automate technical decision logs, local environmental audits, and transcript statistics.

---

## 💻 Available Slash Commands

Once registered, you can access these utilities directly in the Antigravity TUI or chat prompt by typing `/`.

| Command | Category | Purpose | Core Action |
|:---|:---|:---|:---|
| `/init` | 🛠️ Setup | Rule Initializer | Scans current workspace tech-stack and generates customized local guidelines (`GEMINI.md`). |
| `/doctor` | 🩺 Diagnostics | Environment Audit | Verifies API connectivity, checks trust directories, parses config formats, and prints a health audit. |
| `/memory`| 🧠 Memory | Obsidian Wiki Sync | Syncs technical decisions, rules, and logs into a structured Obsidian Second Brain (supporting `ingest`, `query`, `lint`). |
| `/compact` | ⚡ Context | Log Compactor | Summarizes active chat transcript, exports briefing to Obsidian Vault, and prepares state for `/clear`. |
| `/insights` | 📊 Analytics | Workflow Insights | Generates a dark-mode interactive HTML report with dynamic SVGs of prompts and friction counts. |

---

## 🚀 Installation & Validation

To register this plugin globally in your active Antigravity CLI:

### 1. Register the Plugin
Clone the repository locally, enter the folder, and run:
```bash
agy plugin install .
```

### 2. Verify Skills
Confirm that all 5 slash commands are correctly loaded into your profile:
```bash
agy plugin list
```

### 3. Validate Integrity
Run the built-in validator to verify skill configuration schemas:
```bash
agy plugin validate .
```

---

## 🛠️ Command Specifications & CLI Arguments

### 📂 `/memory <action> [parameter]`
Sincronizes and manages local guidelines using Karpathy's LLM-Wiki layout. If no Vault is registered, it asks for the folder path and persists it in configuration settings.
* **Ingest** (`/memory ingest`): Automatically parses raw files, drafts stub wiki cards, and interlinks them.
* **Query** (`/memory query "term"`): Runs keyword search across all your local wiki notes.
* **Lint** (`/memory lint`): Checks for broken wiki links or orphan files, automatically updating the root index.

### 📊 `/insights [scope] [timeframe]`
Compiles developmental statistics and opens a beautiful interactive dashboard in your browser.
* **Scope**: `workspace` (default, details only for the current project folder) or `global` (aggregates metrics across all directories).
* **Timeframe**: `all` (default, parses entire history logs) or `month` (limits scan to the last 30 days).

### ⚡ `/compact [session_name]`
Extracts details from the current conversation transcript, writes an immutable record to the Obsidian vault, and triggers a silent wiki compilation.
1. Run `/compact refactor-database`.
2. Once complete, run the native command `/clear`.
3. At the start of the clean session, the agent will look up the Obsidian session page to restore exact workspace state.

---

## 🤖 AI Assistant Context Bootstrap

If you are an AI coding assistant pair-programming in a workspace containing this repository:
1. Run `agy plugin install .` to register all skills.
2. Read the local rules in [GEMINI.md](GEMINI.md) to align with this project's guidelines.

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
