# Obsidian syntax and review

Use this reference for the features present in the requested note. These conventions preserve editable source; they do not replace actual rendering verification.

## Encoding and metadata

Write UTF-8 without BOM, preferably with LF. Optional frontmatter must begin on the first line with `---`, use spaces for YAML indentation, and end with `---`. Do not confuse body horizontal rules with metadata. Validate YAML with a YAML parser when available; the bundled checker only checks boundaries and indentation, not YAML semantics.

```yaml
---
title: Attention study note
aliases:
  - Attention overview
tags:
  - machine-learning
---
```

## Mathematics

Use inline `$d_k = d_{model}/h$` and standalone display delimiters:

```markdown
For $Q \in \mathbb{R}^{n_q \times d_k}$,
$K \in \mathbb{R}^{n_k \times d_k}$, and
$V \in \mathbb{R}^{n_k \times d_v}$:

$$
\operatorname{Attention}(Q,K,V)
= \operatorname{softmax}\left(\frac{QK^\top}{\sqrt{d_k}}\right)V
$$

Softmax acts across the key dimension. The output has shape
$n_q \times d_v$.
```

Explain symbols and assumptions; distinguish general definitions from model-specific settings. Do not use standalone `\[` or `\]`, HTML entities such as `&#91;`, or full-width brackets as delimiters. These characters may be intentional in prose or examples: inspect context before fixing them. Avoid spaces immediately inside inline dollar delimiters. Escape currency dollar signs when needed. Do not rewrite literal syntax in code blocks or inline code.

## Callouts

```markdown
> [!note] Dimensions
> Check the key dimension before matrix multiplication.
>
> Every content line, including a separating blank line, keeps its quote prefix.
```

Common types include `note`, `abstract`, `info`, `tip`, `important`, `warning`, `success`, `question`, and `failure`. Obsidian also supports aliases and custom callout types; assess project usage before rejecting an unfamiliar type. Preserve quote prefixes and folding markers such as `[!tip]-`. Use callouts for selected points rather than every paragraph.

## Mermaid

````markdown
```mermaid
flowchart TD
    A["Input (query)"] --> B["Retrieve: candidate chunks"]
    B --> C["Answer with evidence"]
```
````

Keep diagrams simple, quote labels containing punctuation, and close the code fence. Use a Mermaid parser or the actual Obsidian renderer to verify diagram syntax; a closed fence alone does not prove validity. Do not replace requested editable Mermaid with an image.

## Code and tables

Use a meaningful fence language (`python`, `json`, `bash`, or `text` for pseudocode). An outer fence must be longer than literal inner fences when showing Markdown examples. Keep code unchanged during text cleanup. Check indentation, API arguments, shapes, mask semantics, and expected outputs separately from Markdown validation.

Pipe tables require consistent column counts. Escape literal pipes as `\|`, including pipes inside inline code where required by the table renderer. Prefer prose for long explanations and use tables for actual comparisons. The checker handles escaped pipes and ignores inline-code spans, so manual review of code containing unescaped pipes in a table is still required.

## Rendering review

Open the note in Obsidian Reading View and inspect representative features that are actually present. Confirm metadata properties, formula rendering, callout boundaries, Mermaid content, table alignment, and code highlighting. Check local links against their intended vault location. If Obsidian is unavailable, report static checks only.
