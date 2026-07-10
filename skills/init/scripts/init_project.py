#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import json
import sys

def detect_project_details():
    details = {
        "name": os.path.basename(os.getcwd()),
        "tech_stack": [],
        "commands": {
            "dev": "Not detected",
            "build": "Not detected",
            "test": "Not detected",
            "lint": "Not detected",
            "format": "Not detected",
            "db_migrate": "Not detected",
            "docker_run": "Not detected"
        },
        "guidelines": [],
        "directories": [],
        "dos": [],
        "donts": [],
        "configs_found": []
    }

    # Common directories to scan
    common_dirs = ["src", "app", "lib", "components", "pages", "tests", "test", "api", "public", "bin", "docs", "config"]
    for d in common_dirs:
        if os.path.isdir(d):
            details["directories"].append(d)

    # 1. CI/CD and DevOps detection
    if os.path.isdir(".github"):
        details["configs_found"].append("GitHub Actions (.github/)")
    if os.path.exists(".gitlab-ci.yml"):
        details["configs_found"].append("GitLab CI (.gitlab-ci.yml)")
    if os.path.exists("Dockerfile"):
        details["configs_found"].append("Docker (Dockerfile)")
        details["commands"]["docker_run"] = "docker build -t app . && docker run -p 8080:8080 app"
    if os.path.exists("docker-compose.yml"):
        details["configs_found"].append("Docker Compose (docker-compose.yml)")
        details["commands"]["docker_run"] = "docker compose up"

    # 2. Node.js / JS / TS detection
    if os.path.exists("package.json"):
        details["tech_stack"].append("Node.js")
        try:
            with open("package.json", "r", encoding="utf-8") as f:
                pkg = json.load(f)
                details["name"] = pkg.get("name", details["name"])
                
                # Detect package manager
                pkg_mgr = "npm"
                if os.path.exists("pnpm-lock.yaml") or os.path.exists("pnpm-workspace.yaml"):
                    pkg_mgr = "pnpm"
                elif os.path.exists("yarn.lock"):
                    pkg_mgr = "yarn"
                elif os.path.exists("package-lock.json"):
                    pkg_mgr = "npm"
                elif os.path.exists("bun.lockb"):
                    pkg_mgr = "bun"
                
                details["tech_stack"].append(f"Package Manager: {pkg_mgr}")
                
                # Detect scripts
                scripts = pkg.get("scripts", {})
                for cmd_name in ["dev", "start", "build", "test", "lint", "format"]:
                    if cmd_name in scripts:
                        if cmd_name in ["dev", "start"]:
                            details["commands"]["dev"] = f"{pkg_mgr} run {cmd_name}"
                        elif cmd_name == "build":
                            details["commands"]["build"] = f"{pkg_mgr} run build"
                        elif cmd_name == "test":
                            details["commands"]["test"] = f"{pkg_mgr} run test"
                        elif cmd_name == "lint":
                            details["commands"]["lint"] = f"{pkg_mgr} run lint"
                        elif cmd_name == "format":
                            details["commands"]["format"] = f"{pkg_mgr} run format"
                
                # Database check
                deps = {**pkg.get("dependencies", {}), **pkg.get("devDependencies", {})}
                if "prisma" in deps:
                    details["configs_found"].append("Prisma ORM")
                    details["commands"]["db_migrate"] = f"{pkg_mgr} exec prisma migrate dev"
                    details["guidelines"].append("Always run `prisma generate` after modifying `schema.prisma`.")
                
                # Framework detection
                if "next" in deps:
                    has_app = os.path.isdir("app") or (os.path.isdir("src") and os.path.isdir(os.path.join("src", "app")))
                    router = "App Router" if has_app else "Pages Router"
                    details["tech_stack"].append(f"Next.js ({router})")
                    details["guidelines"].append("Default to React Server Components (RSC). Use 'use client' only when interactive state is required.")
                    details["dos"].append("Use Next.js built-in routing, image optimization (`next/image`), and font loading.")
                    details["donts"].append("Do not use legacy `next/router` imports in the `app` directory; use `next/navigation` instead.")
                elif "react" in deps:
                    details["tech_stack"].append("React")
                    details["guidelines"].append("Use functional React components with Hooks. Keep state close to where it is used.")
                    details["dos"].append("Implement clear prop-types or TS interfaces for all components.")
                elif "vue" in deps:
                    details["tech_stack"].append("Vue.js")
                    details["guidelines"].append("Use Vue 3 Composition API with `<script setup>` syntax.")
                elif "express" in deps:
                    details["tech_stack"].append("Express.js")
                    details["guidelines"].append("Ensure proper asynchronous error handling using middleware.")

                if "typescript" in deps or os.path.exists("tsconfig.json"):
                    details["tech_stack"].append("TypeScript")
                    details["guidelines"].append("Strict typing enabled. Avoid using `any` type casts wherever possible.")
                    details["dos"].append("Define explicit return types for public-facing API helper functions.")
                    
        except Exception:
            pass

    # 3. Python detection
    py_files = [f for f in os.listdir(".") if f.endswith(".py")] or os.path.isdir("app") or os.path.isdir("src")
    if os.path.exists("requirements.txt") or os.path.exists("pyproject.toml") or os.path.exists("Pipfile") or py_files:
        details["tech_stack"].append("Python")
        
        # Check tool chain
        if os.path.exists("pyproject.toml"):
            details["tech_stack"].append("Poetry/Flit (pyproject.toml)")
            details["commands"]["build"] = "poetry build"
            details["commands"]["test"] = "poetry run pytest"
            details["commands"]["lint"] = "poetry run ruff check ."
            details["commands"]["format"] = "poetry run black ."
        elif os.path.exists("requirements.txt"):
            details["tech_stack"].append("pip (requirements.txt)")
            details["commands"]["test"] = "pytest"
            
        # Check frameworks
        if os.path.exists("manage.py"):
            details["tech_stack"].append("Django")
            details["commands"]["dev"] = "python manage.py runserver"
            details["commands"]["db_migrate"] = "python manage.py migrate"
            details["dos"].append("Optimize Django ORM queries to avoid N+1 query issues by using `select_related` and `prefetch_related`.")
        elif os.path.exists("app/main.py") or os.path.exists("main.py"):
            details["tech_stack"].append("FastAPI / Flask")
            details["commands"]["dev"] = "uvicorn main:app --reload"

        details["guidelines"].append("Adhere strictly to PEP 8 styling conventions for readability.")
        details["dos"].append("Utilize explicit Python Type Hints on all function signatures.")

    # 4. Rust detection
    if os.path.exists("Cargo.toml"):
        details["tech_stack"].append("Rust")
        details["commands"]["dev"] = "cargo run"
        details["commands"]["build"] = "cargo build --release"
        details["commands"]["test"] = "cargo test"
        details["commands"]["lint"] = "cargo clippy"
        details["commands"]["format"] = "cargo fmt"
        details["guidelines"].append("Write idiomatic Rust. Use explicit error handling with `Result` and `Option` instead of `.unwrap()` or `.expect()`.")
        details["dos"].append("Document public functions, structs, and modules using docstrings (`///`).")
        details["donts"].append("Do not use `unsafe` blocks unless absolutely required for performance or FFI, and document the safety invariants.")

    # 5. Go detection
    if os.path.exists("go.mod"):
        details["tech_stack"].append("Go")
        details["commands"]["dev"] = "go run ."
        details["commands"]["build"] = "go build -o bin/app"
        details["commands"]["test"] = "go test ./..."
        details["commands"]["lint"] = "golangci-lint run"
        details["commands"]["format"] = "go fmt ./..."
        details["guidelines"].append("Follow official Go conventions outlined in 'Effective Go'.")
        details["dos"].append("Check and handle all returned errors explicitly.")

    # Default fallbacks for common commands
    cmd_fallbacks = {
        "dev": "# Command to run the development server",
        "build": "# Command to compile or build the project",
        "test": "# Command to execute the test suite",
        "lint": "# Command to run static analysis or linter",
        "format": "# Command to format codebase files"
    }
    for key, fallback in cmd_fallbacks.items():
        if details["commands"][key] == "Not detected":
            details["commands"][key] = fallback

    return details

def generate_gemini_md(details):
    tech_stack_str = ", ".join(details["tech_stack"]) if details["tech_stack"] else "Not identified"
    configs_str = ", ".join(details["configs_found"]) if details["configs_found"] else "None detected"
    
    directories_list = []
    for d in details["directories"]:
        desc = "Primary application source files" if d in ["src", "app"] else "Project documentation" if d == "docs" else "Workspace configuration files" if d == "config" else f"Contains {d} assets/files"
        directories_list.append(f"- `{d}/`: {desc}.")
    
    directories_str = "\n".join(directories_list)
    if not directories_str:
        directories_str = "- `src/`: Core source files.\n- `tests/`: Project test suite."

    guidelines_str = "\n".join([f"- {g}" for g in details["guidelines"]])
    if not guidelines_str:
        guidelines_str = "- Maintain code modularity and write highly-testable logical units.\n- Keep documentation and API specifications up-to-date."

    dos_str = "\n".join([f"- **Do:** {d}" for d in details["dos"]])
    if not dos_str:
        dos_str = "- **Do:** Write unit tests for all new functionalities and extensions.\n- **Do:** Handle exceptions explicitly and log structured debugging details."

    donts_str = "\n".join([f"- **Don't:** {d}" for d in details["donts"]])
    if not donts_str:
        donts_str = "- **Don't:** Commit private keys, API secrets, or credentials to version control.\n- **Don't:** Leave commented-out dead code or temporary debugging statements in production builds."

    # Extra database or docker commands if available
    extra_commands_row = ""
    if details["commands"]["db_migrate"] != "Not detected":
        extra_commands_row += f"\n| **Database Migrations** | `{details['commands']['db_migrate']}` |"
    if details["commands"]["docker_run"] != "Not detected":
        extra_commands_row += f"\n| **Docker Run/Up** | `{details['commands']['docker_run']}` |"

    content = f"""# Project Specification: {details['name']}

This file (`GEMINI.md`) acts as the single source of truth for code standards, conventions, and common tasks in this repository. The AI assistant loads this context during execution to align with local development preferences.

---

## 🛠️ Technology Stack
- **Detected Runtime/Languages**: {tech_stack_str}
- **Detected Tooling & Frameworks**: {configs_str}

---

## 💻 Common Commands

Use these standard commands to perform routine development tasks:

| Target Action | Executable Command |
| :--- | :--- |
| **Development Server** | `{details['commands']['dev']}` |
| **Production Build** | `{details['commands']['build']}` |
| **Test Execution** | `{details['commands']['test']}` |
| **Code Linting** | `{details['commands']['lint']}` |
| **Code Formatting** | `{details['commands']['format']}` |{extra_commands_row}

---

## 📐 Architecture & Coding Guidelines
{guidelines_str}

---

## 📁 Key Directories & File Layout
{directories_str}

---

## 🚀 Best Practices (Do's and Don'ts)
{dos_str}
{donts_str}

---

## 🤖 AI Assistant Optimization Rules
- **Token Conservation**: Read specific files instead of listing whole directories to save context.
- **Continuous Validation**: Always run `{details['commands']['test'].replace('# ', '')}` immediately after editing code to ensure no regressions are introduced.
- **Standard Tool Usage**: Prefer precise file editing APIs and read operations rather than generic shell execution whenever possible.
"""
    return content

def main():
    details = detect_project_details()
    content = generate_gemini_md(details)
    
    with open("GEMINI.md", "w", encoding="utf-8") as f:
        f.write(content)
        
    print("SUCCESS: GEMINI.md successfully generated at the workspace root!")

if __name__ == "__main__":
    main()
