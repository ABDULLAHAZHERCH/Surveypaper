# Survey Paper Rules (`IEEEoj.cls` / `ojcoms.tex`)

**Paper:** Resource-Constrained Optimization for Privacy-Preserving Decentralized Federated Learning over Wireless Networks
**Template:** IEEE Open Journal (`IEEEoj.cls`, two-column layout)

## 1. Template & File Protection
- **NEVER modify** `IEEEoj.cls`, `ojcoms.png`, or any existing files inside `figures/` unless explicitly asked.
- **Do NOT alter** the `\documentclass`, preamble packages, page margins, headers, title block, or `\author` macros in `ojcoms.tex`.
- **Edit only** the specific section, table, or line range requested in `ojcoms.tex` (and `references.bib` only when explicitly asked).
- Do not add new `\usepackage{...}` commands without checking for conflicts with `IEEEoj.cls` first.
- **Protected skeleton file:** `ojcoms.tex` is now a protected skeleton file; future section and table edits must target the corresponding files inside `sections/` unless explicitly instructed otherwise.

## 2. Citations & Grounding (`references.bib` + `notes/`)
- **NEVER invent, guess, or recall** citation keys, authors, DOIs, years, or metrics from memory.
- Only use `\cite{...}` keys that **already exist** inside `references.bib`.
- Base all technical claims, comparisons, and table entries strictly on the files inside `notes/` and `references.bib`. If a detail for one of the papers is missing from `notes/`, leave a clear `% TODO: verify in PDF` comment instead of guessing.
- Avoid bulk `read_file` calls on many PDFs in a single turn (which can trigger API stream timeouts); extract text locally with Python/CLI tools or process PDFs in small batches instead.
- Preserve all existing `\cite{...}`, `\ref{...}`, and `\label{...}` keys when tightening or rewriting prose.

## 3. IEEE Open Journal Two-Column Formatting
- Use `table*` and `figure*` for wide comparison tables or diagrams that span both columns; use `table` and `figure` only when content fits cleanly inside one column.
- Size single-column figures with `[width=\columnwidth]` and spanning figures with `[width=\textwidth]`.
- Keep tables clean using `booktabs` (`\toprule`, `\midrule`, `\bottomrule`) only if it is already loaded in `ojcoms.tex`; otherwise match the existing table style in the file.
- Use consistent terminology across sections (e.g., Decentralized Federated Learning (DFL), Differential Privacy (DP), Secure Aggregation (SecAgg)).

## 4. Safe Editing Workflow
- Show a clear diff of proposed changes before finalizing large edits.
- When editing prose, prioritize clarity, academic tone, and thematic synthesis across the literature rather than paper-by-paper summaries.

## 5. Human Academic Writing Style (No AI-Sounding Prose)
- **Ban AI clichés and filler phrases:** Never use overused LLM words or transitions such as "delve," "tapestry," "testament," "pivotal," "underscore," "realm," "ever-evolving," "landscape," "crucial," "seamless," "robust" (unless technically defined), "multifaceted," "notably," "moreover," "furthermore," "in summary," or "it is worth noting that."
- **Vary sentence length and rhythm:** Mix concise, direct statements (10–15 words) with longer analytical sentences. Avoid repetitive sentence starters or uniform paragraph lengths.
- **Cut hedging and meta-commentary:** Write directly about the methods, trade-offs, and results instead of announcing what a section is about (avoid "In this section, we will discuss..." unless strictly needed for survey navigation).
- **Prefer concrete technical details over vague praise:** Replace generic adjectives (e.g., "significant improvement," "efficient framework") with specific mechanisms, constraints, assumptions, or grounded numbers from `notes/`.
- **Synthesize critically, not robotically:** Group related papers by trade-offs, disagreements, and shared assumptions instead of writing "Author A did X. Author B did Y. Author C did Z."
- **Limit structural tells:** Avoid excessive bolding inside body paragraphs, em-dash overuse, and generic "triple-list" summaries at the end of every paragraph.
- **Preserve academic voice:** Keep prose formal, objective, and crisp—matching IEEE Open Journal papers—while sounding like a real researcher who read the 22 papers.