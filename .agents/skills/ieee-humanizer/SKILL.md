---
name: ieee-humanizer
description: >-
  Draft, tighten, rewrite, or humanize LaTeX prose for the IEEE Open Journal
  survey paper (`ojcoms.tex` and `sections/*.tex`). Use whenever authoring new
  survey prose, revising `.tex` sections to counter AI-detection signals
  (perplexity, burstiness, syntactic uniformity, discourse templates, and
  surface-paraphrase fingerprints), or surgically rewriting specific sentences
  flagged by GPTZero or Turnitin while keeping LaTeX macros, equations,
  citations, and grounded metrics strictly locked.
---

# IEEE Open Journal Humanizer & Anti-AI-Pattern Protocol

Use this skill for all prose drafting, tightening, and detector-fix work on `ojcoms.tex` and `sections/*.tex`. Target the modular files inside `sections/` unless the user explicitly asks to edit `ojcoms.tex`.

---

## 1. Protected LaTeX & Grounding (Hard Lock)

Never breach these constraints during any draft or rewrite:

1. **LaTeX Structure Lock:** Never alter `\documentclass`, `IEEEoj.cls`, preamble macros, `\begin{equation}`/`\begin{aligned}` expressions, `table*`/`figure*` layouts, `\cite{...}`, `\ref{...}`, `\label{...}`, or reported numeric results.
2. **Citation Integrity:** Keep every existing `\cite{}`, `\ref{}`, and `\label{}` key verbatim. Only merge adjacent `\cite{a}` and `\cite{b}` into `\cite{a,b}` when two sentences are combined, without dropping or inventing keys.
3. **Strict Evidence Grounding:** Base every claim, assumption, trade-off, and number strictly on `notes/literature_matrix.csv`, `notes/literature_matrix.md`, and `references.bib`. Never invent facts, metrics, baselines, or citations; if a paper omits a detail, preserve or insert `% TODO: verify in PDF`.
4. **Template File Isolation:** Never modify `IEEEoj.cls`, `figures/ojcoms.png`, or `references.bib` during prose humanization.

---

## 2. Anti-AI Prose Rules (Countering Detection Signals)

Every drafted or revised paragraph must satisfy all four rule groups below while keeping formal, crisp IEEE Open Journal academic voice.

### 2.1 Raise Perplexity (Kill Predictable LLM Phrasing)
- **Banned AI Vocabulary & Clichés (Zero Tolerance):**
  *delve, tapestry, testament, pivotal, underscore, realm, landscape, ever-evolving, crucial, seamless, multifaceted, holistic, paradigm, robust (unless mathematically defined, e.g., Byzantine-robust aggregation), comprehensive, notably, moreover, furthermore, additionally, consequently, in summary, it is worth noting that, plays a vital role, paves the way, sheds light on.*
- **Replace Vague Praise with Concrete Mechanics:** Strip generic adjectives (*efficient, effective, significant, promising*) and name the exact wireless or FL mechanism instead (e.g., *uplink fading, gradient staleness, DP noise budget, gossip convergence lag, pilot overhead, energy-harvesting outage, neighbor mixing weight*).

### 2.2 Force High Burstiness (Break Uniform Sentence & Paragraph Rhythm)
- **No Flat Word-Count Streaks:** Never write 3 or more consecutive sentences of similar word count (treat adjacent sentences within roughly +/-4 words as similar).
- **Deliberate Sentence Alternation:** Pair short, direct claims (7–12 words) with longer analytical sentences (24–35 words) that pack conditions, constraints, or mathematical trade-offs.
- **Uneven Paragraph Shapes:** Vary paragraph lengths naturally within each subsection—mix tight 2–3 sentence paragraphs with denser 5–6 sentence analytical paragraphs.

### 2.3 Break Formulaic AI Structure & Embeddings
- **Banned Default AI Survey/Abstract Arc:** Never reproduce the template progression:
  *"X has witnessed rapid growth... However, Y faces challenges... To address this, Z has emerged... In this survey, we provide a comprehensive review... Finally, we discuss open challenges."*
- **Direct Technical Openings:** Start paragraphs immediately with a specific bottleneck, wireless/privacy mechanism, assumption, or contradiction between cited papers.
- **Zero Meta-Commentary or Wrap-Up Padding:** Cut throat-clearing announcements (*"In this section, we examine..."*, *"As discussed earlier..."*) and delete generic concluding sentences that simply restate the paragraph topic.

### 2.4 Eliminate Syntactic Tells
- **Ban Participial Sentence Openers:** Never begin a sentence with *"Leveraging...," "Addressing...," "By combining...," "Recognizing...," "Utilizing...,"* or similar `-ing` participial lead-ins.
- **Break "Rule-of-Three" Parallel Lists:** Avoid symmetric triple-adjective or triple-noun lists (*"fast, scalable, and private"*). Use 2 concrete points or asymmetric phrasing instead.
- **Strip Mechanical Transitions:** Do not start consecutive sentences with formal adverbial connectors. Connect ideas through technical cause-and-effect or brief plain markers (*"Still," "Yet," "In practice," "Even then"*).
- **Critical Cross-Paper Synthesis:** Group papers by shared constraints, competing assumptions, and failure modes instead of sequential *"Author A did X. Author B did Y."* summaries.
- **Typography Hygiene:** Avoid excessive inline bolding inside body paragraphs and avoid leaning on em-dashes as a default clause separator.

---

## 3. Workflow A: Two-Pass Drafting & Section Rewrite Protocol

Use this protocol whenever drafting a new section or rewriting an existing section in `sections/*.tex`. Never produce a revision by taking an existing AI paragraph and swapping synonyms.

### Step 0: Lock Snapshot & Grounding Read
1. Read the target `.tex` file (and exact line range if specified).
2. Record every existing `\cite{}`, `\ref{}`, `\label{}`, equation, and numeric value in the target block so none can drift.
3. Read the relevant entries in `notes/literature_matrix.csv`, `notes/literature_matrix.md`, and `references.bib` to verify exact mechanisms, assumptions, datasets, and limitations.

### Pass 1: Fact Skeleton (Raw Bullets Only)
Before writing any prose sentences, build a raw technical skeleton (in your working notes or scratch plan) organized by trade-off, bottleneck, or disagreement—not by paper order:
- Exact wireless channel assumption, resource constraint, or threat model.
- Exact algorithm or mathematical formulation and what breaks it (failure mode).
- Contradictions or unaddressed gaps across cited papers.
- Exact `\cite{...}` keys, `\ref{...}` pointers, and verified numeric bounds attached to each bullet.

### Pass 2: Structural Composition (From Skeleton, Not Paraphrase)
Draft fresh IEEE prose directly from the Pass 1 Fact Skeleton:
1. Open each paragraph with a concrete bottleneck, mechanism, or empirical tension—never a broad motivational truism or section announcement.
2. Plan sentence rhythm as you write: follow a 24–35 word analytical sentence with a 7–12 word declarative punch (or vice versa), checking that no 3 consecutive sentences sit in the same length band.
3. Vary paragraph sizes across the subsection (some 2–3 sentences, some 5–6 sentences) and stop each paragraph cleanly on its last technical point without a generic wrap-up sentence.
4. Use concrete wireless/FL terminology and plain markers (*"Still," "Yet," "In practice," "Even then"*) rather than banned connectors or participial openers.

### Step 3: Mandatory Self-Audit (Before Presenting Diff)
Run all five checks on every drafted or edited paragraph before showing the diff:
- **(a) Banned Lexicon Scan:** Confirm zero occurrences of any banned word/cliché from Section 2.1 (check case-insensitively and for inflected forms such as *delving, underscored, seamlessly, pivotally*) and zero unsupported vague adjectives (*efficient, effective, significant, promising*).
- **(b) Burstiness Check:** Count approximate words per sentence across each paragraph. Confirm zero runs of 3+ consecutive sentences with similar word counts, and confirm clear alternation between 7–12 word and 24–35 word sentences.
- **(c) Syntactic-Tell Check:** Confirm zero participial sentence openers (*Leveraging, Addressing, By combining, Recognizing, Utilizing*), zero rule-of-three parallel chains, zero mechanical transition chains, and zero sequential *"Author A did X. Author B did Y."* blocks.
- **(d) Structural Check:** Confirm zero default AI arc phrasing, zero unnecessary meta-commentary (*"In this section, we examine..."*, *"As discussed earlier..."*), and zero generic wrap-up closing sentences.
- **(e) Hard-Lock Diff Check:** Verify every original `\cite{}`, `\ref{}`, `\label{}`, equation, and numeric value is preserved verbatim, and every new technical detail traces directly to `notes/literature_matrix.csv`, `notes/literature_matrix.md`, or `references.bib`.

### Step 4: Present Diff & Pattern Report
1. Per `RULES.md` Section 4, present a clear unified diff before finalizing large edits (unless the user explicitly asks to apply immediately).
2. Below the diff, list the specific AI-detection patterns removed or broken (e.g., flat sentence-length streak split, participial openers removed, rule-of-three broken, vague adjective replaced with grounded mechanism).
3. After applying changes to `.tex` files, run a LaTeX build check and citation/label audit to verify zero syntax errors, zero undefined citations/references, and zero Overfull `\hbox` warnings.

---

## 4. Workflow B: Flagged-Sentence Fix Mode (GPTZero / Turnitin)

Trigger this surgical workflow whenever the user pastes specific sentences highlighted by GPTZero, Turnitin, or another AI detector.

1. **Strict Scope Lock:** Locate the exact flagged sentences in `sections/*.tex`. Modify ONLY the flagged sentences (plus an immediately adjacent sentence boundary if a split or merge requires re-attaching a clause). Leave all unflagged prose, equations, `\label{}`, `\ref{}`, and `\cite{}` keys untouched.
2. **Diagnose the Detector Signal:** Identify why each flagged sentence looks machine-generated:
   - Predictable lexical choice or vague modifier (low perplexity).
   - Uniform word count matching its neighbors (low burstiness).
   - Participial opener, mechanical transition, or rule-of-three list (syntactic tell).
   - Template summary or meta-commentary framing (discourse embedding).
3. **Pull Concrete Grounding:** Open `notes/literature_matrix.csv` and `notes/literature_matrix.md` for every `\cite{}` key in the flagged sentences and pull specific paper facts (channel model, power/bandwidth constraint, DP parameter, topology rule, or stated limitation).
4. **Restructure Syntax (Never Synonym-Swap):**
   - **Invert or reorder clauses:** Move the concrete constraint, failure mode, or variable to the front of the sentence instead of leading with an abstract framing clause.
   - **Split or merge to break burstiness:** Break a flat 20-word sentence into an 8-word claim plus a 28-word grounded mechanism, or fuse two choppy medium sentences into one tight analytical sentence paired with a short follow-up.
   - **Anchor abstract claims to paper mechanics:** Replace generic phrasing with the exact mechanism retrieved in Step 3.
5. **Audit & Diff:** Run the 5-point Self-Audit (Section 3, Step 3) on the revised lines and present a clean before/after diff showing only the targeted edits and confirming zero dropped `\cite{}` or `\ref{}` keys.

---

## 5. Pre-Diff Self-Audit Checklist

| Check | Pass Criterion |
| :--- | :--- |
| **(a) Banned Words & Vague Praise** | Zero matches from Section 2.1 banned list (including inflections); vague adjectives replaced by concrete wireless/FL mechanics. |
| **(b) Burstiness** | Zero streaks of 3+ consecutive sentences of similar word count; visible mix of 7–12 word and 24–35 word sentences; varied paragraph lengths. |
| **(c) Syntactic Tells** | Zero participial openers (`Leveraging...`, `Addressing...`, `By combining...`, `Recognizing...`, `Utilizing...`); zero rule-of-three chains; no sequential author-listing. |
| **(d) Discourse Structure** | No AI template arc, no meta-commentary (`In this section, we examine...`, `As discussed earlier...`), no generic paragraph-end summary sentence. |
| **(e) LaTeX & Grounding Lock** | 100% of `\cite{}`, `\ref{}`, `\label{}`, equations, and numbers preserved; all claims grounded in `notes/literature_matrix.{csv,md}` and `references.bib`. |

---

## 6. Calibration Examples (Structural Rewrite vs. Synonym Swap)

**Example 1 — Breaking a Participial Opener, Rule-of-Three, and Vague Praise**
- *Avoid (AI Pattern):* "Leveraging over-the-air computation, recent frameworks achieve fast, scalable, and private decentralized aggregation. Moreover, these methods play a vital role in addressing wireless bottlenecks and significantly improving convergence."
- *Target (Restructured IEEE Prose):* "Analog over-the-air aggregation collapses multi-user uploads into a single channel use, while receiver thermal noise masks individual model updates without any extra cryptographic communication rounds \cite{...}. Channel inversion still carries a steep power cost. Deep-fade links either inflate transmit power to meet alignment targets or drop out of the round, which biases the local consensus step under non-IID data."

**Example 2 — Breaking the Default Section Opening & Uniform Rhythm**
- *Avoid (AI Pattern):* "In this section, we examine resource-constrained optimization in decentralized wireless federated learning. Wireless networks have witnessed rapid growth in edge intelligence. However, edge devices face severe energy and bandwidth challenges. To address this, researchers have proposed various efficient optimization paradigms."
- *Target (Restructured IEEE Prose):* "Peer-to-peer model exchange eliminates the central parameter server, yet wireless interference and finite node battery budgets immediately bound how frequently neighboring devices can gossip \cite{...}. Dense graphs mix gradients faster per round. In practice, every added wireless link contends for the same spectrum and drains transmit power on straggling relays, forcing algorithms to co-schedule topology sparsity alongside local iteration counts."
