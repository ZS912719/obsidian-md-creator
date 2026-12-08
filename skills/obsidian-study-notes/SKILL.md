---
name: obsidian-study-notes
description: Create, edit, and validate Obsidian study notes in editable Markdown, including mathematics, callouts, Mermaid diagrams, and technical examples. Use when the requested deliverable is an Obsidian-compatible learning note.
---

# Obsidian Study Notes

Produce technically accurate, editable Markdown that renders correctly in Obsidian. Preserve the requested scope, language, and level of detail.

## Resolve project requirements

Read applicable project instructions. Determine the output location, language, coverage, and any required synchronization destination. Keep account identities, absolute paths, remote folder IDs, development logs, and commit conventions in project configuration rather than this skill.

This skill requires file access and Python 3.10 or later for its checker. Use the host agent's available tools; no particular MCP tool name or vendor is required. If Python is unavailable, perform manual source checks and disclose that the automated checker was not run. Loading this skill does not grant additional permissions or authorize unrelated uploads.

## Author the note

- Write UTF-8 without BOM and use LF line endings. Write Markdown directly; do not run Markdown-to-Markdown conversion.
- Use `$...$` for inline mathematics and standalone `$$` lines for display mathematics. Explain notation, assumptions, input/output dimensions, and intermediate steps where useful.
- Put optional YAML frontmatter at the very beginning. Preserve native Obsidian callouts and fenced `mermaid` blocks.
- Preserve literal code content. Never apply global delimiter replacement inside code examples.
- Choose sections to fit the task: overview, concepts, derivations, data flow, applications, examples, exercises with answers when requested, and references. Do not force irrelevant sections into a short note.
- Introduce unfamiliar terms, explain example inputs and outputs, identify pseudocode, and distinguish teaching simplifications from production behavior.
- Verify factual claims against suitable sources when needed. Prefer primary references. Do not invent citations or claim unexecuted examples were tested.

Read [references/obsidian-syntax.md](references/obsidian-syntax.md) when working with formulas, metadata, callouts, Mermaid, tables, or rendering failures.

## Validate source and behavior

Resolve the skill directory from the location of this SKILL.md, not from the current project directory. Run its bundled checker with the actual skill directory and note paths:

```bash
python "<skill-directory>/scripts/validate_markdown.py" "path/to/note.md"
```

It accepts multiple files, reports file names and line numbers, and never changes input files. Exit codes: 0 means no detected errors (warnings may remain), 1 means a validation error, and 2 means invalid CLI arguments. Review warnings in context; do not automatically rewrite intentional literal characters.

The checker covers UTF-8/BOM, empty files, line endings, frontmatter boundaries and indentation, code fences, common math delimiter errors, and simple pipe tables. It is a heuristic scanner, not a complete Markdown, YAML, LaTeX, or Mermaid parser. Manually inspect inline formulas, YAML values, callout continuation prefixes, links, and diagram syntax. Run relevant executable examples when feasible; do not execute arbitrary embedded code merely to validate formatting.

When Obsidian access is available, sample present features in Reading View: YAML properties, an inline formula, a multiline formula, a callout, a Mermaid diagram, and a highlighted code block. On rendering failure, inspect the original characters first. Report source validation separately from actual rendering verification.

## Synchronize when required

If the user or project requires Google Drive synchronization, read [references/drive-sync.md](references/drive-sync.md). Otherwise deliver locally. Do not infer a destination or upload permission from this skill alone.

## Deliver

Provide only verified file links. Briefly describe coverage, automated and manual checks, actual rendering checks, and synchronization results when applicable. If a required tool is unavailable, finish independent work and clearly identify the remaining step. Never claim rendering, code execution, upload, or checksum verification that was not performed.
