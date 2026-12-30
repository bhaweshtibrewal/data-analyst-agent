# Changelog

All notable changes to Data Analyst are listed here. Versions follow semantic versioning.

## v0.1.1

- Security: `sql_guard.py` called `select ... into new_table` read-only although it creates a table. It now fails, and so do
  statements that do not start like a query, MySQL `/*!` comments, unclosed quotes or comments and a backslash before a quote.
- Its help text now says what a text check cannot see: a function inside a select can still write, so use a read-only role.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.
