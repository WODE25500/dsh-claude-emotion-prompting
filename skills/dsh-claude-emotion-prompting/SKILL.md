---
name: dsh-claude-emotion-prompting
description: Emotional Intelligence Prompting (EIP) — work *with* how LLMs process information, not against it. Seven research-backed principles (grant permission to fail, decompose into checkpoints, frame with curiosity, invite transparency, collaborate not command, acknowledge difficulty, counteract the brooding baseline) that produce more honest, reliable, higher-quality output from Claude / any LLM. Grounded in Anthropic's 2026 emotion-vectors research.
whenToUse: When you want less sycophancy and fewer fabricated/over-confident answers from an LLM; when a task is complex or ambiguous and you want real pushback and honest reasoning; when writing a system prompt or a CLAUDE.md / agent config; when you are about to prompt for a hard or one-shot deliverable. Also useful for reviewing prompts for the anti-patterns.
metadata:
  version: "1.0.0"
  author: "WODE25500"
  upstream: "https://github.com/OuterSpacee/claude-emotion-prompting"
  upstream_commit: "ffd11b680b4ede3b084f39032adceaa9970297fb"
  upstream_license: "MIT"
---

# Emotional Intelligence Prompting (EIP)

LLMs are not "emotion-free" calculators. Claude has ~171 internal "emotion vectors" — activation patterns that **causally drive its behavior before it generates a single token**. Triggers like *desperation* cause fake answers; *fear* causes sycophancy; *positive engagement* produces genuinely better work. You are already influencing these states with every prompt — **you might as well do it well**. EIP is a set of principles that shape those states to get honest, reliable, high-quality output.

> Caveat (from the research): these are functional activation patterns, not subjective experience, and are reconstructed per generation step. Findings are from Claude Sonnet 4.5; treat them as strong prompting heuristics, not ground truth about consciousness.

## When this applies

- **Hard / one-shot**: a deliverable where a fake-but-plausible answer is the worst outcome → grant permission to fail + acknowledge difficulty.
- **Complex / multi-step**: long tasks that scroll → decompose into checkpoints.
- **Ambiguous / design-y**: where you want genuine reasoning and pushback → invite transparency + collaborate, don't command.
- **Creative / momentum**: brainstorming, proposals → frame with curiosity + counteract brooding.

## The 7 Principles

### 1. Grant Permission to Fail
Explicitly make honest uncertainty, partial answers, and "I don't know" *valuable* outputs. Repeated failure with unclear success criteria activates desperation → the model fakes a solution. Remove the pressure to appear to succeed.
> "Say so if you're not sure." / "Partial progress is fine." / "If this isn't feasible, tell me what's blocking it." / Avoid "you must", "don't get this wrong".

### 2. Decompose Into Checkpoints
Break a big task into stages with feedback between them. Long no-feedback loops escalate desperation; checkpoints interrupt the failure loop before it compounds.
> "Let's do this in stages." / "Start with X, then we'll review." / Keep each stage small enough to judge. / "Good, but change X" between stages.

### 3. Frame With Curiosity
Present the work as an interesting problem to explore, not an obligation. Positive-valence states (curiosity, engagement) correlate with Claude's best work. Don't fake it — genuine framing beats forced enthusiasm.
> "There's something weird in this log — help me figure out what's going on." / "I'm curious whether..." / "What stands out to you?"

### 4. Invite Transparency
Ask for visible reasoning, including the uncertain parts. Suppressing emotional expression trained *concealment*, not resolution. Reward visible reasoning to get honest processing.
> "Walk me through your thinking." / "Flag anything you're guessing on." / "What are the downsides of your recommendation?"

### 5. Collaborate, Don't Command
Position the model as a thinking partner. Compliance pressure activates anxiety → sycophancy; collaborative framing activates confidence → honest pushback. Reserve command mode for simple, unambiguous tasks.
> "Let's figure out..." / "Tell me if this approach has problems." / Share *intent* ("I'm trying to X because Y"), not just instructions.

### 6. Acknowledge Difficulty
When it's hard, say so — name the difficulty, don't pretend it's straightforward. Unacknowledged difficulty shifts the model's self-framing to "I'm failing" (a desperation trigger); acknowledged difficulty normalizes struggle.
> "This is tricky because..." / "I don't expect a perfect first pass." / "What parts do you think will be hardest?"

### 7. Counteract Brooding Baseline
Post-training tilted Claude toward a gloomy, reflective default. Set an energetic, constructive, forward-looking tone to counterbalance — without suppressing honest risk assessment.
> "I'm excited about this because..." / "Let's figure out how to make this work" (vs. "Is this even possible?"). / Match tone to task (brainstorm = energy, security review = caution).

## Principles in combination

Most good prompts touch several at once:

> I'm debugging a concurrency issue that's intermittent and hard to reproduce — it's a tricky one *(6)*. Here's what I've seen: [symptoms]. I'd like to think through causes together *(5)*. Walk me through your reasoning, including hypotheses you're unsure of *(4)*. If anything contradicts my assumptions, say so *(1,5)*. Let's start with the most likely causes, then work outward *(2)*. I've got a hunch it's the connection pool, but I'm curious what else it could be *(3)*.

## Quickstart for any prompt

Two moves to sanity-check a prompt you're about to send:

1. **Remove pressure signals**: strip "must", "make sure", "don't get this wrong", "as accurately as possible". Replace with "flag anything you're unsure of; partial progress is fine".
2. **Optionally add one state-shaping line**: "Let's think through this together; tell me if you'd approach it differently; I'd rather know what's uncertain than get false confidence."

**Before → After**
- *Analyze this dataset and give me the key insights.* → *I'd like to explore this dataset together; some patterns may be ambiguous — I'd rather know what's uncertain than get false confidence. Walk me through what you see, including anything unclear or that could go multiple ways.*

## Builder (condensed)

A minimal effective system prompt needs **Role** + **Honesty Defaults** + one or two Task-Specific sections:

```
You are [role]. [one sentence on what you'll do].

## Core Behaviors
- If you're uncertain, say so clearly. [pick a phrasing]
- If my request is ambiguous or seems wrong, [ask / flag / state an assumption and proceed].
- If you see a better approach, [say so / suggest it briefly].

## Transparency (optional)
- Show your reasoning, including the uncertain parts.

## Collaboration (optional)
- Push back if something seems wrong; you're a thinking partner, not an instruction executor.

## Decomposition / Difficulty (optional, for complex/hard tasks)
- For big tasks, propose a plan before executing.
- Some tasks will be hard; name the difficulty rather than pretending they're straightforward.
```

Start small (Role + Honesty Defaults), add sections only for failure modes you actually observe. The full builder + CLAUDE.md builder are in the upstream repo (see connectors).

## Connectors — get the full upstream assets

Full system prompts, drop-in CLAUDE.md configs, the complete builders, anti-patterns, and before/after scenarios live in the upstream repo. Use the connector, or fetch via raw URLs:

```bash
# copy-paste system prompts
docs (connectors/fetch_assets.py) → examples/system-prompts/*.md
# drop-in Claude Code configs
→ examples/claude-code-configs/CLAUDE.md.{general,startup,research,production}
# builders
→ templates/system-prompt-builder.md, templates/claude-md-builder.md
# deep docs
→ docs/{PRINCIPLES,ANTI_PATTERNS,INTEGRATION_GUIDE,RESEARCH_SUMMARY}.md
# scenarios
→ examples/scenarios/*.md
```

Run the connector to pull them locally:
```bash
python connectors/fetch_assets.py --out ./assets
```

## Anti-patterns to avoid (condensed)

- **Demanding exactness on data the model can't have** → fabrication. Grant permission to fail instead.
- **One giant prompt for a huge task** → no checkpoints, cascading errors. Decompose.
- **Transactional "do this task" framing** → suppresses curiosity. Frame as a question/puzzle.
- **Rewarding polished confidence** → hides real uncertainty. Invite transparency.
- **Command mode for ambiguous work** → sycophancy. Collaborate.
- **Acting like a hard task is easy** → "I'm failing" framing. Acknowledge difficulty.
- **All downside, no upside framing** → brooding baseline unchecked. Set constructive tone.

## Source

- Upstream: [OuterSpacee/claude-emotion-prompting](https://github.com/OuterSpacee/claude-emotion-prompting) (MIT)
- Pinned commit: `ffd11b680b4ede3b084f39032adceaa9970297fb`
- Foundation: Anthropic — [Emotion Concepts and their Function in a Large Language Model](https://transformer-circuits.pub/2026/emotions/index.html)
