# Writing effective product specifications

A product specification, also called a product requirements document (PRD), records the user outcome, the behavior proposed for a release, and how the team will judge the result. Write for the reviewer, designer, implementer, or tester who has to act without the original conversation.

The [product specification references](../references/product-specification-references.md) cover the company practices and examples behind this guide.

## Choose the level of detail

| Decision the reader needs to make | What to write |
| --- | --- |
| Is this problem worth solving? | A short brief with the affected users, current experience, evidence, expected benefit, and the next step to validate the riskiest assumption. |
| What should this release do? | A delivery spec with scope, expected behavior, acceptance criteria, and a plan to measure the outcome. Add rollout detail when release risk warrants it. |
| What changes in a well-understood flow? | Update the existing spec or write a short change note with the trigger, expected behavior, and a regression case. |

Start with the user's request, the existing spec, and the relevant implementation and tests. Record the current behavior with links, then state the proposed change. Mark the document's status and decision owner when known. Use the product spec for user and caller behavior, the design doc for implementation choices, and the execution plan for work that will be tracked in stages. [Repository architecture](../architecture.md) · [Design documents](../design-docs/index.md) · [Execution plans](../exec-plans/index.md)

## Write the spec

### 1. Make the problem and outcome concrete

Name the user or caller, the situation that triggers the need, what they do today, and what that costs them. Cite the evidence and its limits. Code and tests establish current behavior. Research, support cases, or usage data can establish who encounters it and how often. Label inferred demand, frequency, and impact as hypotheses. State what would change for the user if the work succeeds and why the team should act now.

For a substantial bet, write the launch benefit in language a customer would understand. Ask what they would try first, who would still be underserved, and which assumption would change the decision if it failed. Give that assumption a validation method, such as a prototype task, customer interview, usage analysis, or feasibility spike.

### 2. Set the release boundary

Describe the smallest release that lets the target user complete the job end to end. Name the included users, surfaces, and workflows, along with deliberate deferrals. Record constraints that actually shape this release, such as a delivery window, a dependency, or compatibility with an existing interface. When there is a material choice, record the options considered, why the team chose this one, and what would reopen the decision.

Write consequential unresolved items as questions. For each, state what it blocks, who can resolve it, and what evidence or decision is due. Mark unknown owners or dates as open. A reviewer should be able to tell which behavior is agreed, which is proposed, and which still needs a decision.

### 3. Specify behavior that someone can verify

Describe the main journey from trigger to result. For each meaningful branch, give the starting state, the action or event, and the observable result. Include what the user can do next and what happens to stored data or side effects where that matters. Check applicable cases such as empty and loading states, invalid inputs, denied access, timeouts, retries, duplicate actions, and existing data or clients. Give defaults and precedence where rules overlap. Link flows or mockups at the relevant step and spell out the rules a picture leaves open.

Use acceptance scenarios or a small table with condition, action, and expected result. Add requirement IDs when tests, designs, or issues need stable references. Turn quality attributes into checks with units, conditions, and a verification method. For example, state the eligible flow and test environment for a latency threshold, or the task and input method for an accessibility check. For generated output, pair deterministic checks such as schema or required fields with a rubric, representative evaluation cases, and a pass threshold for qualities that need judgment.

### 4. Define success and the release decision

Pick a primary measure tied to the user outcome. Record the eligible population, calculation, data source, baseline, target, and evaluation window. Say who will review the result and what evidence will justify expanding, iterating, or stopping. If a baseline or instrumentation is missing, record how it will be established. A prototype or a small pilot can answer a focused question when production data is scarce. Record the conclusion that the method can support.

Name the regressions that would outweigh the benefit and how to detect them. For a staged release, record the initial cohort, what must hold before expansion, who can pause the rollout, and what recovery means for users or data already affected. The acceptance checks verify that the behavior works. The outcome and guardrail measures tell the team whether to keep or expand it.

Update the spec when a decision changes a requirement or release boundary. After release, link verification and outcome results and record the follow-up decision so later changes have a documented starting point.

## Copyable template

Keep the sections that support the decision at hand. Replace placeholders with evidence or an explicit open question.

```markdown
# [User outcome or change]

- **Status** [Draft / in review / agreed / shipped]
- **Decision owner** [person or role]
- **Decision requested** [choice, release approval, or learning goal]

## User problem and evidence
[Affected user, trigger, current behavior or workaround, impact, sources, and why now]

## Desired outcome and success measures
[User outcome, metric and cohort, calculation, source, baseline, target, window, guardrails and reviewer]

## Scope and rationale
[First release, deferrals, constraints, and why this option]

## Behavior and acceptance
| Condition | Action or event | Expected result |
| --- | --- | --- |
| [Starting state] | [Trigger] | [Observable result and relevant side effects] |

## Rollout and follow-up
[Initial audience, criteria to expand or pause, recovery, and who reviews results]

## Open decisions and references
[Question, impact, owner, and resolution step. Link evidence, design, and implementation.]
```

## Worked example for Learn-it

This hypothetical excerpt assumes a future learner-facing interface. It borrows the topic and proficiency concepts from the Lesson Engine design draft. [Draft requirements](../design-docs/lesson-engine.md#lesson-plan-requirements) · [Current implementation](../architecture.md#lesson-engine)

**Recover from a lesson-plan timeout.** A learner whose plan request times out should be able to finish using the topic and target proficiency level they already entered. The first release would offer one manual retry within the active session. Recovery after leaving the session is deferred. Validate the need with observed timeout frequency and a short usability test of the recovery flow.

| Condition | Action or event | Expected result |
| --- | --- | --- |
| A submitted request reaches the timeout | The learner chooses **Retry** | One new attempt starts with the original topic and proficiency level. The retry control is disabled while that attempt is pending. |
| The retry is pending | A late result arrives from the original attempt | The product discards the late result. The learner continues waiting for the retry. |
| The retry is pending | The retry succeeds | One plan is displayed for the original submission. |
| The retry is pending | The retry times out | The learner sees a failure message and can start a new request with the previous inputs prefilled. |

**Pilot decision.** Use timeout and plan-display events keyed by submission to measure the share of eligible timed-out submissions that reach a displayed plan within five minutes of the first timeout. Establish the baseline with the original flow once it is available. An illustrative decision rule is to expand after two weeks if the rate improves by at least 15 percentage points, the pilot reaches its agreed minimum sample, and there are zero confirmed duplicate displays. Pause on any confirmed duplicate display. Agree on the cohort, minimum sample, target, and pilot owner before launch.

## Review before handoff

- Can a teammate identify the user, the evidence of the problem, and the decision this document asks them to make?
- Can they tell what the first release allows the user to complete and which workflows are deferred?
- Could two people independently derive the same expected results for normal use, failure and recovery, and existing clients or data where relevant?
- Do the checks cover the quality risks that would invalidate this release, including accessibility where users interact with it?
- Can the owner measure the intended outcome and explain when to expand, iterate, or pause?
- Are material assumptions and unresolved decisions visible with a source or a resolution step? Do linked designs, code, or tests support the claims made about them?
