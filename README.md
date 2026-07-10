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
Syncs and manages local guidelines using Karpathy's LLM-Wiki layout. 
- **Folder & Storage Specifications**:
  - Configures the vault path in `~/.gemini/antigravity-cli/memory_config.json`.
  - The default/recommended vault location is inside your documents directory (e.g. `~/Documents/code_brain/` or `~/Documents/ObsidianVault/`).
- **Actions**:
  - `/memory` (or `/memory workspace`): Syncs local `GEMINI.md` rules into a project wiki page (`wiki/Projects/<project_name>.md`) in the vault.
  - `/memory ingest`: Automatically parses raw files, drafts stub wiki cards, and interlinks them.
  - `/memory query "term"`: Runs keyword search across all your local wiki notes.
  - `/memory lint`: Checks for broken wiki links or orphan files, offering automatic index updates.

### ⚡ `/compact [session_name]`
Extracts details from the active conversation log (`transcript.jsonl`), writes an immutable summary to the Obsidian vault under `raw/Sessions/`, and triggers a silent wiki ingestion.
1. Run `/compact [session_name]`.
2. **Manual `/clear` Step**: You must manually execute the built-in `/clear` command in the chat window to reset active memory context. The assistant cannot trigger `/clear` automatically because the context window and screen buffer are strictly controlled by the host CLI client engine.
3. Upon terminal reset, the agent will look up the latest wiki session file inside the Obsidian vault to restore workspace state with 0 context overhead.

### 📊 `/insights [scope] [timeframe]`
Compiles developmental statistics and opens a beautiful interactive dashboard in your browser.
* **Scope**: `workspace` (default, details only for the current project folder) or `global` (aggregates metrics across all directories).
* **Timeframe**: `all` (default, parses entire history logs) or `month` (limits scan to the last 30 days).

---

## 🤖 AI Assistant Context Bootstrap

If you are an AI coding assistant pair-programming in a workspace containing this repository:
1. Run `agy plugin install .` to register all skills.
2. Read the local rules in [GEMINI.md](GEMINI.md) to align with this project's guidelines.

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
