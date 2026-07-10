---
name: memory
description: Run this skill to synchronize project conventions and technical decisions directly into your personal Obsidian long-term memory vault using the Karpathy LLM-Wiki pattern.
---

# Long-Term Knowledge & Obsidian Memory Sync

This skill allows the user to bridge their project-level conventions (`GEMINI.md`) with a persistent, compounding personal knowledge base (Obsidian Vault) following **Karpathy's LLM-Wiki architecture**. [https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f). 

Instead of isolating conventions within a single workspace, this command builds and syncs a centralized "Second Brain" to maintain cross-project rules, lessons learned, and core design choices.

## Karpathy's LLM-Wiki Design Concept
Unlike standard RAG retrieval that processes raw sources on-the-fly for every query, the LLM-Wiki pattern uses the assistant to incrementally structure and compile information into a persistent Wiki:
- **Raw sources** (`raw/`): Immutable, original reference files.
- **The wiki** (`wiki/`): A structured directory of generated/updated markdown pages summarizing entities, concepts, and projects.
- **The schema** (`schema.md`): Conventions guiding the assistant on how to maintain, cross-reference, and audit the knowledge base.

## Sync Flow & Folder Specifications

* **Configuration Storage**: The vault path selection is saved in `~/.gemini/antigravity-cli/memory_config.json`.
* **Vault Location**: The default/recommended path is inside the user's documents directory (e.g., `~/Documents/code_brain/` or `~/Documents/Obsidian/`).
* **Workspace Registration**: Running the command without arguments (or explicitly `/memory` / `/memory workspace`) will read the local `GEMINI.md` workspace rules and synchronize them into `wiki/Projects/<project_name>.md` in the vault.

### Phase 1: Interactive Vault Configuration & Project Sync
1. Launch the interactive memory sync tool to link and sync the current project conventions:
   - **Unix/Linux/macOS**: `python3 [sync_memory.py](./scripts/sync_memory.py)`
   - **Windows**: `python [sync_memory.py](./scripts/sync_memory.py)` or `python3 [sync_memory.py](./scripts/sync_memory.py)`
2. The user will be prompted to select or create a new vault path (recommended to place in `~/Documents/`). The script initializes the standard three-layer structure and creates `index.md`, `log.md`, and `schema.md` at the vault root.

### Phase 2: Knowledge Ingestion (`/memory ingest`)
1. When raw sources are added to the vault's `raw/` directory, execute:
   - Command: `python3 [sync_memory.py](./scripts/sync_memory.py) ingest`
2. The script will detect all undigested sources in `raw/` and prompt to perform a **Bulk Ingest**.
3. Upon approval, it creates stub draft wiki pages in `wiki/` referencing the raw files (e.g. `Raw Source: [[raw/filename.ext]]`), links them in the root `index.md`, and logs the transaction.
4. **AI Action**: The agent must read the raw files, replace the draft placeholders in the corresponding `wiki/` pages with comprehensive summaries, and commit them.

### Phase 3: Knowledge Querying (`/memory query <search_term>`)
1. To search the knowledge base for specific concepts or historical decisions, run:
   - Command: `python3 [sync_memory.py](./scripts/sync_memory.py) query "<search_term>"`
2. The script executes a local BM25 keyword search across all wiki pages.
3. **AI Action**: The agent uses the matching files and line snippets to locate and read relevant wiki pages to synthesize answers with exact citations.

### Phase 4: Wiki Linting (`/memory lint`)
1. To check the health and integrity of the interlinked knowledge base, execute:
   - Command: `python3 [sync_memory.py](./scripts/sync_memory.py) lint`
2. The script checks for:
   - **Orphans**: Wiki pages not referenced anywhere.
   - **Broken Links**: Inbound or outbound links pointing to non-existent pages.
3. If orphans are found, the script offers to automatically register and link them in the root `index.md`.

