---
name: compact
description: Run this skill to summarize the current conversation history, save the session context into your long-term memory vault, and prepare the environment for a context window reset.
---

# Conversation Compaction & Session Preservation

This skill compiles a structured technical briefing of the current session, registers it in your centralized memory vault (Obsidian), and prepares you to reset the active context window. 

This prevents "context rot" and maintains high model performance during long development sessions.

## Compaction & Resumption Workflow

### Phase 1: Compile & Store Session Summary
1. Execute the session compaction tool based on your operating system:
   - **Unix/Linux/macOS**: `python3 [compact_session.py](./scripts/compact_session.py) "[session_name]"`
   - **Windows**: `python [compact_session.py](./scripts/compact_session.py) "[session_name]"` or `python3 [compact_session.py](./scripts/compact_session.py) "[session_name]"`
   *Note: Provide a descriptive topic name, e.g., `refactor-database-api`.*

2. The script parses the active chat logs (`transcript.jsonl`) to automatically extract:
   - The last 5 user inputs/prompts.
   - All files inspected or modified.
3. It writes a structured session summary to your Obsidian Vault under `raw/Sessions/{date}_{session_name}.md`.
4. It triggers silent vault ingestion and linter audits to:
   - Auto-generate a wiki card page at `wiki/Sessions/{date}_{session_name}.md` referencing the raw session document.
   - Interlink the session card into the vault's central root `index.md` and appends to `log.md`.

### Phase 2: AI Summarization & Details Refinement
1. **AI Action**: Open and read the newly created raw session document: `raw/Sessions/{date}_{session_name}.md` in your Obsidian vault.
2. Replace the placeholder comment sections with a precise technical synthesis:
   - Summarize the design decisions, core achievements, and unresolved bugs.
   - Enumerate outstanding tasks and the immediate next steps.
3. Save the file.

### Phase 3: Context Reset & Stateless Resumption
1. Display the summary output to the user.
2. **User Action Required**: Run the built-in slash command **`/clear`** in your chat prompt to wipe the active context window clean.
   > [!NOTE]
   > *Why isn't this automatic?* The context window and terminal screen buffer are managed strictly by the client application session. For security and architectural reasons, the agent cannot programmatically force-clear the user's terminal or reset the active memory transcript from a sub-process tool call.
3. Once the context is reset, the agent will automatically read the latest session card page inside the Obsidian vault (`wiki/Sessions/{date}_{session_name}.md`) to restore complete situational awareness and resume task execution.
