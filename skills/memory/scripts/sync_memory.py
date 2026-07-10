#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import json
import sys
import re
from datetime import datetime

# Color formatting
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
BLUE = "\033[94m"
BOLD = "\033[1m"
RESET = "\033[0m"

# Windows VT100 support
if os.name == 'nt':
    try:
        import ctypes
        kernel32 = ctypes.windll.kernel32
        kernel32.SetConsoleMode(kernel32.GetStdHandle(-11), 7)
    except Exception:
        GREEN = YELLOW = RED = BLUE = BOLD = RESET = ""

def get_home_dir():
    return os.path.expanduser("~")

def get_documents_dir(home):
    # Check for common XDG user directories configuration in Linux
    xdg_config = os.path.join(home, ".config", "user-dirs.dirs")
    if os.path.exists(xdg_config):
        try:
            with open(xdg_config, "r", encoding="utf-8") as f:
                for line in f:
                    if line.startswith("XDG_DOCUMENTS_DIR"):
                        match = re.search(r'XDG_DOCUMENTS_DIR="([^"]+)"', line)
                        if match:
                            path = match.group(1)
                            path = path.replace("$HOME", home).replace("${HOME}", home)
                            if os.path.exists(path):
                                return path
        except Exception:
            pass
            
    # Check common localized folders
    for folder in ["Documentos", "Documents", "Documenti", "Meus Documentos"]:
        candidate = os.path.join(home, folder)
        if os.path.exists(candidate):
            return candidate
            
    return os.path.join(home, "Documents")

def load_memory_config():
    config_dir = os.path.join(get_home_dir(), ".gemini", "antigravity-cli")
    config_path = os.path.join(config_dir, "memory_config.json")
    if os.path.exists(config_path):
        try:
            with open(config_path, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            pass
    return {}

def save_memory_config(config):
    config_dir = os.path.join(get_home_dir(), ".gemini", "antigravity-cli")
    os.makedirs(config_dir, exist_ok=True)
    config_path = os.path.join(config_dir, "memory_config.json")
    try:
        with open(config_path, "w", encoding="utf-8") as f:
            json.dump(config, f, indent=2)
    except Exception as e:
        print(f"{YELLOW}Warning: Could not save memory configuration: {e}{RESET}")

def initialize_llm_wiki(vault_path):
    print(f"\n{BLUE}Initializing Karpathy LLM-Wiki structure in: {vault_path}...{RESET}")
    
    # Create directories
    os.makedirs(os.path.join(vault_path, "raw"), exist_ok=True)
    os.makedirs(os.path.join(vault_path, "wiki"), exist_ok=True)
    os.makedirs(os.path.join(vault_path, "wiki", "Projects"), exist_ok=True)
    
    # Create schema.md (Karpathy's LLM-wiki Schema layer)
    schema_path = os.path.join(vault_path, "schema.md")
    if not os.path.exists(schema_path):
        schema_content = """# LLM-Wiki Schema & Conventions

This document defines how the LLM maintains this personal knowledge base / second brain.

## Directory Structure
- `raw/`: Raw source materials (immutable). Articles, transcripts, docs.
- `wiki/`: Synced & synthesized markdown pages.
- `wiki/Projects/`: Individual project conventions, standards, and rules.
- `index.md`: Flat catalog of all wiki pages (located at the root level).
- `log.md`: Chronological log of ingests, updates, and audits.

## Ingestion Rules
1. When a new source is added to `raw/`, extract key concepts and update relevant pages in `wiki/`.
2. Every wiki page summarizing a raw source must reference its original file: `Raw Source: [[raw/filename.ext]]`.
3. Cross-reference new pages immediately using standard Obsidian wikilinks: `[[wiki/Page Name|Page Name]]`.

## Maintenance Rules
1. Maintain `index.md` with links and one-line summaries for all files.
2. Log all actions in `log.md` using the format: `## [YYYY-MM-DD] <action> | <description>`.
"""
        with open(schema_path, "w", encoding="utf-8") as f:
            f.write(schema_content)
        print(f"{GREEN}✔ Created schema.md{RESET}")

    # Create index.md
    index_path = os.path.join(vault_path, "index.md")
    if not os.path.exists(index_path):
        index_content = """# LLM-Wiki Index

Catalog of all pages in this personal knowledge base.

## Projects
- [[wiki/Projects/claudegravity-commands|claudegravity-commands]]: Antigravity plugin for custom slash commands.

## Sources & Concepts
- None yet.
"""
        with open(index_path, "w", encoding="utf-8") as f:
            f.write(index_content)
        print(f"{GREEN}✔ Created index.md at root level{RESET}")

    # Create log.md
    log_path = os.path.join(vault_path, "log.md")
    if not os.path.exists(log_path):
        log_content = f"""# LLM-Wiki Log

Chronological audit log of personal knowledge base actions.

## [{datetime.now().strftime('%Y-%m-%d')}] init | Initialized LLM-Wiki structure in Obsidian Vault.
"""
        with open(log_path, "w", encoding="utf-8") as f:
            f.write(log_content)
        print(f"{GREEN}✔ Created log.md{RESET}")

def run_ingest(vault_path):
    print(f"\n{BOLD}{BLUE}--- INGESTION PHASE ---{RESET}")
    raw_dir = os.path.join(vault_path, "raw")
    wiki_dir = os.path.join(vault_path, "wiki")
    
    # Get all raw files
    raw_files = []
    for root, dirs, files in os.walk(raw_dir):
        for f in files:
            rel_path = os.path.relpath(os.path.join(root, f), raw_dir)
            raw_files.append(rel_path)
            
    # Get all wiki files
    wiki_files = []
    for root, dirs, files in os.walk(wiki_dir):
        for f in files:
            if f.endswith(".md"):
                rel_path = os.path.relpath(os.path.join(root, f), wiki_dir)
                wiki_files.append(rel_path)

    # Detect undigested raw files
    # A raw file is considered digested if there is a wiki page with a similar basename
    undigested = []
    for rf in raw_files:
        base_name, _ = os.path.splitext(rf)
        # Check if base_name.md exists in wiki_files (or subdirectory)
        found = False
        for wf in wiki_files:
            wf_base, _ = os.path.splitext(wf)
            if wf_base.endswith(base_name) or base_name.endswith(wf_base):
                found = True
                break
        if not found:
            undigested.append(rf)

    if not undigested:
        print(f"{GREEN}✔ All raw sources are fully digested! No new files to ingest.{RESET}")
        return

    print(f"\n{YELLOW}Found {len(undigested)} undigested raw sources:{RESET}")
    for idx, f in enumerate(undigested):
        print(f"  [{idx + 1}] {f}")

    if os.environ.get("SILENT_INGEST") == "true":
        bulk_choice = 'y'
    else:
        bulk_choice = input("\nDo you want to run a bulk ingest? (Creates stub wiki pages for all undigested files) (y/n): ").strip().lower()
    
    if bulk_choice in ['y', 'yes', '']:
        log_entries = []
        for f in undigested:
            base_name, _ = os.path.splitext(f)
            # Create a stub page under wiki/
            stub_filename = f"{base_name}.md"
            stub_path = os.path.join(wiki_dir, stub_filename)
            os.makedirs(os.path.dirname(stub_path), exist_ok=True)
            
            stub_content = f"""# {base_name}

## Source Metadata
- **Raw File Reference**: [[raw/{f}]]
- **Ingested**: {datetime.now().strftime('%Y-%m-%d')}
- **Status**: 🟡 Draft Summary (Pending Ingestion Review)

## Executive Summary
[AI assistant: Please read the raw file at `raw/{f}`, summarize its core concepts, and replace this text with a detailed synthesis.]

## Key Takeaways
- Key point 1.
- Key point 2.

---
*Back to [[index|Index]]*
"""
            with open(stub_path, "w", encoding="utf-8") as out_f:
                out_f.write(stub_content)
            
            print(f"  Created draft wiki page: {GREEN}wiki/{stub_filename}{RESET}")
            log_entries.append(f"## [{datetime.now().strftime('%Y-%m-%d')}] ingest | Synced and created draft for [[wiki/{base_name}|{base_name}]]")

        # Update log.md
        log_path = os.path.join(vault_path, "log.md")
        if os.path.exists(log_path):
            with open(log_path, "a", encoding="utf-8") as log_f:
                for entry in log_entries:
                    log_f.write(entry + "\n")
                    
        # Update index.md
        index_path = os.path.join(vault_path, "index.md")
        if os.path.exists(index_path):
            with open(index_path, "r", encoding="utf-8") as index_f:
                index_content = index_f.read()
            
            # Find the Sources & Concepts section or append
            new_links = []
            for f in undigested:
                base_name, _ = os.path.splitext(f)
                link = f"- [[wiki/{base_name}|{base_name}]]: Summary of raw source."
                if link not in index_content:
                    new_links.append(link)
            
            if new_links:
                if "## Sources & Concepts" in index_content:
                    updated = index_content.replace("## Sources & Concepts\n- None yet.", "## Sources & Concepts\n" + "\n".join(new_links))
                    if updated == index_content: # fallback if "None yet" was edited
                        updated = index_content.replace("## Sources & Concepts", "## Sources & Concepts\n" + "\n".join(new_links))
                else:
                    updated = index_content + "\n\n## Sources & Concepts\n" + "\n".join(new_links)
                
                with open(index_path, "w", encoding="utf-8") as index_f:
                    index_f.write(updated)
                print(f"{GREEN}✔ Main index.md successfully updated with the new links.{RESET}")

        print(f"\n{BOLD}{GREEN}BULK INGEST COMPLETE.{RESET}")
        print("AI Action required: Please review the created draft wiki pages, read the raw source files, and populate the summaries.")

def run_query(vault_path, query_term):
    print(f"\n{BOLD}{BLUE}--- WIKI QUERY: '{query_term}' ---{RESET}")
    
    # Search all markdown files in the vault (excluding raw)
    matches = []
    query_regex = re.compile(re.escape(query_term), re.IGNORECASE)
    
    for root, dirs, files in os.walk(vault_path):
        if "raw" in root.split(os.sep):
            continue
        for f in files:
            if f.endswith(".md"):
                full_path = os.path.join(root, f)
                rel_path = os.path.relpath(full_path, vault_path)
                try:
                    with open(full_path, "r", encoding="utf-8") as file_f:
                        content_lines = file_f.readlines()
                    
                    file_matches = []
                    for line_no, line in enumerate(content_lines):
                        if query_regex.search(line):
                            file_matches.append((line_no + 1, line.strip()))
                    
                    if file_matches:
                        matches.append((rel_path, file_matches))
                except Exception:
                    pass
                    
    if not matches:
        print(f"{YELLOW}No matches found for '{query_term}' in the wiki.{RESET}")
        return
        
    print(f"\nFound {len(matches)} matching pages:\n")
    for file_path, lines in matches:
        print(f"{BOLD}{BLUE}📄 {file_path}{RESET}")
        for line_no, text in lines[:5]: # Show top 5 matches per file
            print(f"  Line {line_no:3d}: {text}")
        if len(lines) > 5:
            print(f"  ... and {len(lines) - 5} more matches.")
        print()

def run_lint(vault_path):
    print(f"\n{BOLD}{BLUE}--- WIKI LINTER ---{RESET}")
    wiki_dir = os.path.join(vault_path, "wiki")
    index_path = os.path.join(vault_path, "index.md")
    
    # 1. Collect all wiki pages
    wiki_pages = {}
    for root, dirs, files in os.walk(wiki_dir):
        for f in files:
            if f.endswith(".md"):
                full_path = os.path.join(root, f)
                base_name, _ = os.path.splitext(f)
                rel_path = os.path.relpath(full_path, vault_path)
                wiki_pages[base_name] = {
                    "rel_path": rel_path,
                    "full_path": full_path,
                    "inbound_links": [],
                    "outbound_links": []
                }
                
    # 2. Parse links (Obsidian wikilinks: [[target]] or [[target|label]])
    wikilink_regex = re.compile(r'\[\[([^\]|]+)(?:\|[^\]]*)?\]\]')
    
    # Parse root index.md links
    if os.path.exists(index_path):
        try:
            with open(index_path, "r", encoding="utf-8") as f:
                index_content = f.read()
            for match in wikilink_regex.findall(index_content):
                # Clean path/target
                target = os.path.basename(match.strip())
                target_base, _ = os.path.splitext(target)
                if target_base in wiki_pages:
                    wiki_pages[target_base]["inbound_links"].append("index.md")
        except Exception:
            pass
            
    # Parse all wiki pages for cross-links
    for page_name, data in wiki_pages.items():
        try:
            with open(data["full_path"], "r", encoding="utf-8") as f:
                content = f.read()
            for match in wikilink_regex.findall(content):
                target = os.path.basename(match.strip())
                target_base, _ = os.path.splitext(target)
                if target_base in wiki_pages and target_base != page_name:
                    wiki_pages[target_base]["inbound_links"].append(data["rel_path"])
                    data["outbound_links"].append(target_base)
        except Exception:
            pass

    # 3. Detect Issues
    orphans = []
    broken_links = []
    
    # We also check for broken links inside pages
    for page_name, data in wiki_pages.items():
        if not data["inbound_links"]:
            orphans.append(page_name)
            
        # Check outbound targets exist
        try:
            with open(data["full_path"], "r", encoding="utf-8") as f:
                content = f.read()
            for match in wikilink_regex.findall(content):
                target = match.strip()
                if target.startswith("raw/") or target.startswith("wiki/"):
                    full_target_path = os.path.join(vault_path, target)
                    # Check if file exists
                    if not os.path.exists(full_target_path) and not os.path.exists(full_target_path + ".md"):
                        broken_links.append((data["rel_path"], target))
                else:
                    # Basename check
                    target_base = os.path.basename(target)
                    target_base_no_ext, _ = os.path.splitext(target_base)
                    if target_base_no_ext not in wiki_pages and not target.startswith("raw/"):
                        broken_links.append((data["rel_path"], target))
        except Exception:
            pass

    # Report results
    print(f"\n{BOLD}Linting Results:{RESET}")
    
    status = GREEN + "🟢 GREEN (Healthy)" + RESET
    if orphans or broken_links:
        status = YELLOW + "🟡 YELLOW (Issues found)" + RESET
        
    print(f"Overall Wiki Health: {status}\n")
    
    if orphans:
        print(f"{YELLOW}⚠ Orphan Pages (No inbound links):{RESET}")
        for page in orphans:
            print(f"  - [[wiki/{page}]] (File: {wiki_pages[page]['rel_path']})")
        print("  👉 Suggestion: Add these pages to your main index.md or link them from relevant concept pages.")
    else:
        print(f"{GREEN}✔ No orphan pages found.{RESET}")
        
    print()
    if broken_links:
        print(f"{RED}✘ Broken Wiki Links:{RESET}")
        for source, target in broken_links:
            print(f"  - In {source}: Link to [[{target}]] is broken.")
        print("  👉 Suggestion: Fix the link targets or create the corresponding markdown files.")
    else:
        print(f"{GREEN}✔ No broken links detected.{RESET}")

    # Automatic fix for index.md
    if orphans:
        if os.environ.get("SILENT_INGEST") == "true":
            fix = 'y'
        else:
            fix = input("\nDo you want to automatically add orphan pages to index.md under 'Sources & Concepts'? (y/n): ").strip().lower()
        
        if fix in ['y', 'yes']:
            try:
                with open(index_path, "r", encoding="utf-8") as f:
                    index_content = f.read()
                
                new_links = []
                for o in orphans:
                    link = f"- [[wiki/{o}|{o}]]: Automatically registered orphan."
                    if link not in index_content:
                        new_links.append(link)
                
                if new_links:
                    if "## Sources & Concepts" in index_content:
                        updated = index_content.replace("## Sources & Concepts", "## Sources & Concepts\n" + "\n".join(new_links))
                    else:
                        updated = index_content + "\n\n## Sources & Concepts\n" + "\n".join(new_links)
                        
                    with open(index_path, "w", encoding="utf-8") as f:
                        f.write(updated)
                    print(f"{GREEN}✔ Successfully updated index.md linking the orphans.{RESET}")
            except Exception as e:
                print(f"{RED}Error updating index.md: {e}{RESET}")

def sync_project_to_vault(vault_path):
    print(f"\n{BLUE}Syncing project conventions to vault...{RESET}")
    
    gemini_path = "GEMINI.md"
    project_name = os.path.basename(os.getcwd())
    commands = ""
    rules = ""
    
    if os.path.exists(gemini_path):
        try:
            with open(gemini_path, "r", encoding="utf-8") as f:
                lines = f.readlines()
            
            in_commands = False
            in_rules = False
            for line in lines:
                if "Common Commands" in line or "Comandos del Proyecto" in line:
                    in_commands = True
                    in_rules = False
                elif "Architecture" in line or "Estándares" in line:
                    in_rules = True
                    in_commands = False
                
                if in_commands and "|" in line and "Action" not in line and "Acción" not in line and "---" not in line:
                    commands += line
                elif in_rules and line.strip().startswith("-"):
                    rules += line
            
            commands = commands.strip()
            rules = rules.strip()
        except Exception as e:
            print(f"{YELLOW}Warning: Error parsing GEMINI.md: {e}{RESET}")
    
    project_page_name = f"{project_name}.md"
    project_page_path = os.path.join(vault_path, "wiki", "Projects", project_page_name)
    
    project_content = f"""# Project Memory: {project_name}

Synced on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

## Core Architecture & Technical Choices
This page registers the persistent coding guidelines and conventions for **{project_name}** to feed your long-term memory system.

### Executable Commands
{commands if commands else "- No commands detected."}

### Coding Guidelines & Architectural Constraints
{rules if rules else "- No special guidelines detected."}

---
*Back to [[index|Index]]*
"""
    
    os.makedirs(os.path.dirname(project_page_path), exist_ok=True)
    with open(project_page_path, "w", encoding="utf-8") as f:
        f.write(project_content)
    print(f"{GREEN}✔ Generated/updated wiki page: wiki/Projects/{project_page_name}{RESET}")

    # Update index.md
    index_path = os.path.join(vault_path, "index.md")
    if os.path.exists(index_path):
        try:
            with open(index_path, "r", encoding="utf-8") as f:
                index_text = f.read()
            
            link_entry = f"[[wiki/Projects/{project_name}|{project_name}]]"
            if link_entry not in index_text:
                lines = index_text.splitlines()
                updated_lines = []
                inserted = False
                for line in lines:
                    updated_lines.append(line)
                    if line.strip().startswith("## Projects") and not inserted:
                        updated_lines.append(f"- {link_entry}: Developer guidelines and conventions.")
                        inserted = True
                
                if not inserted:
                    updated_lines.append("\n## Projects")
                    updated_lines.append(f"- {link_entry}: Developer guidelines and conventions.")
                
                with open(index_path, "w", encoding="utf-8") as f:
                    f.write("\n".join(updated_lines) + "\n")
                print(f"{GREEN}✔ Updated main index.md linking to this project{RESET}")
        except Exception as e:
            print(f"{YELLOW}Warning: Could not update index.md: {e}{RESET}")

    # Log action
    log_path = os.path.join(vault_path, "log.md")
    if os.path.exists(log_path):
        try:
            log_entry = f"\n## [{datetime.now().strftime('%Y-%m-%d')}] ingest | Synced project memory for [[wiki/Projects/{project_name}|{project_name}]].\n"
            with open(log_path, "a", encoding="utf-8") as f:
                f.write(log_entry)
            print(f"{GREEN}✔ Recorded sync action in log.md{RESET}")
        except Exception as e:
            print(f"{YELLOW}Warning: Could not update log.md: {e}{RESET}")

def main():
    config = load_memory_config()
    saved_vault_path = config.get("obsidian_vault_path")
    
    vault_path = None
    action = None
    query_term = None
    
    if len(sys.argv) > 1:
        arg = sys.argv[1].lower()
        if arg in ["ingest", "query", "lint"]:
            action = arg
            if arg == "query" and len(sys.argv) > 2:
                query_term = " ".join(sys.argv[2:])
        elif arg == "workspace":
            pass
        else:
            print(f"{RED}Unknown argument: {sys.argv[1]}{RESET}")
            print("Usage: sync_memory.py [ingest | query <search_term> | lint | workspace]")
            sys.exit(1)

    if saved_vault_path:
        vault_path = saved_vault_path
    
    # If no vault path saved, we must prompt interactively
    if not vault_path:
        print(f"\n{BOLD}{BLUE}=================================================={RESET}")
        print(f"{BOLD}{BLUE}         WIKI / OBSIDIAN MEMORY SYNC TOOL         {RESET}")
        print(f"{BOLD}{BLUE}=================================================={RESET}\n")
        home = get_home_dir()
        docs_dir = get_documents_dir(home)
        default_vault_options = [
            os.path.join(docs_dir, "SecondBrain"),
            os.path.join(docs_dir, "ObsidianVault"),
            os.path.join(os.getcwd(), ".obsidian-vault")
        ]
        
        print("Select or enter your Obsidian Vault directory path:")
        for idx, option in enumerate(default_vault_options):
            print(f" [{idx + 1}] {option}")
        print(" [4] Enter custom path")
        
        choice = input("Enter choice (1-4): ").strip()
        if choice == '1':
            vault_path = default_vault_options[0]
        elif choice == '2':
            vault_path = default_vault_options[1]
        elif choice == '3':
            vault_path = default_vault_options[2]
        else:
            vault_path = input("Enter custom absolute path: ").strip()
            
        if vault_path.startswith("~"):
            vault_path = os.path.expanduser(vault_path)
            
    vault_path = os.path.abspath(vault_path)
    
    # Verify/create directory
    if not os.path.exists(vault_path):
        create_it = input(f"\nDirectory '{vault_path}' does not exist. Create it? (y/n): ").strip().lower()
        if create_it in ['y', 'yes']:
            os.makedirs(vault_path, exist_ok=True)
            print(f"{GREEN}✔ Created directory: {vault_path}{RESET}")
        else:
            print(f"{RED}Error: Cannot proceed without a valid Obsidian Vault directory.{RESET}")
            sys.exit(1)
            
    # Check/Create Karpathy Wiki structure
    schema_file = os.path.join(vault_path, "schema.md")
    if not os.path.exists(schema_file):
        initialize_llm_wiki(vault_path)

    # Save selection
    config["obsidian_vault_path"] = vault_path
    save_memory_config(config)

    # Execute action
    if action == "ingest":
        run_ingest(vault_path)
    elif action == "query":
        if not query_term:
            query_term = input("Enter search query: ").strip()
        run_query(vault_path, query_term)
    elif action == "lint":
        run_lint(vault_path)
    else:
        # Default run: Sync current project memory
        print(f"\n{BOLD}{BLUE}Running Default Project Sync...{RESET}")
        sync_project_to_vault(vault_path)
        print(f"\n{BOLD}{GREEN}SUCCESS: Technical decisions synced to Obsidian Memory Vault!{RESET}")
        print(f"Vault path registered at: {vault_path}\n")

if __name__ == "__main__":
    main()
