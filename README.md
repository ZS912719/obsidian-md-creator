# Obsidian Markdown Creator

An agent skill that helps Codex and other coding agents produce editable Markdown that renders correctly in Obsidian. It guides the agent through writing and reviewing formulas, YAML properties, callouts, Mermaid diagrams, tables, and code blocks, and includes a Python checker for common source errors.

## What the skill does

- Creates and edits study notes with explanations, formulas, examples, diagrams, and exercises suited to your request.
- Preserves Obsidian syntax: `$...$` inline math, standalone `$$` display delimiters, native callouts, and fenced Mermaid diagrams.
- Writes Markdown directly as UTF-8 without a BOM, avoiding conversions that can escape or rewrite the source.
- Keeps literal code examples intact during formatting fixes.
- Checks common encoding, frontmatter, fence, display-math, and table errors without changing the input files.
- Directs the agent to inspect representative features in Obsidian Reading View when access is available.
- Provides an optional Google Drive synchronization workflow when you explicitly request it or your project requires it. You supply the account, destination, and connector.

This is an instruction package for an agent, not an Obsidian plugin. The checker is a heuristic scanner, not a complete Markdown, YAML, LaTeX, or Mermaid parser. Passing it does not prove correct rendering or technical accuracy. The agent should report static checks separately from actual Obsidian verification.

## Requirements

- An agent harness that can load a `SKILL.md` directory and read/write files.
- Python 3.10+ for the checker; it uses only the standard library. If Python is unavailable, the agent can review the source manually and disclose that the checker was not run.
- Git for the command-line installation examples.
- Obsidian for actual rendering verification; a connected Drive tool only if synchronization is needed.

## Install for Codex

### Option 1: Ask Codex to install it

Paste this into Codex:

```text
Use $skill-installer to install obsidian-study-notes from:
https://github.com/ZS912719/obsidian-md-creator/tree/main/skills/obsidian-study-notes
Include the entire skill directory, including scripts and references.
If a skill with that name already exists, report it before replacing anything.
```

Codex includes a skill installer that accepts GitHub repositories. If the installed skill does not appear, restart Codex. See the [official Codex skills guide](https://developers.openai.com/codex/skills/).

### Option 2: Install from the command line

Run these commands from a directory where you want to keep a checkout. They install into Codex's user skill directory and stop if a same-named skill already exists.

**macOS / Linux (Bash)**

```bash
git clone https://github.com/ZS912719/obsidian-md-creator.git && (
  set -eu
  skill_target="$HOME/.agents/skills/obsidian-study-notes"
  if [ -e "$skill_target" ] || [ -L "$skill_target" ]; then
    echo "Skill already exists: $skill_target" >&2
    exit 1
  fi
  mkdir -p "$HOME/.agents/skills"
  cp -R obsidian-md-creator/skills/obsidian-study-notes "$skill_target"
)
```

**Windows (PowerShell)**

```powershell
git clone https://github.com/ZS912719/obsidian-md-creator.git
if ($LASTEXITCODE -ne 0) { throw 'Clone failed; choose an unused checkout directory.' }
$skillTarget = Join-Path $HOME '.agents/skills/obsidian-study-notes'
if (Test-Path -LiteralPath $skillTarget) { throw "Skill already exists: $skillTarget" }
New-Item -ItemType Directory -Force (Split-Path -Parent $skillTarget) | Out-Null
Copy-Item -LiteralPath 'obsidian-md-creator/skills/obsidian-study-notes' -Destination $skillTarget -Recurse
```

For project-only installation, copy the same complete directory to `.agents/skills/obsidian-study-notes/` inside the target project instead. Codex discovers user and project skills from these locations; see [skill discovery](https://developers.openai.com/codex/skills/).

Copy the whole directory, not just `SKILL.md`: its instructions reference the bundled scripts and reference documents. To update an installation, pull the checkout, compare the installed directory, and replace it deliberately after preserving any local changes.

## Install for other harnesses

Use the same skill directory; no Codex-specific tool is required by its instructions. After cloning, copy `skills/obsidian-study-notes/` into a supported location:

| Harness | Project installation | User installation | Guide |
| --- | --- | --- | --- |
| Claude Code | `.claude/skills/obsidian-study-notes/` | `~/.claude/skills/obsidian-study-notes/` | [Official skills guide](https://code.claude.com/docs/en/skills) |
| OpenCode | `.opencode/skills/obsidian-study-notes/` | `~/.config/opencode/skills/obsidian-study-notes/` | [Official skills guide](https://opencode.ai/docs/skills/) |

You can also ask the target agent:

```text
Install the skill directory skills/obsidian-study-notes from
https://github.com/ZS912719/obsidian-md-creator into this harness's
project-level skills directory. Preserve all supporting files. Report any
existing installation before replacing it, and verify skill discovery.
```

For another harness, consult its skill discovery documentation. If it cannot discover skills, explicitly ask the agent to read `SKILL.md` and the referenced resources from the checkout. This is manual instruction loading; it does not register a native skill. Harness installation instructions are documentation-based; this repository does not certify every harness through live integration tests.

## Use it

In Codex, invoke the skill explicitly:

```text
Use $obsidian-study-notes to create notes/attention.md in English.
Explain scaled dot-product attention, define the notation and tensor shapes,
include a Mermaid data-flow diagram and a Python example, and add exercises.
Run the bundled checker. Report whether you actually verified the result
in Obsidian Reading View. Save locally; do not synchronize to Drive.
```

In Claude Code, use `/obsidian-study-notes` followed by the request. In other harnesses, ask the agent to load `obsidian-study-notes` using that harness's skill mechanism.

Specify the topic, language, audience, destination, and desired coverage. For an existing note, provide its path and the changes you want. Drive synchronization is conditional and requires your configured destination and available tools; installation alone does not trigger uploads.

To check a note directly, run from the repository root:

```bash
python skills/obsidian-study-notes/scripts/validate_markdown.py notes/attention.md
```

Multiple file arguments are supported. Exit codes: `0` = no detected errors (warnings may remain), `1` = validation errors, `2` = invalid CLI arguments. Review warnings and inspect rendering in context.

## Architecture and technical choices

```mermaid
flowchart TD
    A["User request and project rules"] --> B["Agent loads SKILL.md"]
    B --> C["Read relevant syntax references"]
    C --> D["Write or edit raw Markdown"]
    D --> E["Python source checks and manual review"]
    E --> F["Obsidian Reading View when available"]
    F --> H["Optional authorized Drive synchronization"]
    H --> G["Deliver files and verification results"]
```

- **Portable skill directory:** plain Markdown instructions and relative references can be loaded by different harnesses.
- **Native Obsidian syntax:** editable formulas and diagrams remain in the Markdown source.
- **Direct UTF-8 output:** avoids unnecessary Markdown-to-Markdown conversion and accidental escaping.
- **Standard-library Python checker:** provides repeatable, read-only source checks without a dependency installation step.
- **Conditional synchronization:** keeps personal account and destination configuration outside the reusable skill.

```text
skills/obsidian-study-notes/
├── SKILL.md
├── references/
│   ├── obsidian-syntax.md
│   └── drive-sync.md
└── scripts/
    ├── validate_markdown.py
    └── test_validate_markdown.py
```

Run the existing scanner regression tests:

```bash
python skills/obsidian-study-notes/scripts/test_validate_markdown.py
```

They cover selected valid and malformed inputs, literal code preservation, delimiter and fence handling, table checks, CLI exit codes, and unchanged input bytes. They do not test the Obsidian application or model-generated note quality.

## License

[MIT](LICENSE).
