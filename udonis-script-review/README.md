# Udonis creative mentor (skill)

A Claude / ChatGPT skill for producers who write and make short-form direct response video ads with AI video. It reviews scripts, writes hooks and rewrites, and walks a job from script to finished ad on a gated path where nothing is generated without a cost shown and a yes:

script → plan and budget → character and location assets → prompts → one paid take at a time → review and fix → keeper → edit, text, music and sound in Krea Motion → export.

It builds on the structure and the cost-and-permission rules of this repository (seedance-cinematic-ads, CC BY 4.0), and adds:

- A rule handbook (`references/`, about 140 rules) on concepts, hooks, scripts, production, editing, testing, AI video prompting (Seedance 2.5, HappyWan) and motion design.
- A hook library and a visual-format library built from creator reels and talks, each with its source.
- Prompt templates, a cost card, a review sheet, a fix table and a take log.
- Krea and ElevenLabs connector routines (preflight quotes, uploads, music and sound effects, exports).
- Two checkers (`scripts/check_review.py`, `scripts/check_prompt.py`) for the reply format.

## Use

Load `SKILL.md` as the skill (Claude) or as the plugin instructions (ChatGPT), with `references/` and `scripts/` next to it. Write your own client and compliance rules into `references/07-verticals.md` (rule V7); the skill treats them as binding.

## Sources

Every rule names its source inline. Main ones: this repository; Dan Kieft's Seedance 2.5 and HappyWan videos; Krea's and Alibaba's model guides; creator reels listed in `references/12-sources.md`; [iart-ai/motion-design-skills](https://github.com/iart-ai/motion-design-skills) (MIT). Rules marked "our own" come from our tests.
