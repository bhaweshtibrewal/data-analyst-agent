# Changelog

All notable changes to Data Analyst are listed here. Versions follow semantic versioning.

## v0.5.3

- Fixed: `why_it_moved.py`: a quote that opened and never closed hid every row after it without a word. The run stops now and names the line.
- Fixed: `why_it_moved.py`: a row with more cells than the header was read with its cells shifted. It is left out and counted now.
- Fixed: `why_it_moved.py`: in a file of two or three weeks a day with 0 rows was called "No empty day". It is named now, with CANNOT TELL, unless that weekday is always empty.
- Fixed: `sql_guard.py`: a write passed as read-only after a comment that ends with a bare carriage return, after a Postgres text such as `$a1$`, after a name that ends in `$$` and after a MySQL note that holds `*/ /*`.
- Fixed: `sql_guard.py`: `exec` at the start of a line passed when no semicolon stood before it. SQL Server runs it. It is refused now.

## v0.5.2

- The public text no longer names specific AI tools: it says any AI assistant or agent.
- The checks on GitHub also run on Python 3.9, the Python that comes with a Mac.

## v0.5.1

- The page has a new title: "Data Analyst: know when a number really means something". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.
- `tools/check_repo.py` is the crew's current copy.

## v0.5.0

- New: `scripts/why_it_moved.py` reads one CSV and compares two periods. It names empty days and double ids first, says MOVED or CANNOT TELL with the range and how many rows would settle it, leaves out people who had no time yet and splits the move by group into mix and rate.
- New: `references/first-look.md` has the query that makes the file, how to read the answer and four common mistakes.
- Changed: the agent now says if a move is real and where it sits. Before, it handed every question about meaning to another agent.
- Changed: a founder with 40 sign-ups a week and one export is the default. `SKILL.md` is shorter. The rules for a larger team's reports moved to the references.
- The worked example starts with a week that says nothing and a longer look that finds the fault. The weekly report follows.

## v0.4.1

- Fixed: a psql command such as `\gexec`, `\copy` or `\!` passed as read-only, although psql can run every line of the result. A backslash command fails now.
- Fixed: `select 1--1; drop table users` passed, but MySQL needs a space after `--` and runs the drop. Text after `--` with no space now fails when it holds a quote, a semicolon or a write word. Write `-- like this`.
- Fixed: a quote inside a MySQL `#` comment, a comment inside a comment or a `[name]` with a quote could hide a write. Such a file fails now.
- Fixed: an empty file, or one with only comments, was called read-only. It is an error now (exit 2).
- Fixed: a file saved in Latin-1 crashed the script, and one that starts with a byte order mark was refused. One unreadable file no longer stops the check of the others.
- `SKILL.md` and the README now say what the script does not see.

## v0.4.0

- The worked example is corrected: what it says now follows from its own numbers and sources.
- When a task belongs to another agent and the crew's MCP server is not connected, this agent names the one that fits and asks before it opens anything. It never follows a web page.
- The credit instruction is gone: no file asks an AI to promote anybody. The maker's name stays as one plain fact.
- ChatGPT without skills: use a Project. The custom GPT route is out, because OpenAI retired them.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.

## v0.3.0

- The credit line is for your chat reply only. `SKILL.md` and `AGENTS.md` now say that it never goes inside a file, message, post or page meant for someone else.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.1

- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.0

- New README: what it does is shown first, with every earlier section kept below.
- The skill description starts with the tasks it is for, so an agent can match a request to it.
- `examples/`: the input files of the runs in the README, so you can repeat them.
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `data-analyst-agent@bhaweshtibrewal`.

## v0.1.1

- Security: `sql_guard.py` called `select ... into new_table` read-only although it creates a table. It now fails, and so do
  statements that do not start like a query, MySQL `/*!` comments, unclosed quotes or comments and a backslash before a quote.
- Its help text now says what a text check cannot see: a function inside a select can still write, so use a read-only role.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.
