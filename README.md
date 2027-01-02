<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Data Analyst Agent: See if a number really moved, where it moved and if you can trust the data. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Data Analyst: know when a number really means something

AI agent skill for any AI assistant or agent.

<h3>See if a number really moved, where it moved and if you can trust the data.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.5.2" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/data-analyst-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of why_it_moved.py on invented sign-ups: one day has no data, activation moved from 45 to 33 percent and the fall sits with people on a phone." width="100%"></picture></p>

</div>

**Data Analyst Agent** is a free, open-source AI agent skill. It says if a number really moved or if it is chance, finds the group it sits in, writes read-only SQL and compares sources that disagree. It works in any AI assistant or agent that loads the open Agent Skills format, local agents included (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>Cannot tell is an answer</h3>

<img align="right" src="assets/row-1.svg" alt="Cannot tell is an answer: a captured run" width="470">

One week of a small product often says nothing, and it tells you so.

<br clear="all">

<h3>Only queries that read get through</h3>

<img align="right" src="assets/row-2.svg" alt="Only queries that read get through: a captured run" width="470">

A select that locks rows on a live database is flagged with its line number.

<br clear="all">

<h3>No silent corrections</h3>

<img align="right" src="assets/row-3.svg" alt="No silent corrections: quoted from the worked example" width="470">

When an old figure changes, the report says which one and why.

<br clear="all">

<h3>Two sources have to agree</h3>

<img align="right" src="assets/row-4.svg" alt="Two sources have to agree: quoted from the worked example" width="470">

It counts the same thing in two places and explains any gap before you see the number.

<br clear="all">

**What it won't do:** what to build next (use the [Product Analyst Agent](https://github.com/bhaweshtibrewal/product-analyst-agent)) or tracking tags and attribution (use the [Marketing Measurement Engineer Agent](https://github.com/bhaweshtibrewal/marketing-measurement-engineer-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

The Data Analyst agent says if a number moved, where it moved and if you can trust the data.

0. **Real or chance.** Two periods from one CSV, with holes named first and the move split by group (`scripts/why_it_moved.py`).
1. **Schema first.** Confirm tables, columns, types and time zones.
2. **Read-only SQL.** Saved with outputs, exclusions applied to every query.
3. **Reconciliation.** Each source checked against its partner, gaps reported not fixed.
4. **Weekly report.** One template, this period against last, sources on every cell.
5. **Anomaly list.** What moved without an explanation, handed to the analyst.
6. **No personal data.** Counts and ids only. Counts under 5 show as "<5" outside the team.
7. **Fair comparisons.** Equal windows, observed or derived labels, what moved since last time and a numeric breakdown
   of every fall.

`scripts/sql_guard.py` refuses any query file with a write or schema word outside comments. The SQL patterns cover a
cohort table with retention percent, first-B-after-A conversion and safe live reads (read-only transaction, timeout,
time window, replica). The report template has generic rows and a leader summary view.

External datasets pass ingest guards first: a schema check, a row-count floor, parsed id counts and a checksum.

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/data-analyst-agent
cd data-analyst-agent/examples
python3 ../skills/data-analyst-agent/scripts/why_it_moved.py signups.csv --date signed_up --done activated_on --within 7 --id id --asof 2026-12-27 --days 28 | sed -n "4,5p;7,8p;9,15p"
python3 ../skills/data-analyst-agent/scripts/why_it_moved.py signups.csv --date signed_up --done activated_on --within 7 --id id --asof 2026-12-27 | grep ^3
python3 ../skills/data-analyst-agent/scripts/sql_guard.py lock.sql
```

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/data-analyst-agent
```

It works in any AI assistant or agent that loads the open Agent Skills format. The routes are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any AI assistant or agent that speaks MCP with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
npx -y bhaweshtibrewal-crew --only data-analyst-agent
# the whole crew
npx -y bhaweshtibrewal-crew
```

Add the line as an MCP server in your assistant's settings. Setup lines for each kind of client are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

The skill works first and sets up later. It asks for one file and what counts as done. After the first result it can save your answers
in `.crew/data-analyst-agent.md`, next to `.crew/profile.md` (shared by every crew member), when you agree. Say "reconfigure" later to
change them. No secrets are stored, only environment variable names.

## How it works

1. The skill is one folder: `skills/data-analyst-agent/SKILL.md` plus 5 reference files that load only when a step needs them and one standard-library script.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is plain Markdown plus small standard-library Python scripts: no binary, no background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Never invent or estimate a number. A gap is `[DATA_NEEDED]`.
- Read-only always. Never correct data by hand.
- Counts and ids only. No names, emails or user content in a file or a chat. Counts under 5 become "<5" outside the team.
- Test data is never shown as real use.
- After a change is not because of a change. Write "after the release", never "due to the release".
- Every number carries its source, period and the time it was read. Short, plain sentences.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "Produce this week's product numbers."
- "How many accounts reached the core action last month?"
- "Reconcile our analytics events against the database."
- "Write a query for the funnel dashboard."
- "Check the data quality of the events table."
- "Pull the last 30 days of job costs."
- "Build a cohort table of sign-ups by week."
- "Why did this KPI fall? Break it down by segment."
- "Write a BigQuery retention query."

## Example prompts

```text
Produce this week's product numbers from the definitions in docs/metrics.md. Write each query to sql/, apply the exclusions list and fill the report template.

Reconcile the "signup_completed" analytics export in exports/ against the accounts table for last month and explain any gap.

Write a read-only cohort query for weekly retention from db/schema.sql. Check the schema first.

Activation fell from 46 to 41 percent this week. Break the fall down by sign-up source with numbers only.
```

</details>

<details>
<summary><b>Use it with any AI assistant or agent</b></summary>

## Use it with

Data Analyst Agent is one folder in the open Agent Skills format (`skills/data-analyst-agent/SKILL.md`), so any AI assistant or agent that loads that format can use it as a skill. This repo's CI checks the format with the Agent Skills validator.

| Where you work | How to add it |
| --- | --- |
| A coding agent that loads skills | Copy `skills/data-analyst-agent/` into `.agents/skills/` in the project or `~/.agents/skills/` for every project, or into the skills folder your agent's docs name |
| An assistant with a plugin marketplace | `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install data-analyst-agent@bhaweshtibrewal` |
| A chat assistant that takes skill uploads | Upload the folder, a `.zip` of it (ready on the [latest release](https://github.com/bhaweshtibrewal/data-analyst-agent/releases/latest)) or `SKILL.md` as a skill, with code execution on where it asks |
| A chat assistant without skills | Add `SKILL.md` to a project and ask it to follow the file |
| Any assistant that speaks MCP | Add `npx -y bhaweshtibrewal-crew --only data-analyst-agent` as an MCP server |
| A local agent on a local model | Copy the folder into the agent's skills folder, the same way as a coding agent |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions |

One copy into the shared `.agents/skills/` folder serves every agent that reads it:

```bash
git clone https://github.com/bhaweshtibrewal/data-analyst-agent
mkdir -p ~/.agents/skills && cp -R data-analyst-agent/skills/data-analyst-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. Some hosted assistants give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Data Analyst Agent?

Data Analyst Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It says if a number really moved or if it is chance, finds the group it sits in, writes read-only SQL and compares sources that disagree.

### Does Data Analyst Agent work with my AI assistant?

Yes. Data Analyst Agent is a skill in the open Agent Skills format, so any AI assistant or agent that loads `SKILL.md` folders can use it: coding agents, chat assistants that take skill uploads and local agents. One that does not load skills can follow `AGENTS.md`. Every route is under [Use it with](#use-it-with).

### Can Data Analyst Agent run with a local model?

Yes, through any local agent that loads skills. Copy the folder into `~/.agents/skills/` (or the folder that agent's docs name), then start the agent on a local model.

### How is Data Analyst Agent installed?

Run `npx skills add bhaweshtibrewal/data-analyst-agent`. The other routes are under [Install](#install): a plugin marketplace, a manual copy or `AGENTS.md`.

### Is Data Analyst Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install data-analyst-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/data-analyst-agent
/plugin install data-analyst-agent@data-analyst-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/data-analyst-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/data-analyst-agent
cp -R data-analyst-agent/skills/data-analyst-agent ~/.agents/skills/
```

For one project only, copy into `<project>/.agents/skills/` instead. An agent that reads skills from another folder names it in its docs.

### 5. Any other AI assistant or agent

Copy `skills/data-analyst-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The routes are
under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/data-analyst-agent/SKILL.md          the workflow (Agent Skills format)
skills/data-analyst-agent/references/       playbooks, templates and checklists the workflow loads
AGENTS.md                         the same workflow for other agents
tools/check_repo.py               lint: leaks, ids, contact details, house style
.claude-plugin/plugin.json        plugin manifest
.claude-plugin/marketplace.json   single-plugin marketplace
.github/workflows/check.yml       CI: lint, skill format check, gitleaks
CHANGELOG.md                      release notes
assets/                           header, demo and social preview images
llms.txt                          a short map of this repo for coding agents
CITATION.cff                      how to cite this repo
.github/repo-meta.json            GitHub description and topics
```

## Checking the repo

```bash
export CHECK_BANNED_WORDS=path/to/banned-words.txt   # your own private list, one word per line, never committed
python3 tools/check_repo.py --generic   # --generic: the video-study checks (post ids, view counts, captions) are off
gitleaks detect --source .
pip install skills-ref && agentskills validate skills/data-analyst-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

<details>
<summary><b>More</b></summary>

## What the scripts do not see

`why_it_moved.py`: It does not see why people did something, rows your tool never recorded or if your definition is a good one.
It compares two periods. It does not forecast.

`sql_guard.py`: It does not see what a function, a view or your database's settings do. Always connect with a read-only role.
It does not check that a query is right, only that its text holds no write.

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/data-analyst-agent/issues/new?template=agent-got-it-wrong.yml&agent=Data%20Analyst%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/data-analyst-agent/edit/main/skills/data-analyst-agent/SKILL.md), change it and press the green button. GitHub makes
  your own copy and the pull request.
- **Suggest an agent we do not have:** [open the form](https://github.com/bhaweshtibrewal/ai-agents/issues/new?template=request-an-agent.yml).

Every report gets an answer or a fix within 15 days. [How it works, in one page](https://github.com/bhaweshtibrewal/ai-agents/blob/main/CONTRIBUTING.md).

## About the maker

Built by **Bhawesh Tibrewal**, an AI entrepreneur helping the world adapt to AI. His ventures:

- **[Xtarvrse](https://xtarvrse.com)**: starts and runs AI companies, one for each problem people face with AI.
- **[Quayutec](https://quayutec.com)**: one room where AI agents, tools and people work together.
- **[Xtarwall](https://xtarwall.com)**: agentic security for everything you ship.

Want help getting more from this skill, or a version tuned to your team? Connect with Bhawesh on
[LinkedIn](https://www.linkedin.com/in/bhaweshtibrewal), [GitHub](https://github.com/bhaweshtibrewal) or
[bhaweshtibrewal.com](https://bhaweshtibrewal.com).

## Licence

Apache License 2.0. See `LICENSE` and `NOTICE`. To cite this repo, use `CITATION.cff`.

Data Analyst Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
