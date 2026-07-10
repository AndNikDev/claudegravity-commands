#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import json
import sys
import socket
import shutil
import subprocess

# Color definitions (ANSI)
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
BLUE = "\033[94m"
BOLD = "\033[1m"
RESET = "\033[0m"

# Windows support (disable colors if not supported or not running in a terminal)
if os.name == 'nt':
    # Try enabling VT100 processing in Windows Terminal
    try:
        import ctypes
        kernel32 = ctypes.windll.kernel32
        kernel32.SetConsoleMode(kernel32.GetStdHandle(-11), 7)
    except Exception:
        # Fallback to no colors if it fails
        GREEN = YELLOW = RED = BLUE = BOLD = RESET = ""

def check_endpoint(host, port=443, timeout=3):
    try:
        socket.setdefaulttimeout(timeout)
        socket.socket(socket.AF_INET, socket.SOCK_STREAM).connect((host, port))
        return True
    except Exception:
        return False

def get_cli_version():
    try:
        result = subprocess.run(["agy", "--help"], capture_output=True, text=True, timeout=2)
        # Search for version or check if successful
        if result.returncode == 0 or "Usage" in result.stdout:
            return "Available"
    except Exception:
        pass
    return "Not Found"

def run_diagnostics():
    report = []
    has_failed = False
    
    print(f"\n{BOLD}{BLUE}=================================================={RESET}")
    print(f"{BOLD}{BLUE}       ANTIGRAVITY SYSTEM DIAGNOSTICS REPORT      {RESET}")
    print(f"{BOLD}{BLUE}=================================================={RESET}\n")

    # 1. API Credentials Check
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key:
        # Mask the key
        masked = api_key[:4] + "..." + api_key[-4:] if len(api_key) > 8 else "****"
        report.append(("API Key Status", GREEN + "✔ Present (" + masked + ")" + RESET, "Credentials verified in environment."))
    else:
        # Look for local .env files
        env_found = False
        if os.path.exists(".env"):
            try:
                with open(".env", "r", encoding="utf-8") as f:
                    for line in f:
                        if line.strip().startswith("GEMINI_API_KEY"):
                            env_found = True
                            break
            except Exception:
                pass
        
        if env_found:
            report.append(("API Key Status", GREEN + "✔ Present (Local .env)" + RESET, "Detected inside local workspace .env file."))
        else:
            report.append(("API Key Status", RED + "✘ Missing" + RESET, "GEMINI_API_KEY environment variable is not defined."))
            has_failed = True

    # 2. Endpoint Connectivity Check
    api_host = "generativelanguage.googleapis.com"
    connected = check_endpoint(api_host)
    if connected:
        report.append(("Network Connectivity", GREEN + "✔ Connected" + RESET, f"Google Gemini API endpoint ({api_host}) is reachable."))
    else:
        report.append(("Network Connectivity", RED + "✘ Offline" + RESET, f"Unable to reach Google Gemini API endpoint ({api_host}). Check proxy/firewall."))
        has_failed = True

    # 3. CLI Binary Check
    cli_status = get_cli_version()
    if cli_status == "Available":
        report.append(("CLI Executable (agy)", GREEN + "✔ Available" + RESET, "Command 'agy' is in your system PATH."))
    else:
        report.append(("CLI Executable (agy)", YELLOW + "⚠ Warning" + RESET, "Command 'agy' not found in PATH. You may need to run it from its install directory."))

    # 4. Settings JSON Validation
    home = os.path.expanduser("~")
    settings_path = os.path.join(home, ".gemini", "antigravity-cli", "settings.json")
    
    if os.path.exists(settings_path):
        try:
            with open(settings_path, "r", encoding="utf-8") as f:
                settings = json.load(f)
            report.append(("Settings Configuration", GREEN + "✔ Valid" + RESET, "settings.json is parsed successfully."))
            
            # Check Workspace Trust
            cwd_norm = os.path.normcase(os.path.normpath(os.getcwd()))
            trusted = settings.get("trustedWorkspaces", [])
            # Direct match or parent directories
            is_trusted = False
            for tw in trusted:
                tw_norm = os.path.normcase(os.path.normpath(tw))
                if cwd_norm == tw_norm or cwd_norm.startswith(tw_norm + os.sep):
                    is_trusted = True
                    break
            
            if is_trusted:
                report.append(("Workspace Trust Status", GREEN + "✔ Trusted" + RESET, "Current working directory is trusted."))
            else:
                report.append(("Workspace Trust Status", YELLOW + "⚠ Untrusted" + RESET, "CWD is not explicitly in trustedWorkspaces. Some permissions might prompt."))
                
        except json.JSONDecodeError as e:
            report.append(("Settings Configuration", RED + "✘ Corrupt" + RESET, f"JSON syntax error in settings.json: {e.msg} on line {e.lineno}."))
            has_failed = True
        except Exception as e:
            report.append(("Settings Configuration", RED + "✘ Read Error" + RESET, f"Unable to read settings.json: {str(e)}."))
            has_failed = True
    else:
        report.append(("Settings Configuration", YELLOW + "⚠ Missing" + RESET, f"No settings.json found at {settings_path}. Defaults will be used."))

    # 5. Core Development Utilities Check
    missing_tools = []
    for tool in ["git", "node", "python3" if os.name != 'nt' else "python"]:
        if not shutil.which(tool):
            missing_tools.append(tool)
            
    if not missing_tools:
        report.append(("System Toolchain", GREEN + "✔ Ready" + RESET, "All essential developer tools (git, node, python) are available."))
    else:
        report.append(("System Toolchain", YELLOW + "⚠ Incomplete" + RESET, f"Missing CLI utilities: {', '.join(missing_tools)}."))

    # Write report formatted as a table
    print(f"{BOLD}{'Component/Check':<30} | {'Status':<16} | {'Diagnostics/Details'}{RESET}")
    print("-" * 80)
    for row in report:
        print(f"{row[0]:<30} | {row[1]:<25} | {row[2]}")
        
    print(f"\n{BOLD}{BLUE}=================================================={RESET}")
    
    if has_failed:
        print(f"{BOLD}{RED}STATUS: Issues Detected. Please resolve the failing checks (✘) above to restore full system capabilities.{RESET}")
        return 1
    else:
        print(f"{BOLD}{GREEN}STATUS: All core systems are green and functioning within specifications.{RESET}")
        return 0

if __name__ == "__main__":
    sys.exit(run_diagnostics())
