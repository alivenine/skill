# deeper

Turns a task or prompt into a **deeper, expert-level version, not a bigger one**. Works for code, troubleshooting, research, and everyday or non-technical tasks.

Based on Felix Rieseberg's article [How to be more ambitious: a tutorial for humans with models](https://felixrieseberg.com/how-to-be-more-ambitious-a-tutorial-for-humans-with-models/) and its prompt:

> I want a deeper version of this task, not a bigger one. Before rewriting it: (1) say what a top professional in this field would do here that I'm not asking for; (2) name the rawest material they would start from instead of what has already been digested for me; (3) name the specific methods and tools they would use; (4) say what, other than you or me, would show the result is right. Then rewrite my prompt to ask for exactly that.

## What it adds beyond the prompt
- Asks 2–6 clarifying questions first when the request is vague, so the deeper version goes where you intended
- Names the real profession, and opens with a diagnosis when the real problem differs from the one asked
- Matches length to the task: short for an email or recipe, full for code or research
- Rewritten prompt with no role-play, plus a list of what's needed before running
- Offers to run the rewritten prompt

## Install
- **Claude.ai / Claude app:** zip this folder and upload it under Settings → Capabilities → Skills.
- **Claude Code:** copy this folder to `~/.claude/skills/deeper/`.

Then use `/deeper <your task>` or say "go deeper on this".
