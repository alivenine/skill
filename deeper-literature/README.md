# deeper-literature

The [deeper](../deeper/) skill, backed by the literature. It turns a task or prompt into a deeper, expert-level version, but the four answers (expert moves, rawest material, methods and tools, outside verification) come from published, checked sources instead of the model's own picture of the field.

## How it works
- Interviews you first when the request is vague: 1–3 rounds of 1–4 tap-to-answer questions
- Works only from what you say in the chat; stored preferences are used only for the final output offer
- Searches in batches of 5 sources and stops as soon as the four questions are covered (maximum 20)
- Hands the searching to a cheaper model (e.g. Sonnet or Haiku) in a subagent when the session allows it, keeping judgement and the final citation check on the main model
- Source tiers, each reference labelled:
  - **Tier 1:** peer-reviewed journals indexed in Scopus or Web of Science (indexing checked per journal via Scimago, the publisher's indexing page, or a Scimago/Clarivate search result)
  - **Tier 2:** for gaps only, e.g. non-indexed reputable journals, established conference proceedings, academic books, preprints
  - **Normative:** standards (ISO, ASTM, CIE) and professional guidelines
  - **Vendor:** white papers and manuals, only for product-specific questions and never as verification
- Never cites anything it hasn't retrieved and checked in the session; unsupported points are marked "(my judgement)"
- Output: Task, Assumed, diagnosis, the four answers with citations, Target, Confidence, rewritten prompt, Needed before running, search log and references
- Ends with one question box: run the rewritten prompt now (Yes/No), and optionally prepare an **Excel evidence table** and a **short Thai summary**

Expect a few minutes per run and noticeably more tokens than `deeper`.

## Install
- **Claude.ai / Claude app:** zip this folder and upload it under Settings → Capabilities → Skills.
- **Claude Code:** copy this folder to `~/.claude/skills/deeper-literature/`.

Then use `/deeper-literature <your task>` or say "deeper with literature".
