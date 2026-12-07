---
name: ask-sine
description: Recommend an Oh My Codex skill for the user's situation or suggest the order in which to use several skills.
---

Recommend the next skill based on the user's situation and desired outcome.

1. Consider the other skills packaged alongside `ask-sine`. Start with the visible `oh-my-codex:` skill descriptions. If you need to fill gaps, look up `../*/SKILL.md` relative to this file and read each skill's `name` and `description`.
2. Usually recommend one skill for the immediate goal. If the user explicitly needs multiple steps and each needs a different skill, recommend the shortest sequence in task order. For example, use `ruthless-critic` to identify an idea's weaknesses, then `decision-architect` to factor those weaknesses into a comparison between two options.
3. If missing information would change your recommendation, ask the single question that best distinguishes the likely goals, then wait for the answer. Consider `thinking-partner` when the user wants to clarify what problem they are trying to solve. If the goal is clear and no Oh My Codex skill fits, say so.
4. Before recommending a skill, read its `../<skill-name>/SKILL.md` to verify what it does. Briefly explain why it fits and give the `$oh-my-codex:<skill-name>` command. For a sequence, explain how to carry forward the previous step's result. Let the user invoke the recommended skills.
