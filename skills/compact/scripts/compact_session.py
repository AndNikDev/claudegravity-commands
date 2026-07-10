#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import json
import sys
import re
import subprocess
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

def find_active_conversation_dir():
    brain_dir = os.path.join(get_home_dir(), ".gemini", "antigravity-cli", "brain")
    if not os.path.exists(brain_dir):
        return None
        
    # Get all subdirectories in brain/
    subdirs = []
    for d in os.listdir(brain_dir):
        full_path = os.path.join(brain_dir, d)
        if os.path.isdir(full_path) and not d.startswith(".") and d != "scratch":
            subdirs.append(full_path)
            
    if not subdirs:
        return None
        
    # Find the directory with the most recently modified transcript.jsonl
    most_recent_dir = None
    most_recent_time = 0
    
    for d in subdirs:
        transcript_path = os.path.join(d, ".system_generated", "logs", "transcript.jsonl")
        if os.path.exists(transcript_path):
            mtime = os.path.getmtime(transcript_path)
            if mtime > most_recent_time:
                most_recent_time = mtime
                most_recent_dir = d
                
    return most_recent_dir

def parse_transcript(transcript_path):
    print(f"{BLUE}Parsing conversation logs from: {transcript_path}...{RESET}")
    
    actions = []
    files_touched = set()
    user_requests = []
    
    try:
        with open(transcript_path, "r", encoding="utf-8") as f:
            for line in f:
                try:
                    step = json.loads(line)
                    step_type = step.get("type")
                    source = step.get("source")
                    content = step.get("content", "")
                    
                    if step_type == "USER_INPUT" and content:
                        # Extract user request prompts
                        cleaned_content = re.sub(r'<[^>]+>', '', content).strip()
                        if cleaned_content:
                            user_requests.append(cleaned_content)
                            
                    elif step_type == "PLANNER_RESPONSE":
                        tool_calls = step.get("tool_calls", [])
                        for tc in tool_calls:
                            name = tc.get("name")
                            args = tc.get("args", {})
                            if name in ["write_to_file", "replace_file_content", "multi_replace_file_content"]:
                                target = args.get("TargetFile") or args.get("AbsolutePath")
                                if target:
                                    files_touched.add(os.path.basename(target))
                            elif name == "view_file":
                                target = args.get("AbsolutePath")
                                if target:
                                    files_touched.add(os.path.basename(target))
                except Exception:
                    pass
    except Exception as e:
        print(f"{YELLOW}Warning: Could not parse transcript: {e}{RESET}")
        
    return {
        "user_requests": user_requests,
        "files_touched": sorted(list(files_touched))
    }

def main():
    print(f"\n{BOLD}{BLUE}=================================================={RESET}")
    print(f"{BOLD}{BLUE}          CONVERSATION COMPACT & SYNC TOOL        {RESET}")
    print(f"{BOLD}{BLUE}=================================================={RESET}\n")

    # Load Obsidian vault configuration
    config = load_memory_config()
    vault_path = config.get("obsidian_vault_path")
    
    if not vault_path or not os.path.exists(vault_path):
        print(f"{RED}Error: Obsidian Memory Vault path is not configured.{RESET}")
        print("Please run `/memory` first to set up and bind your Obsidian Vault.")
        sys.exit(1)

    # Get session name from argument or input
    session_name = "active_session"
    if len(sys.argv) > 1:
        session_name = sys.argv[1].replace(" ", "_")
    else:
        user_name = input("Enter a short name/topic for this session (e.g. refactor-api): ").strip()
        if user_name:
            session_name = user_name.replace(" ", "_")

    # Find the active conversation directory
    conv_dir = find_active_conversation_dir()
    if not conv_dir:
        print(f"{RED}Error: Could not locate active conversation logs directory.{RESET}")
        sys.exit(1)
        
    transcript_path = os.path.join(conv_dir, ".system_generated", "logs", "transcript.jsonl")
    if not os.path.exists(transcript_path):
        print(f"{RED}Error: Log transcript file not found at: {transcript_path}{RESET}")
        sys.exit(1)

    # Parse the log
    parsed = parse_transcript(transcript_path)
    
    # 1. Compile structured summary
    date_str = datetime.now().strftime('%Y-%m-%d')
    time_str = datetime.now().strftime('%H:%M:%S')
    filename = f"{date_str}_{session_name}.md"
    
    # Extract unique files and user prompts
    files_list_str = "\n".join([f"- `{f}`" for f in parsed["files_touched"]])
    if not files_list_str:
        files_list_str = "- No file modifications detected."
        
    prompts_list_str = "\n".join([f"- {p}" for p in parsed["user_requests"][-5:]]) # Last 5 prompts
    if not prompts_list_str:
        prompts_list_str = "- No user inputs parsed."

    raw_session_content = f"""# Conversation Session: {session_name}

- **Date**: {date_str}
- **Time**: {time_str}
- **Workspace**: {os.path.basename(os.getcwd())}

## Session Overview & Goals
The session focused on:
{prompts_list_str}

## Technical Achievements & Files Modified
The following codebase files were inspected or edited during this run:
{files_list_str}

## Core Decisions & Context
- [AI assistant: Please review the chat history and summarize the key technical decisions made here.]

## Outstanding & Next Steps
- [AI assistant: List any unfinished tasks or immediate next steps.]
"""

    # 2. Write the raw session file to the Obsidian Vault's raw folder
    raw_sessions_dir = os.path.join(vault_path, "raw", "Sessions")
    os.makedirs(raw_sessions_dir, exist_ok=True)
    raw_file_path = os.path.join(raw_sessions_dir, filename)
    
    with open(raw_file_path, "w", encoding="utf-8") as f:
        f.write(raw_session_content)
        
    print(f"\n{GREEN}✔ Saved raw session log in vault: raw/Sessions/{filename}{RESET}")

    # 3. Call sync_memory.py to perform silent ingestion and linting
    # We will pass a special environment variable to bypass the bulk ingest prompts
    print(f"\n{BLUE}Running automated memory ingestion & linking...{RESET}")
    env = os.environ.copy()
    env["SILENT_INGEST"] = "true"
    
    # Run sync_memory ingest
    python_cmd = sys.executable
    scripts_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "memory", "scripts")
    sync_script_path = os.path.join(scripts_dir, "sync_memory.py")
    
    if os.path.exists(sync_script_path):
        try:
            # Silent ingest
            subprocess.run([python_cmd, sync_script_path, "ingest"], env=env, check=True)
            # Silent lint
            subprocess.run([python_cmd, sync_script_path, "lint"], env=env, check=True)
            print(f"{GREEN}✔ Vault index.md, log.md and graph successfully updated.{RESET}")
        except subprocess.CalledProcessError as e:
            print(f"{YELLOW}Warning: Error executing automated vault update: {e}{RESET}")
    else:
        print(f"{YELLOW}Warning: sync_memory.py script not found at expected path: {sync_script_path}{RESET}")

    print(f"\n{BOLD}{GREEN}COMPACT SUCCESSFUL.{RESET}")
    print(f"{BOLD}Next steps for the agent/user:{RESET}")
    print(f" 1. AI Assistant: Read `raw/Sessions/{filename}` inside the Obsidian vault, summarize the decisions, and save it.")
    print(" 2. User: Run the native command `/clear` to reset the terminal and context window.")
    print(" 3. User: Start the new session by asking the AI to resume from the last compact note.")

if __name__ == "__main__":
    main()
