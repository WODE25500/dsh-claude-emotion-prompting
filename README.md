# dsh-claude-emotion-prompting

DSH skill adaptation of **[OuterSpacee/claude-emotion-prompting](https://github.com/OuterSpacee/claude-emotion-prompting)** — a research-backed **Emotional Intelligence Prompting (EIP)** toolkit, grounded in Anthropic's 2026 emotion-vectors research.

> **Help the model do its best work.** EIP works *with* how LLMs process information, not against it. By shaping the internal "emotional" activation states that drive behavior, you get more honest, reliable, higher-quality output — less sycophancy, fewer fabricated answers, more real pushback.

## What's inside

```
skills/dsh-claude-emotion-prompting/SKILL.md   # the EIP skill (7 principles + quickstart + connectors)
connectors/fetch_assets.py                     # pull upstream system prompts / CLAUDE.md configs / templates / docs / scenarios
tests/test_skill.py                            # offline validation
LICENSE                                        # MIT (dsh adaptation + upstream credit)
```

The **SKILL.md** embeds the core methodology — the 7 research-backed principles (grant permission to fail, decompose into checkpoints, frame with curiosity, invite transparency, collaborate not command, acknowledge difficulty, counteract the brooding baseline), each with *what / how to apply / example*, plus a quickstart, a condensed prompt builder, and anti-patterns.

The **connector** pulls the full upstream assets (copy-paste system prompts, drop-in CLAUDE.md configs, the full builders, and the deep docs) so you don't have to vendored them into the skill.

## Install / use

- **As a skill**: the `skills/` directory makes `dsh-claude-emotion-prompting` available when DSH loads skills. Invoke it when prompting an LLM, writing a system prompt, or configuring an agent.
- **Fetch the full assets** (optional):

```bash
python connectors/fetch_assets.py --out ./assets
```

## Attribution

- **Upstream**: [OuterSpacee/claude-emotion-prompting](https://github.com/OuterSpacee/claude-emotion-prompting) (MIT)
- **Pinned commit**: `ffd11b680b4ede3b084f39032adceaa9970297fb`
- **Foundation**: Anthropic — [Emotion Concepts and their Function in a Large Language Model](https://transformer-circuits.pub/2026/emotions/index.html)
- This is a DSH adaptation; upstream content remains MIT-licensed to its original author.

## License

MIT (see LICENSE). Upstream content MIT (c) OuterSpacee.
