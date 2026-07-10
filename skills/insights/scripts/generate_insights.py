#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import json
import re
import sys
import webbrowser
from collections import Counter, defaultdict
from datetime import datetime, timedelta

# Color formatting
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
BLUE = "\033[94m"
BOLD = "\033[1m"
RESET = "\033[0m"

if os.name == 'nt':
    try:
        import ctypes
        kernel32 = ctypes.windll.kernel32
        kernel32.SetConsoleMode(kernel32.GetStdHandle(-11), 7)
    except Exception:
        GREEN = YELLOW = RED = BLUE = BOLD = RESET = ""

def get_home_dir():
    return os.path.expanduser("~")

def generate_svg_trend(prompt_by_date):
    if not prompt_by_date:
        return ""
        
    sorted_dates = sorted(prompt_by_date.keys())[-10:]  # Last 10 days
    if not sorted_dates:
        return ""
        
    max_val = max([prompt_by_date[d] for d in sorted_dates]) if sorted_dates else 1
    if max_val == 0:
        max_val = 1
        
    # SVG Dimensions
    width = 600
    height = 150
    padding = 20
    
    chart_width = width - (padding * 2)
    chart_height = height - (padding * 2)
    
    points = []
    labels = []
    
    for idx, d in enumerate(sorted_dates):
        x = padding + (idx * (chart_width / (len(sorted_dates) - 1 if len(sorted_dates) > 1 else 1)))
        val = prompt_by_date[d]
        y = (height - padding) - ((val / max_val) * chart_height)
        points.append(f"{x},{y}")
        # Format date for label
        try:
            lbl = datetime.strptime(d, "%Y-%m-%d").strftime("%b %d")
        except Exception:
            lbl = d
        labels.append((x, lbl, val))
        
    points_str = " ".join(points)
    
    grid_lines = ""
    for i in range(4):
        y = padding + (i * (chart_height / 3))
        grid_lines += f'<line x1="{padding}" y1="{y}" x2="{width - padding}" y2="{y}" stroke="rgba(255,255,255,0.03)" stroke-width="1"/>'
        
    svg = f"""
    <svg viewBox="0 0 {width} {height}" class="trend-chart" style="width: 100%; height: auto; display: block; overflow: visible;">
        <defs>
            <linearGradient id="chartGlow" x1="0" y1="0" x2="0" y2="1">
                <stop offset="0%" stop-color="#6366f1" stop-opacity="0.2"/>
                <stop offset="100%" stop-color="#6366f1" stop-opacity="0.0"/>
            </linearGradient>
        </defs>
        {grid_lines}
        <!-- Fill Area -->
        <polygon points="{padding},{height - padding} {points_str} {width - padding},{height - padding}" fill="url(#chartGlow)" />
        <!-- Trend Line -->
        <polyline fill="none" stroke="#6366f1" stroke-width="3" points="{points_str}" stroke-linecap="round" stroke-linejoin="round"/>
        <!-- Data Dots & Labels -->
    """
    for x, lbl, val in labels:
        svg += f"""
        <circle cx="{x}" cy="{(height - padding) - ((val / max_val) * chart_height)}" r="4" fill="#22d3ee" stroke="#0b0d19" stroke-width="2"/>
        <text x="{x}" y="{height - 5}" font-size="8" fill="var(--text-muted)" text-anchor="middle">{lbl}</text>
        <text x="{x}" y="{(height - padding) - ((val / max_val) * chart_height) - 8}" font-size="8" font-weight="bold" fill="#f3f4f6" text-anchor="middle">{val}</text>
        """
    svg += "</svg>"
    return svg

def generate_html_report(stats, output_path):
    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Antigravity Dev-Insights Dashboard</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&display=swap" rel="stylesheet">
    <style>
        :root {{
            --bg-color: #080a13;
            --panel-bg: rgba(16, 21, 41, 0.75);
            --border-color: rgba(255, 255, 255, 0.05);
            --border-hover: rgba(99, 102, 241, 0.2);
            --primary-gradient: linear-gradient(135deg, #6366f1 0%, #a855f7 100%);
            --accent-gradient: linear-gradient(135deg, #06b6d4 0%, #10b981 100%);
            --text-main: #f3f4f6;
            --text-muted: #8492a6;
            --success-color: #10b981;
            --warning-color: #f59e0b;
            --error-color: #ef4444;
            --success-bg: rgba(16, 185, 129, 0.08);
            --warning-bg: rgba(245, 158, 11, 0.08);
            --error-bg: rgba(239, 68, 68, 0.08);
            --glow-color: rgba(99, 102, 241, 0.12);
        }}

        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: 'Outfit', sans-serif;
        }}

        body {{
            background-color: var(--bg-color);
            color: var(--text-main);
            padding: 2rem;
            min-height: 100vh;
            background-image: radial-gradient(circle at 10% 10%, rgba(99, 102, 241, 0.15) 0%, transparent 50%),
                              radial-gradient(circle at 90% 90%, rgba(6, 182, 212, 0.1) 0%, transparent 50%);
            background-attachment: fixed;
        }}

        .container {{
            max-width: 1300px;
            margin: 0 auto;
        }}

        header {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 2.5rem;
            padding-bottom: 1.5rem;
            border-bottom: 1px solid var(--border-color);
        }}

        .header-title-container {{
            display: flex;
            flex-direction: column;
            gap: 0.5rem;
        }}

        h1 {{
            font-size: 2.25rem;
            font-weight: 700;
            background: linear-gradient(to right, #818cf8, #c084fc, #22d3ee);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            letter-spacing: -0.02em;
        }}

        .badges {{
            display: flex;
            gap: 0.75rem;
            align-items: center;
            margin-top: 0.25rem;
        }}

        .badge {{
            padding: 0.3rem 0.8rem;
            border-radius: 20px;
            font-size: 0.8rem;
            font-weight: 700;
            letter-spacing: 0.02em;
            display: flex;
            align-items: center;
            gap: 0.35rem;
        }}

        .badge-scope {{
            background: rgba(99, 102, 241, 0.15);
            color: #a5b4fc;
            border: 1px solid rgba(99, 102, 241, 0.2);
        }}

        .badge-time {{
            background: rgba(6, 182, 212, 0.15);
            color: #67e8f9;
            border: 1px solid rgba(6, 182, 212, 0.2);
        }}

        .timestamp {{
            font-size: 0.9rem;
            color: var(--text-muted);
        }}

        /* Metrics Grid */
        .metrics-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
            gap: 1.5rem;
            margin-bottom: 2.5rem;
        }}

        .card {{
            background: var(--panel-bg);
            border: 1px solid var(--border-color);
            border-radius: 16px;
            padding: 1.75rem;
            backdrop-filter: blur(16px);
            box-shadow: 0 4px 30px rgba(0, 0, 0, 0.4);
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
            position: relative;
            overflow: hidden;
        }}

        .card:hover {{
            transform: translateY(-4px);
            box-shadow: 0 12px 30px var(--glow-color);
            border-color: var(--border-hover);
        }}

        .card::before {{
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 3px;
            background: var(--primary-gradient);
            opacity: 0;
            transition: opacity 0.3s;
        }}

        .card:hover::before {{
            opacity: 1;
        }}

        .card-title {{
            font-size: 0.85rem;
            color: var(--text-muted);
            text-transform: uppercase;
            letter-spacing: 0.08em;
            margin-bottom: 0.75rem;
            font-weight: 600;
        }}

        .card-value {{
            font-size: 2.5rem;
            font-weight: 700;
            letter-spacing: -0.03em;
        }}

        .value-accent {{
            background: var(--primary-gradient);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }}

        /* Panels Grid */
        .panel-grid {{
            display: grid;
            grid-template-columns: 1.8fr 1.2fr;
            gap: 2rem;
            margin-bottom: 2.5rem;
        }}

        @media (max-width: 1000px) {{
            .panel-grid {{
                grid-template-columns: 1fr;
            }}
        }}

        .panel-title {{
            font-size: 1.35rem;
            font-weight: 700;
            margin-bottom: 1.5rem;
            color: var(--text-main);
            border-left: 4px solid #6366f1;
            padding-left: 0.75rem;
            letter-spacing: -0.01em;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }}

        /* SVG Trend Chart Styling */
        .trend-chart-container {{
            background: rgba(255, 255, 255, 0.01);
            border: 1px solid var(--border-color);
            border-radius: 12px;
            padding: 1.25rem;
            margin-bottom: 1.75rem;
        }}

        /* Progress bars */
        .bar-chart {{
            display: flex;
            flex-direction: column;
            gap: 1.25rem;
        }}

        .bar-row {{
            display: flex;
            flex-direction: column;
            gap: 0.5rem;
        }}

        .bar-label {{
            font-size: 0.95rem;
            display: flex;
            justify-content: space-between;
            font-weight: 500;
        }}

        .bar-container {{
            background: rgba(255, 255, 255, 0.03);
            height: 12px;
            border-radius: 6px;
            overflow: hidden;
            border: 1px solid rgba(255, 255, 255, 0.03);
        }}

        .bar-fill {{
            background: var(--primary-gradient);
            height: 100%;
            border-radius: 6px;
        }}

        /* Table custom styling */
        table {{
            width: 100%;
            border-collapse: collapse;
            margin-top: 0.5rem;
        }}

        th, td {{
            text-align: left;
            padding: 1rem;
            border-bottom: 1px solid var(--border-color);
        }}

        th {{
            color: var(--text-muted);
            font-weight: 600;
            font-size: 0.85rem;
            text-transform: uppercase;
            letter-spacing: 0.05em;
        }}

        td {{
            font-size: 0.95rem;
        }}

        tr:hover td {{
            background: rgba(255, 255, 255, 0.01);
        }}

        .status-badge {{
            padding: 0.25rem 0.75rem;
            border-radius: 20px;
            font-size: 0.8rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.03em;
        }}

        .status-success {{
            background: var(--success-bg);
            color: var(--success-color);
        }}

        .status-warning {{
            background: var(--warning-bg);
            color: var(--warning-color);
        }}

        .status-error {{
            background: var(--error-bg);
            color: var(--error-color);
        }}

        /* Recommendations list */
        .alerts-section {{
            display: flex;
            flex-direction: column;
            gap: 1.25rem;
        }}

        .alert-box {{
            padding: 1.5rem;
            border-radius: 12px;
            border: 1px solid var(--border-color);
            border-left: 5px solid transparent;
            font-size: 0.95rem;
            line-height: 1.6;
        }}

        .alert-info {{
            border-left-color: #6366f1;
            background: rgba(99, 102, 241, 0.03);
            color: #c7d2fe;
        }}

        .alert-warning {{
            border-left-color: var(--warning-color);
            background: rgba(245, 158, 11, 0.03);
            color: #fde68a;
        }}

        .alert-success {{
            border-left-color: var(--success-color);
            background: rgba(16, 185, 129, 0.03);
            color: #a7f3d0;
        }}

        .recommendation-header {{
            display: flex;
            align-items: center;
            gap: 0.5rem;
            font-weight: 700;
            margin-bottom: 0.5rem;
            font-size: 1.05rem;
            color: var(--text-main);
        }}
    </style>
</head>
<body>
    <div class="container">
        <header>
            <div class="header-title-container">
                <h1>⚡ Antigravity Dev-Insights Dashboard</h1>
                <div class="badges">
                    <span class="badge badge-scope">📌 Scope: {stats["scope_name"]}</span>
                    <span class="badge badge-time">📅 Period: {stats["timeframe_name"]}</span>
                </div>
            </div>
            <div class="timestamp">Generated on <b>{stats["date"]} {stats["time"]}</b></div>
        </header>

        <!-- Metrics Row -->
        <div class="metrics-grid">
            <div class="card">
                <div class="card-title">Prompts Submitted</div>
                <div class="card-value value-accent">{stats["total_prompts"]}</div>
            </div>
            <div class="card">
                <div class="card-title">Tool Runs</div>
                <div class="card-value">{stats["total_tool_calls"]}</div>
            </div>
            <div class="card">
                <div class="card-title">Target Workspaces</div>
                <div class="card-value value-accent">{stats["total_workspaces"]}</div>
            </div>
            <div class="card">
                <div class="card-title">Friction Rate</div>
                <div class="card-value" style="color: {stats['friction_color']}">{stats["friction_rate"]}%</div>
            </div>
        </div>

        <div class="panel-grid">
            <!-- Left Panel: Trends, Workspaces, Tools -->
            <div class="card">
                <div class="panel-title">Prompt Frequency Trend (Active Days)</div>
                <div class="trend-chart-container">
                    {stats["trend_svg"]}
                </div>

                <div class="panel-title">Workspace Workload Distribution</div>
                <div class="bar-chart" style="margin-bottom: 3rem;">
                    {stats["workspaces_bars"]}
                </div>

                <div class="panel-title">Tool Usage Breakdown</div>
                <div class="bar-chart">
                    {stats["tools_bars"]}
                </div>
            </div>

            <!-- Right Panel: Intelligent Recommendations -->
            <div class="card">
                <div class="panel-title">Intelligent Action Items</div>
                <div class="alerts-section">
                    {stats["recommendations"]}
                </div>
            </div>
        </div>

        <!-- Session Logs -->
        <div class="card" style="margin-bottom: 2.5rem;">
            <div class="panel-title">Recent Active Sessions Log</div>
            <div style="overflow-x: auto;">
                <table>
                    <thead>
                        <tr>
                            <th>Conversation ID</th>
                            <th>Workspace Name</th>
                            <th>Timestamp</th>
                            <th>Status Badge</th>
                        </tr>
                    </thead>
                    <tbody>
                        {stats["sessions_table"]}
                    </tbody>
                </table>
            </div>
        </div>

        <!-- Failure audit -->
        {stats["failures_panel"]}
    </div>
</body>
</html>
"""
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html_content)

def main():
    # 1. Parse Arguments (Scope & Timeframe)
    scope = "workspace"
    timeframe = "all"
    
    if len(sys.argv) > 1:
        arg1 = sys.argv[1].lower()
        if arg1 in ["workspace", "global"]:
            scope = arg1
        elif arg1 in ["all", "month"]:
            timeframe = arg1
            
    if len(sys.argv) > 2:
        arg2 = sys.argv[2].lower()
        if arg2 in ["all", "month"]:
            timeframe = arg2

    print(f"\n{BOLD}{BLUE}=================================================={RESET}")
    print(f"{BOLD}{BLUE}          COMPILING DEV-ANALYTICS REPORT          {RESET}")
    print(f"  Scope: {BOLD}{scope.upper()}{RESET} | Timeframe: {BOLD}{timeframe.upper()}{RESET}")
    print(f"{BOLD}{BLUE}=================================================={RESET}\n")

    cli_dir = os.path.join(get_home_dir(), ".gemini", "antigravity-cli")
    history_path = os.path.join(cli_dir, "history.jsonl")
    brain_dir = os.path.join(cli_dir, "brain")
    cwd = os.getcwd()

    # Timeframe calculation (last 30 days cutoff in seconds)
    cutoff_time = datetime.now() - timedelta(days=30)
    cutoff_timestamp_ms = int(cutoff_time.timestamp() * 1000)

    # 2. Parse history.jsonl
    total_prompts = 0
    workspaces = []
    prompt_by_date = defaultdict(int)
    
    if os.path.exists(history_path):
        try:
            with open(history_path, "r", encoding="utf-8") as f:
                for line in f:
                    try:
                        entry = json.loads(line)
                        if "display" not in entry:
                            continue
                            
                        # Apply timeframe filter
                        ts = entry.get("timestamp", 0)
                        if timeframe == "month" and ts < cutoff_timestamp_ms:
                            continue
                            
                        # Apply scope filter
                        ws = entry.get("workspace")
                        if ws:
                            ws_norm = os.path.normcase(os.path.normpath(ws))
                            cwd_norm = os.path.normcase(os.path.normpath(cwd))
                            if scope == "workspace" and ws_norm != cwd_norm:
                                continue
                            workspaces.append(ws_norm)
                            
                        total_prompts += 1
                        
                        # Group prompt by date
                        dt = datetime.fromtimestamp(ts / 1000).strftime('%Y-%m-%d')
                        prompt_by_date[dt] += 1
                    except Exception:
                        pass
        except Exception as e:
            print(f"{YELLOW}Warning: Error reading history.jsonl: {e}{RESET}")
            
    workspace_counts = Counter([os.path.basename(w) for w in workspaces])
    total_workspaces = len(workspace_counts)

    # 3. Parse transcripts in brain/
    total_tool_calls = 0
    tools = []
    failed_calls = 0
    total_steps = 0
    failed_commands = []
    sessions = []
    
    if os.path.exists(brain_dir):
        subdirs = []
        for d in os.listdir(brain_dir):
            full_path = os.path.join(brain_dir, d)
            if os.path.isdir(full_path) and not d.startswith(".") and d != "scratch":
                subdirs.append(full_path)
                
        # Sort subdirs by modification time of logs
        subdirs_with_time = []
        for d in subdirs:
            t_path = os.path.join(d, ".system_generated", "logs", "transcript.jsonl")
            if os.path.exists(t_path):
                subdirs_with_time.append((d, os.path.getmtime(t_path)))
        subdirs_with_time.sort(key=lambda x: x[1], reverse=True)
        
        # Scan transcripts
        for d, mtime in subdirs_with_time:
            # Apply timeframe filter
            if timeframe == "month" and datetime.fromtimestamp(mtime) < cutoff_time:
                continue
                
            t_path = os.path.join(d, ".system_generated", "logs", "transcript.jsonl")
            conv_id = os.path.basename(d)
            dt_str = datetime.fromtimestamp(mtime).strftime('%Y-%m-%d %H:%M')
            
            session_workspace = "Unknown"
            session_status = "Success"
            session_tools = 0
            is_cwd_session = False
            
            try:
                # Pre-scan transcript to verify workspace and scope
                with open(t_path, "r", encoding="utf-8") as tf:
                    for line in tf:
                        step = json.loads(line)
                        ws = step.get("workspace")
                        if ws:
                            ws_norm = os.path.normcase(os.path.normpath(ws))
                            cwd_norm = os.path.normcase(os.path.normpath(cwd))
                            session_workspace = os.path.basename(ws)
                            if ws_norm == cwd_norm:
                                is_cwd_session = True
                                
                if scope == "workspace" and not is_cwd_session:
                    continue
                    
                # Full parsing of the transcript
                with open(t_path, "r", encoding="utf-8") as tf:
                    for line in tf:
                        total_steps += 1
                        step = json.loads(line)
                        tool_calls = step.get("tool_calls", [])
                        
                        for tc in tool_calls:
                            total_tool_calls += 1
                            session_tools += 1
                            tool_name = tc.get("name")
                            tools.append(tool_name)
                            
                            # Gather failed terminal commands
                            if tool_name == "run_command" and step.get("status") == "ERROR":
                                args = tc.get("args", {})
                                cmd_str = args.get("CommandLine", "")
                                cwd_str = args.get("Cwd", "")
                                error_msg = step.get("content", "")
                                failed_commands.append((cmd_str, cwd_str, error_msg, session_workspace))
                                
                        if step.get("status") == "ERROR":
                            failed_calls += 1
                            session_status = "Friction"
            except Exception:
                pass
                
            sessions.append((conv_id[:8] + "...", session_workspace, dt_str, session_status))
                
    tool_counts = Counter(tools)
    
    # 4. Calculate friction rate (failed calls / total calls)
    friction_rate = 0
    if total_tool_calls > 0:
        friction_rate = round((failed_calls / total_tool_calls) * 100, 1)
        
    friction_color = "var(--success-color)"
    if friction_rate > 15:
        friction_color = "var(--error-color)"
    elif friction_rate > 5:
        friction_color = "var(--warning-color)"

    # Generate HTML components
    # Trend SVG line chart
    trend_svg = generate_svg_trend(prompt_by_date)
    if not trend_svg:
        trend_svg = "<p style='text-align: center; color: var(--text-muted); padding: 2rem;'>No prompt activity recorded for the selected range.</p>"

    # Workspace bars
    workspaces_bars = ""
    max_ws = max(workspace_counts.values()) if workspace_counts else 1
    for ws, cnt in workspace_counts.most_common(5):
        pct = (cnt / max_ws) * 100
        workspaces_bars += f"""
        <div class="bar-row">
            <div class="bar-label">
                <span class="item-name">📁 {ws}</span>
                <span class="item-count">{cnt} prompts</span>
            </div>
            <div class="bar-container">
                <div class="bar-fill" style="width: {pct}%"></div>
            </div>
        </div>
        """
        
    # Tool bars
    tools_bars = ""
    max_tool = max(tool_counts.values()) if tool_counts else 1
    for t, cnt in tool_counts.most_common(6):
        pct = (cnt / max_tool) * 100
        tools_bars += f"""
        <div class="bar-row">
            <div class="bar-label">
                <span class="item-name">⚙ {t}</span>
                <span class="item-count">{cnt} runs</span>
            </div>
            <div class="bar-container">
                <div class="bar-fill" style="width: {pct}%; background: var(--accent-gradient);"></div>
            </div>
        </div>
        """

    # Generate Sessions Table Rows
    sessions_table_rows = ""
    for cid, ws, ts, status in sessions[:5]:
        badge_class = "status-success" if status == "Success" else "status-warning"
        sessions_table_rows += f"""
        <tr>
            <td><code>{cid}</code></td>
            <td>{ws}</td>
            <td>{ts}</td>
            <td><span class="status-badge {badge_class}">{status}</span></td>
        </tr>
        """
    if not sessions_table_rows:
        sessions_table_rows = "<tr><td colspan='4'>No sessions parsed.</td></tr>"

    # Generate Failures / Friction Panel
    failures_panel = ""
    if failed_commands:
        failure_rows = ""
        for cmd, cwd, err, ws_name in failed_commands[:5]:
            err_clean = re.sub(r'<[^>]+>', '', err).strip()[:180] + "..." if len(err) > 180 else err
            target_scope_cell = f"<td>{ws_name}</td>" if scope == "global" else ""
            failure_rows += f"""
            <tr>
                <td><code>{cmd}</code></td>
                {target_scope_cell}
                <td><code>{cwd}</code></td>
                <td style="color: var(--error-color);">{err_clean}</td>
            </tr>
            """
        scope_th = "<th>Workspace</th>" if scope == "global" else ""
        failures_panel = f"""
        <div class="card" style="margin-bottom: 2.5rem; border-color: rgba(239, 68, 68, 0.25);">
            <div class="panel-title" style="color: var(--error-color);">⚠ Friction Audit: Failed Terminal Commands</div>
            <div style="overflow-x: auto;">
                <table>
                    <thead>
                        <tr>
                            <th>Command</th>
                            {scope_th}
                            <th>Execution Dir (Cwd)</th>
                            <th>Error Details</th>
                        </tr>
                    </thead>
                    <tbody>
                        {failure_rows}
                    </tbody>
                </table>
            </div>
        </div>
        """

    # Build Recommendations
    recommendations_list = []
    
    # 1. High Terminal Usage suggestion
    run_cmd_count = tool_counts.get("run_command", 0)
    if run_cmd_count > 8:
        recommendations_list.append(f"""
        <div class="alert-box alert-warning">
            <div class="recommendation-header">💡 Create Workspace Alias Rules</div>
            You executed shell commands `{run_cmd_count}` times. Creating a persistent `GEMINI.md` file with a "Common Commands" table will let the assistant execute operations automatically with fewer prompts.
        </div>
        """)
        
    # 2. Friction advice
    if friction_rate > 10:
        recommendations_list.append(f"""
        <div class="alert-box alert-warning">
            <div class="recommendation-header">⚙ Audit Permissions and Trust</div>
            Your friction rate is at {friction_rate}%. Run the `/doctor` command to inspect if some folders are untrusted in `settings.json`, causing execution prompts to block or time out.
        </div>
        """)
    else:
        recommendations_list.append(f"""
        <div class="alert-box alert-success">
            <div class="recommendation-header">✔ Optimal Workflow Flow</div>
            Tool and CLI execution reports display 0.0% to low friction. Your Antigravity environment is running optimally!
        </div>
        """)
        
    # 3. Persistent Vault syncing advice
    recommendations_list.append(f"""
    <div class="alert-box alert-info">
        <div class="recommendation-header">🧠 Sync Technical Decisions</div>
        Accumulate technical context! Run the `/memory` command before completing tasks to synchronize conventions directly to your Obsidian vault, keeping long-term memory warm.
    </div>
    """)
    
    # 4. Context compaction advice
    recommendations_list.append(f"""
    <div class="alert-box alert-info">
        <div class="recommendation-header">⚡ Prevent Context Rot</div>
        When working on large codebases, run the `/compact` command at task milestones. It saves the session summary, allowing you to run `/clear` and free up token space.
    </div>
    """)

    recommendations_str = "\n".join(recommendations_list)

    stats = {
        "date": datetime.now().strftime('%Y-%m-%d'),
        "time": datetime.now().strftime('%H:%M:%S'),
        "scope_name": "Workspace (" + os.path.basename(cwd) + ")" if scope == "workspace" else "Global (All Projects)",
        "timeframe_name": "All-Time History" if timeframe == "all" else "Last 30 Days",
        "total_prompts": total_prompts,
        "total_workspaces": total_workspaces,
        "total_tool_calls": total_tool_calls,
        "friction_rate": friction_rate,
        "friction_color": friction_color,
        "trend_svg": trend_svg,
        "workspaces_bars": workspaces_bars,
        "tools_bars": tools_bars,
        "sessions_table": sessions_table_rows,
        "failures_panel": failures_panel,
        "recommendations": recommendations_str
    }

    report_path = os.path.join(cli_dir, "insights_report.html")
    generate_html_report(stats, report_path)
    
    print(f"{GREEN}✔ Success: HTML report generated at:{RESET}")
    print(f"  👉 file://{report_path}\n")
    
    print(f"{BOLD}Summary of Metrics ({scope} / {timeframe}):{RESET}")
    print(f"  - Total Prompts: {total_prompts}")
    print(f"  - Workspaces active: {total_workspaces}")
    print(f"  - Tool Calls parsed: {total_tool_calls}")
    print(f"  - Workflow Friction: {friction_rate}%\n")
    
    # Auto-open in browser
    print(f"{BLUE}Opening the interactive HTML dashboard in your default browser...{RESET}")
    webbrowser.open(f"file://{report_path}")

if __name__ == "__main__":
    main()
