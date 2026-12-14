# Validation and learning prompts

## 8. Design the smallest informative test

Use the selected concept, baseline, constraints and unresolved assumptions.

> List the assumptions about demand, behavior, feasibility and viability. Choose the one whose failure would most change the decision and whose evidence is weakest. State the hypothesis and the observation that would disprove it. Design the cheapest ethical test that distinguishes the concept from the baseline. Consider paper prototypes, manually delivered services or existing data before a full build.

Provide an experiment the user can run.

- Identify who qualifies, how to reach them, what they will do, and what the comparison group or task does. Explain the limits of the sample.
- Give a concrete artifact such as a neutral task script, mock service interaction or paper screen. Include the steps, time, resources and main confounder.
- Define the outcome, unit, denominator where relevant, time window, guardrail and how to record observations. Supply a blank observation row.
- Set success, failure and inconclusive conditions **before** observing outcomes. Explain the basis of each threshold and mark provisional ones. Name the next decision in each case.

For example, when testing an assistant that extracts tasks from meeting notes, compare time to a *corrected* task list on equivalent notes. Record invented owners separately. Faster drafts could still mean more work later.

**Wait for evidence.** When only the plan exists, mark the test as pending. End with one request for the observations needed to interpret it, or a concrete next action if the user will run it later. A request to continue cannot supply missing results. Offer help preparing the test. Do not invent interviews, contact people, spend money or launch a live experiment on the strength of a plan.

### Interpret results

> Compare actual observations with the predeclared rule and baseline. Show the calculation and missing data. Check for alternative explanations, selection effects, task differences and harm to guardrails. If results arrived without a prior rule, label the analysis exploratory and propose a prospective test.

**Ready for review when** real observations have been interpreted, or the user explicitly requests a planning-only recap. Mark a recap without results as untested. Keep the experiment open.

## 9. Capture lessons and choose the next move

Use the decision record, evidence and test status.

> State what changed, which assumptions are supported, weakened or still open, and how strongly. Separate a failed test design from a failed product hypothesis. Recommend continuing, changing direction, testing again or stopping. Explain what evidence would change the recommendation and the cost of being wrong.

Return a portable review with the decision, observations and limitations, updated case and theory notes, revised pattern cards with their boundaries, one failure lesson and any useful improvement to the research prompts. Distinguish project-specific findings from candidates for reuse elsewhere. Retain dissenting evidence and superseded decisions. Avoid personal identifiers in reusable records.

**Close or loop.** Revisit stage 1 for an invalidated need, 2–5 for weak explanations, 6–7 for a broken mechanism, or 8 for an inconclusive test. Record the next action and checkpoint. If the user wants to stop, leave a concise final project summary.
