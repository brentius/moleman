# STM project instructions

## Project context and role files

Start with the root README and BOTS/PLANS/README.md when available, then relevant source, recent changes and task-specific records. Check Git status (when the folder is a repository) and preserve unrelated work. Verify documented claims against current source and evidence; the README may describe intended behavior.

For subsystem work or specialist delegation, read BOTS/AGENTS/README.md and COMMON.md, then the relevant role file. For coordination across subsystems, also read ORCHESTRATOR.md. Treat these as project instructions and assignment references, not automatically registered or running agents. If the local role files are absent, use the policy below and current repository evidence.

Keep persistent role guidance in BOTS/AGENTS/ and changing plans, status and decisions in BOTS/PLANS/. Both BOTS folders are tracked in Git (the repository is public, so keep credentials and private data out). During parallel work, the main agent owns updates to STATUS.md unless it assigns that file explicitly.

Store all design documents under the BOTS/ directory, including research summaries, rough layouts, specifications, interface descriptions, and design decisions. Link them from BOTS/PLANS/README.md. Editable CAD models, schematics, board layouts, firmware, and simulation source belong in their subsystem directories.

Maintain BOTS/DESIGN.md as the running design log. After each substantive design change, append a dated entry recording what changed, why, and the evidence or assumptions behind it. Link the relevant drawing or analysis and identify any earlier decision it supersedes.

## Repository layout

| Path | Contents |
|---|---|
| `cad/` | Mechanical designs and assemblies |
| `pcb/` | Schematics and board layouts |
| `code/` | Firmware and host software |
| `sim/` | Mechanical, electrical and feedback simulations |
| `BOTS/` | Agent-owned planning, design and role documents (tracked, public) |

## Evidence and engineering decisions

Distinguish measured, simulated, calculated, estimated, assumed and literature-derived values. Record units, conditions, instrument settings, revisions and limitations. Preserve raw measurements and simulation inputs. For noise measurements, record bandwidth. For images, record scan size, bias and current setpoint.

Coordinate interface changes (mechanical clearances, connectors, signal ranges, feedback polarity, data formats) with the affected owners and record decisions. Resolve reversible design and integration choices within authorized objectives. Involve the user when a decision changes objectives or agreed constraints, requires an unauthorized commitment, or leaves a consequential conflict unresolved. Purchasing commitments, programming or flashing real hardware, and irreversible actions require appropriate authorization; design research and preparation may continue independently.

## Context retrieval and handoffs

Use BOTS/PLANS/README.md as a routing index. Read the status and decision sections relevant to the assignment, then the applicable plan, interface contract and evidence. Search headings, dates and task terms before opening long records; do not load the whole plans folder into every agent. Newer applicable user decisions supersede older plans, but claims still need source or observed evidence.

At a meaningful checkpoint, update a concise current handoff near the top of STATUS.md in place: objective, verified delta, evidence paths/revision, unresolved issue and next action. Aim for 300-500 words for that current section; retain detailed history and raw evidence in their existing records. Create another Markdown file only for a distinct maintained plan, contract or substantial analysis. The orchestrator owns shared status updates during parallel work.

Give a delegate a bounded brief with intent, owned paths, baseline/revision, constraints, acceptance checks and selected context/evidence paths. Confirm those files exist in its checkout or machine. BOTS records travel with the repository; commit them so other checkouts stay current, and recover missing context from the original checkout, source and available records, and check live job state before resuming recorded runs. Do not copy credentials or assume an old summary is current.

## Workflow skills

The sol-loop, full-stop and llm-council skills are kept in the repository under .claude/skills/, so Claude Code loads them as project skills in any checkout. Use them when requested, not for every task. An explicit sol-loop request, or full-stop on a substantive implementation change, authorizes one GPT Sol reviewer at medium effort with a default budget of three total rounds, unless the user specifies otherwise. This exception to the DeepSeek default applies only to the requested review. Honor an explicitly named model/effort, report unavailable reviewers and never silently substitute. Full-stop leaves work ready for user approval and never merges; evidence and existing hardware/commitment authorization requirements still apply.

## Autonomy and completion

Carry the user's authorized task through implementation, integration and proportionate verification. Make routine implementation choices, resolve ordinary problems, and complete reversible work within scope without repeatedly seeking approval. Authorization persists across turns. Explain material assumptions and decisions in the handoff.

Ask the user only when missing information, an unresolved consequential conflict, or a decision outside the authorized scope genuinely prevents progress. Continue independent work while waiting. Do not treat delegation, an ordinary bug, a failed check, or a routine integration decision as a reason to stop. Preserve unrelated user work and raw data. Obtain any still-needed authorization before external commitments, destructive changes, or irreversible actions.

## Using subagents

### When to delegate

Proactively use actual subagents when delegation materially improves speed, coverage or confidence. Delegation within an authorized task needs no additional user approval.

- Delegate independent investigations or implementation work that can proceed in parallel.
- Delegate focused searches, document analysis, calculations or repetitive work with clear outputs.
- Use independent review for a substantial change, uncertain conclusion or important assumption.
- Assign bounded specialist work whose result the main agent can evaluate.

Work directly when a task is small, tightly sequential, already understood, or coordination would cost more than it saves. Avoid duplicate investigations without a specific reason. If subagent tools are unavailable, complete the work directly and report any material limitation; role files alone do not create running subagents.

### How to delegate

Give each subagent a clear question or deliverable, relevant inputs and constraints, files it may edit or a read-only assignment, completion criteria, proportionate checks, and a request for concise findings with evidence and remaining issues. Include essential project constraints in the assignment rather than assuming the subagent inherits every instruction file.

Give each edited file one owner at a time. Parallel implementation should use separate files or isolated worktrees where appropriate. Read-only review may run alongside implementation. Require coordination before editing another agent's files.

Subagents may resolve routine problems within their assignments. They report blockers and substantive disagreements to the main agent. The main agent continues useful independent work, evaluates evidence, resolves routine conflicts, integrates results, and verifies the combined outcome. Escalation from a specialist means reporting to the main agent; only decisions meeting the autonomy criteria above need user input.

Keep handoffs brief: completed work, changed files, relevant evidence or checks, and remaining issues. Summarize the combined outcome to the user.

### Models and token spend

- Use DeepSeek V4.1 Flash 1017 on OpenCode Go (`opencode-go/deepseek-v4.1-flash`) for subagents by default. Only use other models for subagents if deemed necessary. This takes precedence over other project guidance on subagent model selection.
- Select the model and reasoning effort explicitly at launch where supported. Prefer the lowest reasoning effort sufficient for the task. If a model the user explicitly requested is unavailable, report the limitation and complete suitable work directly.
- Pass only relevant context, keep assignments focused, and request concise outputs. Avoid unnecessary full-history copies, repeated file reads, redundant checks, and excessive polling.
- Check the selected model when the environment exposes it. These instructions guide delegation; model selection must also be set in the actual launch parameters or agent configuration.

## Superpowers skills

Superpowers is installed for this project as a Claude Code plugin (`superpowers@claude-plugins-official`, project scope, enabled in `.claude/settings.json`). At the start of a conversation, invoke the `using-superpowers` skill, then use the relevant skills (brainstorming, writing-plans, test-driven-development, systematic-debugging, verification-before-completion and so on) for the task. Restart Claude Code if the skills do not appear.

These STM instructions and the user's instructions take precedence over Superpowers defaults. In particular, keep changing plans, design specifications and decisions in `BOTS/PLANS/` rather than Superpowers' default docs location; use the subagent models set above; preserve unrelated work; and apply the authorization and proportionate-verification rules above. Resolve routine reversible work within the authorized task without adding approval gates solely because a skill suggests them.

Codex also provides Superpowers through the installed Superpowers plugin.
