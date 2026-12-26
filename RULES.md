# Survey Paper Rules (`IEEEoj.cls` / `ojcoms.tex`)

**Paper:** Resource-Constrained Optimization for Privacy-Preserving Decentralized Federated Learning over Wireless Networks
**Template:** IEEE Open Journal (`IEEEoj.cls`, two-column layout)

## 1. Template & File Protection
- **NEVER modify** `IEEEoj.cls`, `ojcoms.png`, or any existing files inside `figures/` unless explicitly asked.
- **Do NOT alter** the `\documentclass`, preamble packages, page margins, headers, title block, or `\author` macros in `ojcoms.tex`.
- **Edit only** the specific section, table, or line range requested in `ojcoms.tex` (and `references.bib` only when explicitly asked).
- Do not add new `\usepackage{...}` commands without checking for conflicts with `IEEEoj.cls` first.

## 2. Citations & Grounding (`references.bib` + `notes/`)
- **NEVER invent, guess, or recall** citation keys, authors, DOIs, years, or metrics from memory.
- Only use `\cite{...}` keys that **already exist** inside `references.bib`.
- Base all technical claims, comparisons, and table entries strictly on the files inside `notes/` and `references.bib`. If a detail for one of the papers is missing from `notes/`, leave a clear `% TODO: verify in PDF` comment instead of guessing.
- Preserve all existing `\cite{...}`, `\ref{...}`, and `\label{...}` keys when tightening or rewriting prose.

## 3. IEEE Open Journal Two-Column Formatting
- Use `table*` and `figure*` for wide comparison tables or diagrams that span both columns; use `table` and `figure` only when content fits cleanly inside one column.
- Size single-column figures with `[width=\columnwidth]` and spanning figures with `[width=\textwidth]`.
- Keep tables clean using `booktabs` (`\toprule`, `\midrule`, `\bottomrule`) only if it is already loaded in `ojcoms.tex`; otherwise match the existing table style in the file.
- Use consistent terminology across sections (e.g., Decentralized Federated Learning (DFL), Differential Privacy (DP), Secure Aggregation (SecAgg)).

## 4. Safe Editing Workflow
- Show a clear diff of proposed changes before finalizing large edits.
- When editing prose, prioritize clarity, academic tone, and thematic synthesis across the literature rather than paper-by-paper summaries.