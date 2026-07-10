---
name: doctor
description: Run this skill to inspect, diagnose, and troubleshoot the current Antigravity CLI environment, API access, settings, and workspace trust permissions.
---

# System Diagnostics & Health Check Protocol

This skill executes a series of system audits to diagnose the local installation, verify environment credentials, validate configuration schemas, and ensure the AI assistant has all necessary workspace permissions to operate.

## Diagnostics Checklist & Verification Steps

### Phase 1: Automated Diagnostics Check
1. Execute the cross-platform system diagnostic script based on the current operating system:
   - **Unix/Linux/macOS**: `python3 [doctor_diagnostics.py](./scripts/doctor_diagnostics.py)`
   - **Windows**: `python [doctor_diagnostics.py](./scripts/doctor_diagnostics.py)` or `python3 [doctor_diagnostics.py](./scripts/doctor_diagnostics.py)`

### Phase 2: Manual Check & Reporting
1. Examine the CLI output of the diagnostics script.
2. If any failure (✘) or warning (⚠) is found:
   - Provide the user with the corresponding troubleshooting guide.
   - For missing API keys, direct the user to obtain an API key from Vertex AI / Google AI Studio.
   - For untrusted workspace flags, explain how they can update their `settings.json` file.
3. Output the final summary report as a clean table to the user.

