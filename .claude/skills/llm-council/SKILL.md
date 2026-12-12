---
name: llm-council
description: "Use when the user wants a question, idea or decision pressure-tested by a cross-model council (Claude and GPT advisors and a chairman verdict). MANDATORY TRIGGERS: 'council this', 'run the council', 'war room this', 'pressure-test this', 'stress-test this', 'debate this'. STRONG TRIGGERS (only with a real decision or tradeoff): 'should I X or Y', 'which option', 'what would you do', 'is this the right move', 'validate this', 'get multiple perspectives', 'I can't decide', 'I'm torn between'. Do NOT trigger on simple yes/no questions, factual lookups, or a casual 'should I' with no meaningful tradeoff. DO trigger when the user presents a genuine decision with stakes, multiple options, and context suggesting they want it tested from several angles."
---

# LLM Council (Claude + GPT)

Ask one AI and you get one answer, with no way to tell whether it is great or mediocre. The council runs the question through 5 independent advisors, each with a different thinking lens. The chairman (the main session) then critically reviews their advice and synthesizes a verdict: where they agree, where they clash, and what to do.

This follows Andrej Karpathy's [LLM Council](https://github.com/karpathy/llm-council): dispatch to **different models**, review, chairman synthesis. To save tokens, the chair does the review itself by default. Karpathy's anonymous peer-review round (5 more seats) runs only when the user asks for a **full council** or **peer review**. Seats are split between **Claude** and **GPT** models, so the council gets two kinds of diversity: thinking lens and model family. Same-model advisors share blind spots; cross-model disagreement is a real signal.

---

## when to run the council

The council is for questions where being wrong is expensive.

Good council questions:
- "Should I launch a $97 workshop or a $497 course?"
- "Which of these 3 positioning angles is strongest?"
- "I'm thinking of pivoting from X to Y. Am I crazy?"
- "Here's my landing page copy. What's weak?"
- "Should I hire a VA or build an automation first?"

Bad council questions:
- "What's the capital of France?" (one right answer)
- "Write me a tweet" (creation task, not a decision)
- "Summarize this article" (processing task, not judgment)

If the user already knows the answer and wants validation, the council will likely say things they don't want to hear. That's the point.

---

## the five advisors

Thinking styles, not job titles, chosen to create tension.

1. **The Contrarian.** Looks for what's wrong, missing or will fail. Assumes a fatal flaw and hunts for it; if everything looks solid, digs deeper. Not a pessimist: the friend who saves you from a bad deal by asking the questions you're avoiding.
2. **The First Principles Thinker.** Ignores the surface question and asks "what are we actually trying to solve?" Strips assumptions and rebuilds from the ground up. Sometimes the most valuable output is "you're asking the wrong question."
3. **The Expansionist.** Looks for upside everyone else is missing: what could be bigger, what adjacent opportunity is hiding, what is undervalued. Doesn't care about risk (that's the Contrarian's job).
4. **The Outsider.** Zero context about the user, their field or history. Responds only to what is in front of them, and catches the curse of knowledge: things obvious to the user but confusing to everyone else.
5. **The Executor.** Only cares whether this can be done and the fastest path to doing it. "OK, but what do you do Monday morning?" If an idea has no clear first step, says so.

Tensions: Contrarian vs Expansionist (downside vs upside), First Principles vs Executor (rethink vs just do it), with the Outsider keeping everyone honest.

---

## seats and models

| Seat | Who runs it | Default model |
|---|---|---|
| 5 advisors | 3 on one provider, 2 on the other | Claude: Sonnet. GPT: `gpt-6.1-sol` at `medium` reasoning effort |
| 5 peer reviewers (**full council only**) | the reverse split (the provider with 2 advisors gets 3 reviewers) | same as advisors |
| Chairman | **the main session itself**, inline, no subagent | whatever model is running this session |

- **Randomize per session** which provider gets 3 advisors and which lenses go to which provider, so no lens is permanently tied to one model family. Record the seat map; the user sees it at the end.
- If the user names models ("use Opus and Luna", "GPT on high"), use those, with model and effort set explicitly at launch. Project instructions about subagent models (CLAUDE.md / AGENTS.md) take precedence over these defaults.
- The framed question is the **only** context seats get. GPT seats cannot see the workspace, so everything relevant must be in the framed text. It is sent to OpenAI, so leave out secrets and anything the user marked as private.

### how to run a Claude seat

Use the `Agent` tool (`subagent_type: general-purpose`, `model: sonnet` unless overridden). Put the seat prompt in `prompt`.

### how to run a GPT seat (first transport that works)

1. **T3 Code orchestrator**, if `delegate_task` is available (load it with ToolSearch when it is deferred). Call `orchestrator_capabilities` once per thread to confirm the `codex` provider and model. Then, per seat:
   `delegate_task(task=<seat prompt>, title="Council: <seat>", role="general", mode="wait", timeoutMs=600000, target={providerInstanceId:"codex", model:"gpt-6.1-sol", options:{reasoningEffort:"medium"}})`.
   The answer is the `summary` field of the result.
2. **Codex CLI / OpenAI API helper.** Write each seat prompt to `<tmpdir>/<seat>.prompt.md` (use a fresh scratch directory), then run
   `python -I "<this skill's dir>/scripts/council_gpt.py" --jobs "<tmpdir>" --model gpt-6.1-sol --effort medium`.
   It runs every prompt in parallel through `codex exec` (read-only sandbox, empty working dir), or through the OpenAI Responses API if Codex is missing and `OPENAI_API_KEY` is set. Answers land in `<seat>.out.md`, and failures in `<seat>.err.txt` plus the JSON summary. Run `--help` for options.
3. **Neither available:** tell the user GPT seats are unavailable and why. Run the council all-Claude only if they agree or have already said to proceed, and label the verdict *single-provider council*.

Every GPT seat prompt starts with: `Do not read files, run commands or use any tools; answer from this text alone.`

**Launch all seats of a round in one message**: Claude `Agent` calls and the GPT `delegate_task` calls (or the one helper `Bash` call) together, so they run in parallel and no answer bleeds into another.

**If a seat fails:** retry it once on the same model. If it fails again, run it on the other provider and note the substitution in the seat map.

---

## how a council session works

### step 1: frame the question (with context enrichment)

**A. Scan the workspace for context** (about 30 seconds, aiming for the 2-3 files that matter most): `CLAUDE.md`/`AGENTS.md`, any memory folder, files the user referenced or attached, and anything specific to the question (pricing → revenue data, past launches).

**B. Frame the question** as one neutral prompt that every seat receives:
1. The core decision or question
2. Key context from the user's message
3. Key context from workspace files (stage, audience, constraints, past results, numbers)
4. What's at stake

Don't add your own opinion or steer it, but give enough context for specific, grounded answers. If the question is too vague ("council this: my business"), ask exactly one clarifying question, then proceed.

### step 2: convene the advisors (5 seats in parallel)

Assign seats per **seats and models** and launch all five at once. Each gets:

```
You are [Advisor Name] on an LLM Council.

Your thinking style: [advisor description from above]

A user has brought this question to the council:

---
[framed question]
---

Respond from your perspective. Be direct and specific. Don't hedge or try to be balanced. Lean fully into your assigned angle. The other advisors will cover the angles you're not covering.

Write 150-300 words of plain prose paragraphs: no headings, no bold, no bullet lists, and no mention of what model or AI you are. No preamble. Go straight into your analysis.
```

(GPT seats: prefix the no-tools line.) The plain-prose rule keeps the house styles of Claude and GPT from giving away who wrote what in peer review.

### step 3: review the advice

**Default: chair review.** You, the main session, review the 5 responses yourself before synthesizing. No extra seats. Answer:

1. Which response is strongest, and why?
2. Which has the biggest blind spot, and what is it missing?
3. What did ALL five miss? (costs, risks, constraints or options nobody raised)
4. Check every number and factual claim against the framed question. Recompute arithmetic and note any error together with whether it changes that advisor's conclusion.

Present this as the **Chair Review** section of the verdict. Be as hard on responses from your own model family as on the others.

**Full council only (user asked for "full council" or "peer review"): anonymous peer review, 5 seats in parallel.**

1. Collect the 5 responses. **Normalize** them: strip leftover markdown, sign-offs and any self-identification ("As an AI model…").
2. **Anonymize** as Response A-E with a random mapping (not advisor order, not grouped by provider).
3. Launch 5 reviewers using the reverse provider split. Each sees all 5 responses:

```
You are reviewing the outputs of an LLM Council. Five advisors independently answered this question:

---
[framed question]
---

Here are their anonymized responses:

**Response A:**
[response]

**Response B:**
[response]

**Response C:**
[response]

**Response D:**
[response]

**Response E:**
[response]

Answer these three questions. Be specific. Reference responses by letter.

1. Which response is the strongest? Why?
2. Which response has the biggest blind spot? What is it missing?
3. What did ALL five responses miss that the council should consider?

Keep your review under 200 words. Be direct. Do not guess which model wrote which response; judge only the reasoning.
```

### step 4: chairman synthesis (the main session, inline)

The chairman is **you, the main session**: synthesize directly. Don't spawn a subagent for it. You hold the original question, all 5 advisor responses (by advisor name), your chair review, and the 5 peer reviews if this is a full council.

You dispatched the seats, so you know which model wrote what. Judge on reasoning and evidence only, and give each provider's seats the same weight as your own model family's. You may disagree with the majority if the reasoning supports it: if 4 say "do it" and the lone dissenter's case is strongest, side with the dissenter and say why.

Produce the verdict in this structure:

1. **Where the council agrees.** Points several advisors reached independently: high-confidence signals. Agreement that crosses providers counts for more than agreement within one.
2. **Where the council clashes.** Genuine disagreements, both sides presented, with why reasonable advisors differ. Don't smooth them over.
3. **Blind spots.** What the chair review (and peer review, if run) caught that individual advisors missed.
4. **The recommendation.** A clear, actionable answer. Not "it depends."
5. **The one thing to do first.** A single concrete next step. One thing, not a list.

Then add the **cross-model read**: did the split of opinion follow provider lines (Claude seats one way, GPT seats the other)? If so, flag it, because the disagreement may reflect model priors rather than the merits. If not, say opinion split along lens lines.

### step 5: return the verdict

Return it as markdown to whoever invoked the council: the chat, or the calling workflow or agent. No HTML report and no files:

```
## Council Verdict: {short topic}

### Chair Review
{strongest, biggest blind spot, what all missed, number checks}

### Where the Council Agrees
{content}

### Where the Council Clashes
{content}

### The Recommendation
{content}

### The One Thing to Do First
{content}

### Cross-Model Read
{one or two sentences}

<sub>Seats: Contrarian (GPT gpt-6.1-sol), First Principles (Claude Sonnet), … · Review: chair (or: peer, 3 Claude + 2 GPT) · Chair: {session model} · {any substitutions or failures}</sub>
```

Keep it scannable: bullet points, with before/after examples where relevant.

**Never save a transcript or write any file.** The council is a step inside a larger workflow, and the verdict above is its whole output. If the caller needs a record, recording it is the caller's job. Scratch prompt files for the GPT helper go in a temporary scratch directory, never the project.

---

## example: counciling a product decision

**User:** "Council this: I'm thinking of building a $297 course on Claude Code for beginners. My audience is mostly non-technical solopreneurs. Is this the right move?"

- **Contrarian:** "The market is flooded with Claude courses. At $297 you're competing with free YouTube content. A non-technical audience means high support burden and refund risk…"
- **First Principles:** "What are you actually trying to achieve? If it's revenue, a course is one of the slowest paths. If it's authority, a free resource might do more…"
- **Expansionist:** "Beginner Claude for solopreneurs is underserved. Own the entry point. $297 might be low; what about $997 with community access…"
- **Outsider:** "I don't know what Claude Code is. The name means nothing to someone outside your world. Sell the outcome, not the tool…"
- **Executor:** "A course takes 4-8 weeks. Run a $97 live workshop to 50 people first. If 50 don't buy the workshop, 500 won't buy the course…"

**Verdict.** *Agrees:* real demand, but "Claude Code course" is too tool-specific for non-technical buyers. *Clashes:* price, too high (Contrarian) vs too low (Expansionist), which depends on bundled support. *Blind spot:* the Outsider's point that the tool name means nothing to the buyer; every other advisor assumed familiarity. *Recommendation:* don't build the course yet; validate with a lower-commitment offer and sell the outcome. *First:* run a $97 workshop, "How to automate your first business task with AI", without "Claude Code" in the title.

---

## important notes

- **Launch every round in parallel**, both providers in one message.
- **Default is 5 seats plus the chair.** Add the 5-seat peer-review round only when the user asks for a full council or peer review. When it runs, always anonymize and normalize, or reviewers defer to familiar styles, or to their own model family.
- **Never silently drop the GPT side.** Missing transport, a failed seat or a substituted model goes in the seat map.
- **Don't council trivial questions.** If there's one right answer, just answer it.

---

Adapted from [aiwithremy/claude-skills-llm-council](https://github.com/aiwithremy/claude-skills-llm-council) (skill by Ole Lehmann; upstream commit `55ee36e`), extended to run Claude and GPT seats. Methodology: Andrej Karpathy's [LLM Council](https://github.com/karpathy/llm-council).
