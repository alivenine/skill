# deeper

Turns a task or prompt into a **deeper, expert-level version, not a bigger one**. Works for code, troubleshooting, research, and everyday or non-technical tasks.

Based on Felix Rieseberg's article [How to be more ambitious: a tutorial for humans with models](https://felixrieseberg.com/how-to-be-more-ambitious-a-tutorial-for-humans-with-models/) and its prompt:

> I want a deeper version of this task, not a bigger one. Before rewriting it: (1) say what a top professional in this field would do here that I'm not asking for; (2) name the rawest material they would start from instead of what has already been digested for me; (3) name the specific methods and tools they would use; (4) say what, other than you or me, would show the result is right. Then rewrite my prompt to ask for exactly that.

## What it adds beyond the prompt
- Interviews you first when the request is vague: 1–3 rounds of 1–4 tap-to-answer questions, so the deeper version goes where you intended
- Works only from what you say in the chat, not from stored memory or profile, so context from one field doesn't leak into another
- Names the real profession, and opens with a diagnosis when the real problem differs from the one asked
- Uses the model's own knowledge, spot-checked against 1–3 sources when a claim is niche or uncertain; marks guesses "(my judgement)" and ends with a one-line Confidence note
- Short enough for a phone: under 300 words for everyday tasks, under 600 for substantial ones
- Rewritten prompt with no role-play, plus a list of what's needed before running
- Ends with a Yes/No question box to run the rewritten prompt

For a version built on peer-reviewed sources, see [deeper-literature](../deeper-literature/).

## Install
- **Claude.ai / Claude app:** zip this folder and upload it under Settings → Capabilities → Skills.
- **Claude Code:** copy this folder to `~/.claude/skills/deeper/`.

Then use `/deeper <your task>` or say "go deeper on this".
