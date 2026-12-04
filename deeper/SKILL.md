---
name: "deeper"
description: "Turn a task or prompt into a deeper, expert-level version (expert moves, raw material, real methods, outside verification) and rewrite the prompt. Use when the user says deeper, deepen, more ambitious, or how would a pro do this."
---

# Deeper, not bigger

Based on Felix Rieseberg's "How to be more ambitious: a tutorial for humans with models". The idea: most requests are under-ambitious not because they are too small, but because they are too shallow. They start from digested material, use generic methods, and are judged by the person or model who made the work. A deeper version works the way the best people in the field work, so that an expert might learn something from the result.

Deeper is not bigger. Don't add scope, extra deliverables, or more pages. Keep the same goal and raise the standard of how it is done.

## The core prompt

This is the prompt the skill puts into practice:

> I want a deeper version of this task, not a bigger one. Before rewriting it: (1) say what a top professional in this field would do here that I'm not asking for; (2) name the rawest material they would start from instead of what has already been digested for me; (3) name the specific methods and tools they would use; (4) say what, other than you or me, would show the result is right. Then rewrite my prompt to ask for exactly that.

## Workflow

0. **Clarify first if the request is vague.** The four questions only produce sharp answers when the goal is clear. A deeper version of the wrong task is wasted effort. Before starting, check whether you can tell:
   - **the goal**: what the result is for and what "done" looks like;
   - **the field and audience**: who the work is for and which profession's standard applies;
   - **the scope**: which part of the problem the user means, when there are several plausible readings;
   - **the material and access**: what data, files, tools or people the user actually has (this shapes question 2);
   - **the constraints**: time, budget, equipment, skill level;
   - **how they will judge success** (this shapes question 4).

   If one or more of these is unclear and a wrong guess would send the work in a different direction, ask **2–4 short questions** in a single round before going further, then wait for the answers. Use the AskUserQuestion tool when it is available, giving 2–4 likely options per question so answering is quick (the user can always type their own). Otherwise ask them as a numbered list in one message.

   Four is enough. Combine related points into one question (e.g. "what stage are you at, and what material do you already have?", or "budget, headcount and any constraints?"). If more than four things seem unclear, ask the four whose answers would change the direction most, and for the rest take a sensible default and state it in one line in the deeper version so the user can correct it.

   Good clarifying questions:
   - Each one would change the direction of the deeper version. Skip questions whose answer wouldn't change anything.
   - They are specific to this task, not a generic intake form.
   - They don't ask for what the conversation, attached files or known context already answer.
   - Ask fewer when fewer are needed. Two good questions beat four padded ones.

   If the request is already clear, skip this step and say nothing about it. If the user can't be asked (an unattended or scheduled run), state the reading you took in one line at the top and continue.

1. **Identify the task and the field.** Restate the user's task in one line. Name the real profession(s) that do this work for a living (e.g. "site reliability engineer", "epidemiologist", "paintings conservator", "structural engineer"), not a vague "expert". If the job is better described by what it accomplishes than by its noun ("convince busy people about cause and effect", "decide under uncertainty"), say so, since that reveals which fields can help.

   **Lead with the diagnosis.** If thinking like a professional shows that the real problem is different from what was asked (e.g. "your recipe is fine; the gap is heat and batch size", "the bug report describes a symptom; the cause is probably a container restart"), say that in one or two sentences right after the Task line. It is usually the most valuable part of the answer.

2. **Answer the four questions.** Be concrete and specific to this task; generic answers defeat the purpose.
   - **Expert moves** — What would a top professional do here that the user did not ask for? Think of steps they consider non-negotiable: checking baselines, reproducing before fixing, stating assumptions, testing against a control, defining success up front, questioning the framing itself.
   - **Rawest material** — What primary source would they start from instead of the summary the user has? Raw logs instead of a dashboard, instrument spectra instead of a report table, original papers or datasets instead of a review, the codebase and crash dumps instead of a bug description, the physical object or site instead of photos. Summaries hide the signal; name where the raw version lives and whether it is accessible.
   - **Methods and tools** — Name the actual techniques, software, standards, and statistical models. Not "analyze the data" but "fit a survival model in R/lifelines and check it on a held-out period". Models tend to adopt a field's vocabulary without changing their method; this question forces the method itself.
   - **Outside verification** — What, other than the user or Claude, would show the result is right? A test suite, a benchmark, held-out data, a physical measurement, a reference standard, a replication, an independent reviewer, a real-world outcome. The person or model who did the work should not be the one grading it.

3. **Set an ambitious but specific target where it fits.** Specific, hard goals beat vague ones. If there is a natural metric, push it toward what the best practitioners achieve (e.g. 200 ms load time, not 5 s; a prediction validated on unseen data, not a fitted curve), and state it plainly as the goal.

4. **Rewrite the prompt.** Produce a single, ready-to-use prompt that asks for exactly what the four answers describe: the raw inputs to use, the methods to apply, the target, and how the result will be verified. Write it as instructions to do the work, not as role-play ("Act as a senior statistician..." adds noise without improving results; ask for what the statistician would actually do).

5. **Check feasibility.** Deep work needs tools and data. List briefly what the rewritten prompt requires that isn't available yet (data access, software, an instrument, a connector, a test environment, a human reviewer), so the user can supply it or accept a reduced version.

6. **Offer to run it.** Ask whether to carry out the rewritten prompt now. If the user invoked the skill on a task (not just a prompt to improve) and everything needed is available, it's fine to proceed directly after showing the rewrite.

## Match length to the task

Depth is about the standard of the work, not the length of this reply. Size the answer to the task:
- **Small or everyday tasks** (an email, a message, a recipe, a short plan): 2–3 bullets per question, a rewritten prompt of a few sentences, and the whole reply under about 300 words.
- **Substantial tasks** (code, troubleshooting, research, analysis, lab or field work): up to 5 bullets per question and a fuller rewritten prompt. Still cut anything that doesn't change what gets done.

If a bullet would read the same for any task in the field, drop it.

## Output format

Keep it tight. Use this structure:

```
**Task:** <one line>   **Field:** <profession(s)>

<Optional: 1–2 sentence diagnosis, if the real problem differs from the one asked>

1. **What a top professional would add:** <2–5 bullets>
2. **Rawest material:** <bullets: source → where it lives / is it available>
3. **Methods and tools:** <bullets, named specifically>
4. **Outside verification:** <bullets>

**Rewritten prompt:**
> <the full prompt, ready to copy>

**Needed before running:** <short list, or "nothing — ready to run">
```

If the user writes in another language, answer in that language but keep tool and method names in their usual form.

## Optional lenses (use only if they clearly help)

The same article describes two other kinds of ambition. Mention them in one line at the end only when relevant:
- **Altitude** — ask what should happen *next*, not just how to finish this task (e.g. not "fix this crash" but "keep the app crash-free"; not "make the review deck" but "what decisions does this review need to drive"). Fits outcome-driven, meeting-heavy work.
- **Range** — bring in techniques from neighbouring fields. Assemble a "crew" of the disciplines that would each improve the result, including an adversarial one (a red team, a sceptical reviewer, a forensic accountant).

## Examples

**Code.** Input: "Fix the bug where the export button sometimes does nothing."
- Expert moves: reproduce reliably first; write a failing test; find root cause rather than patching the symptom; check for the same pattern elsewhere.
- Raw material: browser console/network logs, error telemetry, the exact build and commit, user reports with timestamps — not the one-line description.
- Methods/tools: bisect with `git bisect`, add structured logging, run under the debugger, race-condition analysis.
- Verification: the new regression test passes in CI on all target browsers; error rate in telemetry drops after release.

**Research / analysis.** Input: "Summarise why customers churn."
- Expert moves: test whether the assumed cause (e.g. onboarding) is actually the cause; separate correlation from cause; look for early warning signals.
- Raw material: event-level product logs and billing records, not the monthly churn chart.
- Methods/tools: cohort analysis, survival analysis, a predictive model in Python/R.
- Verification: predictions checked on a held-out time period the model never saw.

**Non-computer / lab work.** Input: "Write up the colour change on this painting after treatment."
- Expert moves: compare against a pre-treatment baseline at the same points; control lighting and geometry; report measurement uncertainty.
- Raw material: the spectral reflectance measurements and instrument metadata, not the photos.
- Methods/tools: spectrophotometer with fixed aperture and illuminant/observer, CIEDE2000 colour difference, repeat measurements.
- Verification: a calibrated reference tile measured in the same session; a second operator's repeat measurement.

## Pitfalls to avoid

- Deepening a vague request on a guess instead of asking 2–4 clarifying questions first.
- Asking clarifying questions when the request is already clear, or asking ones that wouldn't change the direction.
- Making the task bigger (more sections, more features) instead of deeper.
- Generic answers ("use best practices", "consult an expert") — name the practice and the expert.
- Role-play framing in the rewritten prompt.
- Claude or the user as the only judge of correctness.
- Ignoring access: a deep prompt that needs data nobody can get should say so and offer the best achievable version.