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

## 5. Human Academic Writing Style & Anti-AI-Pattern Rules
All drafting and rewriting for `ojcoms.tex` and `sections/*.tex` must counter AI-detection signals (perplexity, burstiness, syntactic uniformity, discourse templates, and surface-paraphrase fingerprints) while maintaining authentic IEEE Open Journal scholarship. Follow the full step-by-step protocol in `.agents/skills/ieee-humanizer/SKILL.md`.

- **Protected LaTeX & Grounding (Hard Lock):** Never alter `\documentclass`, `IEEEoj.cls`, preamble macros, `\cite{}`, `\ref{}`, `\label{}`, equations, or numeric results. Ground every technical claim strictly in `notes/literature_matrix.csv`, `notes/literature_matrix.md`, and `references.bib`; never invent facts, metrics, or citations.
- **Raise Perplexity (Kill Predictable LLM Phrasing):** Ban high-probability AI vocabulary and clichés: *delve, tapestry, testament, pivotal, underscore, realm, landscape, ever-evolving, crucial, seamless, multifaceted, holistic, paradigm, robust (unless mathematically defined), comprehensive, notably, moreover, furthermore, additionally, consequently, in summary, it is worth noting that, plays a vital role, paves the way, sheds light on.* Prefer concrete wireless/FL mechanics (e.g., *uplink fading, gradient staleness, DP noise budget, gossip convergence lag*) over vague adjectives (*efficient, effective, significant, promising*).
- **Force High Burstiness (Break Uniform Sentence & Paragraph Rhythm):** Never write 3+ consecutive sentences of similar word count. Deliberately alternate short, direct sentences (7–12 words) with longer analytical sentences (24–35 words), and vary paragraph lengths naturally across each section (mixing tight 2–3 sentence paragraphs with dense 5–6 sentence paragraphs).
- **Break Formulaic AI Structure & Embeddings:** Never use the default AI abstract/section arc (*"X has witnessed rapid growth... However, Y faces challenges... To address this, Z has emerged... In this survey, we provide a comprehensive review... Finally, we discuss open challenges."*). Start paragraphs directly with a specific bottleneck, mechanism, or contradiction between cited works. Cut meta-commentary (*"In this section, we examine..."*, *"As discussed earlier..."*) and generic wrap-up sentences at the end of paragraphs.
- **Eliminate Syntactic Tells:** Ban participial sentence openers (*"Leveraging...," "Addressing...," "By combining...," "Recognizing...," "Utilizing..."*). Break "rule-of-three" parallel lists (*"fast, scalable, and private"*) into 2 specific points or uneven phrasing instead. Strip mechanical sentence-initial transitions; connect ideas through technical logic or brief plain markers (*"Still," "Yet," "In practice," "Even then"*). Synthesize papers critically by trade-off and failure mode rather than sequential "Author A did X. Author B did Y." summaries, and avoid excessive inline bolding or em-dash overuse.
- **Two-Pass Drafting, Self-Audit & Detector-Fix Protocol:** Execute `.agents/skills/ieee-humanizer/SKILL.md` when drafting or rewriting: build a raw bullet **Pass 1 (Fact Skeleton)** from `notes/`, compose fresh **Pass 2 (Structural Composition)** prose directly from that skeleton (never by synonym-swapping an earlier AI paragraph), and run the 5-point **Self-Audit** (banned words, 3+ similar-length sentences, participial openers/rule-of-three chains, generic closers, and `\cite{}`/`\ref{}` preservation) before showing a diff. When the user pastes sentences flagged by GPTZero or Turnitin, restructure only those sentences via clause reordering, splitting/merging, and concrete paper grounding rather than synonym swaps.