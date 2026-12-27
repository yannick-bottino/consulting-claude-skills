# Consulting Claude Skills

Client-agnostic [Claude Code](https://claude.com/claude-code) skills for management consulting work: competitive benchmarks, deep research, project memory, deliverable quality control, and prompt engineering.

These skills were built and used on real consulting engagements, then stripped of every firm and client reference so they run anywhere. No brand charter, no hardcoded client, no house methodology you have to adopt wholesale.

Languages: skills are a mix of English and French, matching the working language of the task they automate.

## Install

As plugins (recommended, auto-updating and namespaced). Install only the ones you need:

```
/plugin marketplace add yannick-bottino/consulting-claude-skills
/plugin install consulting-project@consulting-claude-skills
/plugin install consulting-deck-builder@consulting-claude-skills
/plugin install consulting-file-naming@consulting-claude-skills
/plugin install consulting-organisation@consulting-claude-skills
/plugin install consulting-research@consulting-claude-skills
/plugin install consulting-tools@consulting-claude-skills
```

Or copy individual skills:

```bash
git clone https://github.com/yannick-bottino/consulting-claude-skills.git
cp -r consulting-claude-skills/plugins/consulting-research/skills/benchmark ~/.claude/skills/
```

## Skills

17 skills in 6 plugins, one plugin per need.

### `consulting-project`

Project lifecycle for consulting missions: open or resume a project, keep its 3-layer memory, lint its folder, slim its CLAUDE.md, and turn a document folder into a navigable Markdown knowledge base.

| Skill | What it does |
|---|---|
| `project` | One skill, four modes for the project lifecycle. `init`: initialises or resumes a project (session pilot `CLAUDE.md`, task tracker, memory substrate). `memory`: the 3-layer memory engine (Cold decisions / Warm syntheses / Hot logs), so human decisions are never overwritten by a regeneration. `lint`: audits a project folder against those conventions. `claude-md`: audits and refactors a bloated project `CLAUDE.md`. |
| `folder-analyzer-optimizer` | Turns a heterogeneous document folder (PDF, DOCX, PPTX, XLSX) into a navigable Markdown knowledge base. |

### `consulting-deck-builder`

From storyline to deck: storyline coaching before any slide, then deck building, deck audit and text review against AI tells.

| Skill | What it does |
|---|---|
| `storyline` | Coaches a consultant to build a storyline that holds before any slide: mission context, governing question, one-sentence answer, pyramid, ghost deck, robustness tests. Keeps a mission lexicon in the client's words, checks that no title relies on an undefined notion, and drafts a short sponsor questionnaire when the decision-maker's belief or resistance is unknown. One skill, six commands: `create` (coach, the consultant writes; the skill shows which frameworks it applies and why, then recommends a framework once the consultant has chosen and justified theirs), `create express`, `review` (qualitative diagnosis, no rewrite), `angles` (alternative angles, no recommendation), `explain` (where each framework is used, why, what it brings out, which alternative was set aside and at what trade-off; alternatives before the consultant's choice stay neutral), `export` (configurable, for a slide generator). Every framework carries a reliability label. |
| `deslop` | One skill, three modes against AI tells. `text`: quality gate before a text ships, in FR and EN, with consulting-specific tells. `deck-audit`: audits a deck slide by slide, 31 tells ranked by how well they actually separate AI decks from real ones, the five diagnostic ones first. `deck-build`: builds a deck, or writes the paste-in prompt for Gamma, Copilot or ChatGPT, under the same rules. |
| `humanize-output` | Applies anti-AI-pattern rewrites to de-roboticise any LLM-produced text. |

### `consulting-file-naming`

One file naming convention for deliverables, applied just before delivery. Firm name is configurable.

| Skill | What it does |
|---|---|
| `file-naming-standard` | Enforces a `<Client> x <Firm>_<Mission> - <Deliverable>_YYYYMMDD.<ext>` convention just before delivery. Firm name is configurable. |

### `consulting-organisation`

Meeting summaries, decision tools and clean session handoffs.

| Skill | What it does |
|---|---|
| `meeting-summary` | Turns a raw meeting transcript into a structured, professional write-up. |
| `decision-toolkit` | Generates decision-making tools: step-by-step guides, bias checkers, scenario explorers, interactive dashboards. |
| `session-handoff` | Starts a clean session carrying only the context the next task needs, instead of `/compact`. |

### `consulting-research`

Sourced competitive benchmarks, multi-source deep research and fact checking.

| Skill | What it does |
|---|---|
| `benchmark` | Full competitive benchmark pipeline: scoping, actor research, live scraping and screenshot capture, sourced scorecard, PPT-ready output. Two axes drive it, `benchmark_nature` (offer / maturity / generic) and `sector`. |
| `deep-research` | Multi-source research report with citation tracking and evidence persistence. For literature reviews, market analyses, due diligence, policy briefs. |
| `fact-checker` | Systematic fact verification against evidence, with an explicit confidence verdict per claim. |

### `consulting-tools`

Deliverable panel review, process interviewing, prompt optimisation, usage diagnostic and skill creation.

| Skill | What it does |
|---|---|
| `deliverable-panel-review` | Multi-perspective critical review of a consulting deliverable. |
| `process-interviewer` | Interrogates you until the plan in your head is complete and unambiguous, before any building starts. |
| `prompt-optimizer` | Analyses and rewrites prompts, teaching the framework rather than just shipping the prompt. |
| `personal-insights` | Cognitive diagnostic of how you actually use Claude: delegation patterns, blind spots, atrophy risks. |
| `skill-creator` | Reverse-engineers a skill from a task you just finished. |

### Migrating from `consulting-skills` 1.x

The single `consulting-skills` plugin is gone. Uninstall it, then install the plugins you need. No capability was dropped, seven skills became modes:

| Before | Now |
|---|---|
| `project-init`, `project-memory`, `project-lint` | `project`, modes `init`, `memory`, `lint` |
| `instructions-audit` | `project`, mode `claude-md` |
| `de-slop` | `deslop`, mode `text` |
| `deck-slop`, `deck-slop-build` | `deslop`, modes `deck-audit`, `deck-build` |

If you edited `project-memory/references/config.example.md`, carry your changes over to `project/references/memory/config.example.md`.

## Configuration

Three skills expect one value of your own:

- **`file-naming-standard`** — set your firm name via the `FIRM_NAME` environment variable, the `--firm` flag, or a `Cabinet : <name>` line in the project `CLAUDE.md`. Defaults to `Firm`.
- **`storyline`**: `export` reads an optional local config (`storyline-export.yaml`, a `Storyline export : <path>` line in the project `CLAUDE.md`, or `STORYLINE_EXPORT_CONFIG`) that maps the storyline to your slide generator's input format. Template in `plugins/consulting-deck-builder/skills/storyline/references/export-config.example.md`. Without it, `export` writes a neutral format. Its writing pass uses the `clarity` skill when installed, and falls back to `deslop` (mode `text`) from the same plugin.
- **`project`**: `plugins/consulting-project/skills/project/references/memory/config.example.md` holds the decision domains, milestones, `context.md` schema and log retention policy. Edit it in place; the `init` mode proposes adjustments at init.

`benchmark` ships no brand charter by design: visual identity is resolved per mission through `references/branding.md`, from an external brand skill, a token file, or a neutral fallback.

## Anonymisation

Every firm name, client name and engagement reference has been removed. Example actors in the evals and reference docs (Velora, Carvio, Sharego, Banque Solaris, Mutualis, TransRail…) are fictional. Public methodology references, such as looking up a group-level ESG report for a brand owned by LVMH or Kering, are kept because they are public method, not client data.

## License

MIT. `deslop` (mode `text`) adapts prior work by Hardik Pandya (hvpandya.com), also MIT. Its deck modes distil *Remove the AI slop from your decks* (Paul Moss, Analyst Academy, November 2026); the rules are rewritten in their own words and the source PDF is not redistributed.
