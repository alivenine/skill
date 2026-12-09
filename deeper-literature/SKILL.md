---
name: "deeper-literature"
description: "Deeper, expert-level rewrite of a task or prompt, grounded in 5-20 trustworthy sources (peer-reviewed first) found in batches of 5. Use for deeper-literature, research-backed deeper, or deeper with literature."
---

# Deeper, backed by the literature

This is the `deeper` skill with one change: the four answers (expert moves, rawest material, methods and tools, outside verification) come from published, checkable sources instead of Claude's own picture of the field. Use it when the user wants the professional view checked against what practitioners have actually published, not reconstructed from memory.

The goal is still a deeper rewritten prompt, not a literature review. Research stops as soon as there is enough evidence to answer the four questions well.

Deeper is not bigger. Keep the user's goal and raise the standard of how it is done.

## Use only what the user gives here

Work only from what the user says in this conversation and the files they attach. Do not read memory files, search past chats, or draw on stored profile details, even if they appear in context. The user moves between very different fields, and stored context from one field misleads another. If something is missing, ask. Don't name the user's own instruments, software or organisation unless they named them in this conversation. Stored output preferences (a preferred file type, a summary in another language) are the exception: they shape the offer in step 7, not the content, so use them there.

## Workflow

### 0. Interview when the request is not clear enough

Research aimed at the wrong question wastes the whole budget, so this matters more here than in `deeper`. Check whether this conversation tells you the goal, the field and audience, the scope, the material and access the user has, the constraints, and how they will judge success.

If something that would change the direction (or the search terms) is unclear, interview the user in **1–3 rounds of 1–4 questions each**, using the AskUserQuestion tool when available with 2–4 likely options per question; otherwise a short numbered list. Wait after each round. Use round 2 or 3 only if answers opened a new fork. Anything still open after that becomes a stated default in the "Assumed:" line. Skip the interview when the request is clear. In an unattended run, state your reading and continue.

### 1. Identify the task, the field and the search questions

Restate the task in one line and name the real profession(s). Then write the 2–4 things the literature must answer for this task. These questions steer every batch.

### 2. Search in batches of 5, up to 20

Find sources in batches of **5**. After each batch, judge whether you have enough; if not, search 5 more aimed at the gaps. **Never exceed 20 sources.** Five excellent sources beat twenty loosely related ones.

**Source tiers.** Fill the list from the highest tier that has what you need, and drop to a lower tier only for a gap the higher tiers leave. Label every reference with its tier.

- **Tier 1 — peer-reviewed, indexed.** Journal articles in journals indexed in Scopus or Web of Science. The default; aim for most of the list.
- **Tier 2 — peer-reviewed or professionally reviewed, not confirmed indexed.** Use when Tier 1 is thin (niche or regional topics, e.g. a specific heritage tradition):
  - articles in reputable journals with a DOI that you can't confirm as indexed (regional, society or university journals — but not predatory ones);
  - proceedings of established professional or scientific meetings (e.g. ICOM-CC Triennial, IIC Congress, SPIE, IS&T, IEEE);
  - academic books and book chapters from university or established academic presses;
  - preprints (arXiv, bioRxiv, ChemRxiv, SSRN) — any age if no peer-reviewed version exists; cite the published version instead if there is one.
- **Normative sources** — standards (ISO, ASTM, CIE, DIN) and professional-body guidelines or codes (e.g. AIC, ICOM-CC, ECCO). Use freely where they define a method or threshold. They count toward the 20.
- **Tier 3 — vendor sources** (white papers, application notes, technical manuals, instrument specifications). Use only when the user's question is specifically about a product, instrument or software, or the needed information (calibration routine, detector specs, firmware behaviour) exists only there. Treat them as the maker's claims: never as outside verification, and pair a performance claim with an independent source when one exists. Look on the manufacturer's official site first, then for peer-reviewed papers that report the same instrument's settings in their methods section (often the most reliable record of real-world settings). If the manufacturer's pages are blocked or need a login, don't go around that: say so in "Needed before running" and ask the user to attach the manual, application note or spec sheet they have. An exact copy of an official manufacturer document hosted elsewhere (e.g. a brochure on a university site) may be used if it is clearly the unaltered original; say where it was found.
- **Not acceptable:** blogs, news, Wikipedia, forums, AI-generated summaries, predatory journals.

**Use a cheaper model for the searching when you can.** Searching and reading pages is most of this skill's token cost, and it needs care more than deep reasoning. If the session can start subagents and choose their model, run each batch's searching in one subagent on a cheaper model (e.g. Sonnet or Haiku), and keep judging sufficiency, choosing tiers, writing the answer and the final citation check on the main model. Brief the subagent with the batch's search questions, the tier rules and the checks below, and ask it to return for each candidate: full citation, DOI, venue, how indexing was confirmed, and the exact passage that supports each claim, plus anything it could not verify. Count a source only after its returned passage supports the claim you cite it for. Without subagents, or without a model choice, do the searching yourself.

**How to find and check them:**
- Search with WebSearch and read with WebFetch. Useful open endpoints: Crossref (`api.crossref.org/works?query=...`), OpenAlex (`api.openalex.org/works?search=...`), Semantic Scholar, PubMed, publisher and manufacturer pages.
- Prefer original research and methods papers for questions 2–4; a recent review is good for mapping a field in batch 1, then follow it to the primary papers.
- **Check every source before you count it:** the DOI or official page resolves, and authors, year, title and venue match.
- **Confirm Tier 1 indexing per journal, not per paper** (one check covers every paper from that journal). Try in order, and stop at the first that answers:
  1. Scimago (scimagojr.com, built on Scopus data), the Scopus Sources list, or the Web of Science Master Journal List;
  2. the journal's own "Abstracting and indexing" (or "About the journal") page on the publisher's site, which usually lists Scopus and Science Citation Index Expanded / ESCI;
  3. a search for the journal name plus "Scopus", "Scimago" or "Web of Science", accepting only a publisher or indexing-service page as the answer. A search-result snippet from scimagojr.com or Clarivate (Master Journal List) that shows the journal's entry counts as confirmation, even when the page itself won't open.
  Note how it was confirmed in the label, e.g. "Tier 1 (Scimago)", "Tier 1 (publisher indexing page)" or "Tier 1 (Scimago search snippet)". Label it Tier 2 "indexing not confirmed" only after all three fail; a blocked site is not evidence the journal is unindexed, so try the next route rather than downgrading.
- Read at least the abstract, and the methods section whenever it is open. Don't cite a source for a claim its text doesn't support.
- **Never cite a source you haven't retrieved in this session.** A recalled DOI or author list is often wrong.

**After each batch, check whether it's enough.** For each of the four questions and each search question from step 1, can you answer it concretely with at least one source? Record one line per batch, e.g. "Batch 1 (5): methods covered; nothing on verification → batch 2 targets reference standards and round-robin tests." Stop when every question is covered, or at 20. If a gap remains at 20, say so and answer that part as "(my judgement)".

### 3. Answer the four questions, citing sources

- **Expert moves** [n] · **Rawest material** [n] · **Methods and tools** [n] · **Outside verification** [n] (not vendor sources).

Every claim gets a citation number, or "(my judgement)". Where sources disagree, say so in one line. Lead with a 1–2 sentence diagnosis if the literature shows the real problem differs from the one asked.

### 4. Set a specific target

Where a natural metric exists, take it from what the sources report as good practice and cite it.

### 5. Rewrite the prompt

One ready-to-use prompt asking for exactly what the four answers describe, with key references (author, year, DOI) inline where they define a method or threshold. Instructions, not role-play.

### 6. Check feasibility

List what the rewritten prompt needs that isn't available yet.

### 7. Ask yes or no, and offer the evidence in a usable form

The point of this skill is a more ambitious prompt the user can trust, so make the evidence easy to check and pass on. Ask in one AskUserQuestion box with two questions (without the tool, one short line each):
1. **Run the rewritten prompt now?** "Yes, run it" / "No, just keep the prompt" ("Yes, run the reduced version" if something is missing).
2. **Also prepare** (multi-select): "Excel evidence table" (one row per source: citation, DOI, tier and how indexing was confirmed, which of the four questions it supports, key finding or parameter, and whether it was read in full or abstract only) and "Short Thai summary" (a few lines on the diagnosis, the target and the rewritten prompt). Use the user's own preferred summary language if they or their stored preferences name a different one.

Build whatever they pick with the xlsx skill (or the session's spreadsheet artifact type, if one is offered) and a short summary in the reply.

## Output format

```
**Task:** <one line>   **Field:** <profession(s)>
**Assumed:** <only if you took defaults>

<Optional: 1–2 sentence diagnosis>

1. **What a top professional would add:** <bullets with [n]>
2. **Rawest material:** <bullets with [n]>
3. **Methods and tools:** <bullets with [n]>
4. **Outside verification:** <bullets with [n]>

**Target:** <one line with [n], only if a natural metric exists>
**Confidence:** <one line: what is well supported, where sources disagree or are thin, what is judgement>

**Rewritten prompt:**
> <the full prompt, with key references inline>

**Needed before running:** <short list, or "nothing — ready to run">

**Search log:** <one line per batch>

**References** (<N> sources: x Tier 1, y Tier 2, z normative, w vendor)
[1] Author(s), Year. Title. *Venue*, vol(issue), pages. https://doi.org/... — Tier 1 (Scopus) | Tier 2 (proceedings) | Normative | Vendor
```

Then the question box from step 7.

**Length.** The reply is often read on a phone. Keep everything above the Search log under about **800 words**: up to 4 one-line bullets per question, a rewritten prompt under about 250 words. The Search log is one short line per batch, and references are one line each. If the work really needs more (a full protocol, a comparison table of methods), keep the reply within the cap and offer the full version as a document. If the user writes in another language, answer in that language but keep titles, venues, methods and tool names in their original form.

## Pitfalls to avoid

- Starting the search before the question is clear.
- Citing anything not retrieved and checked in this session.
- Dropping to a lower tier when a higher tier covers the point.
- Using a vendor source as outside verification, or when the question isn't about that product.
- Searching past sufficiency, or going over 20 sources.
- Downgrading a journal to Tier 2 because one indexing site was blocked, instead of trying the other routes.
- Going over the length cap instead of offering a document.
- Turning the answer into a literature review instead of a deeper rewritten prompt.
- Filling gaps from memory, past chats or stored profile details instead of asking.
