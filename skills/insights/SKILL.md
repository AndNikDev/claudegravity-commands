---
name: insights
description: Run this skill to audit and improve your AI-assisted development workflow by analyzing local execution history, tool usage patterns, and friction metrics.
---

# Workflow Analytics & Insights Audit

This skill executes a local audit of your past Antigravity sessions and history logs to identify workload distribution, tool usage frequencies, and development friction. It compiles a highly detailed, professional interactive HTML dashboard reporting these metrics and opens it directly in your browser.

## Audit & Verification Steps

### Phase 1: Automated History Scan
1. Launch the local history analytics script with the desired scope and timeframe:
   - **Unix/Linux/macOS**: `python3 [generate_insights.py](./scripts/generate_insights.py) [scope] [timeframe]`
   - **Windows**: `python [generate_insights.py](./scripts/generate_insights.py) [scope] [timeframe]` or `python3 [generate_insights.py](./scripts/generate_insights.py) [scope] [timeframe]`
   
   **Parameters**:
   - `scope`: `workspace` (default, filters only current project data) or `global` (combines all workspaces).
   - `timeframe`: `all` (default, all-time records) or `month` (limits to the last 30 days).

2. The script automatically parses the JSONL records based on these filters.


### Phase 2: Renders HTML Dashboard
1. The script writes a customized HTML dashboard file at `~/.gemini/antigravity-cli/insights_report.html` styling metrics, workload charts, and tool percentages.
2. It calls the standard Python browser launcher to **automatically open the HTML dashboard in your default browser**.

### Phase 3: Actionable Recommendations
- **Terminal Optimization**: If `run_command` counts are high, recommend adding direct task aliases to `GEMINI.md`.
- **Friction Alert**: If tool failure rates exceed 10%, recommend executing `/doctor` to audit sandbox permission configurations and settings.
- **Workflow Health**: Highlight areas of high success and suggest rules to enhance token efficiency.
