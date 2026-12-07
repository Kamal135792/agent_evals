# Agent-diversity experiment protocol

This protocol is frozen before implementing the multi-agent conditions. Changes
after inspecting held-out results must be recorded in a dated amendment rather
than silently replacing this design.

## Research question

Under the same agent count, workflow, tools, and cumulative token budget, how do
role diversity and model diversity, separately and together, affect coding-task
success, execution cost, and repeated failure patterns relative to a homogeneous
multi-agent system? Does the effect differ between small course tasks and
repository-level SWE-bench Verified tasks?

The current `kamalv_agent` single-agent loop is a reference baseline. The primary
causal comparisons are between the four multi-agent conditions below.

## Motivation and hypotheses

Wei et al.'s survey places role-based collaboration under collective multi-agent
reasoning. MetaGPT motivates the change by assigning specialized software roles,
passing structured artifacts between them, and using executable feedback.

- H1: Specialized implementer and reviewer roles will increase held-out pass rate
  relative to generic roles using the same model.
- H2: Assigning different models to the two agents will reduce repeated failure
  overlap relative to using the same model twice.
- H3: Combining role and model diversity will improve SWE-bench resolved rate by
  at least 10 percentage points over the homogeneous multi-agent condition while
  using no more than 110% of its median total tokens per task.
- The expected benefit is larger on SWE-bench than on the smaller course tasks,
  where ceiling effects are likely.

References:

- Tianxin Wei et al. (2026), *A Survey of Agentic Reasoning for Large Language
  Models: Towards Recursively Self-Improving and Collective Agents*,
  <https://arxiv.org/abs/2601.12538>.
- Sirui Hong et al. (2024), *MetaGPT: Meta Programming for A Multi-Agent
  Collaborative Framework*, <https://arxiv.org/abs/2308.00352>.

## Conditions

Every multi-agent condition uses the same implement, review/test, and revise
workflow. Only role prompts and model assignments change.

| Condition | Role prompts | Model assignment |
| --- | --- | --- |
| Homogeneous | Both agents receive the generic coding-agent role | A/A and B/B |
| Role-diverse | Implementer and reviewer/tester roles | A/A and B/B |
| Model-diverse | Both agents receive the generic coding-agent role | A/B and B/A |
| Combined | Implementer and reviewer/tester roles | A/B and B/A |

Model A is `openai/gpt-5.6-luna`; model B is `openai/gpt-5.6-terra`. Swapping
A/B and B/A controls for which model receives the first and second position.

## Tasks and splits

Course tasks are frozen in `course_cases.csv`: eight development tasks and 21
held-out tasks. SWE-bench tasks are frozen in
`../swebench_verified/cases.csv`: five development tasks and 15 held-out tasks.
The two benchmarks are analyzed separately and are not pooled into one pass rate.

Development tasks may be used to debug orchestration and prompts. Held-out tasks
may be run for the current baseline before implementation, but their outputs must
not be used to tune the multi-agent prompts or workflow.

Before model-backed evaluation, every task must pass with Harbor's oracle agent.
Oracle failures are infrastructure exclusions and must be listed with their logs
before agent results are analyzed.

## Budgets and execution settings

- One current-agent baseline attempt per task before multi-agent implementation.
- Three attempts per course-task condition in the final comparison.
- One attempt per SWE-bench condition initially. A second attempt will be run for
  every SWE-bench condition only if the full first pass fits the available budget;
  the decision applies to all conditions, not selected outcomes.
- One concurrent trial for baseline and final reported runs.
- No automatic retry after an agent or verifier failure.
- Maximum 50,000 cumulative API-reported input plus output tokens per agent run.
- Maximum 4,096 output tokens in one model response.
- Maximum 100 model/tool-loop steps for the current single agent. Multi-agent
  conditions will use the same fixed number of role stages in every condition.
- Cached tokens remain part of input tokens and are not subtracted from usage.

The API reports usage only after a response, so the cumulative limit is enforced
between responses and may exceed 50,000 by the input tokens of the final accepted
response. Actual token usage is always reported and the 110% comparison uses the
observed total.

## Outcomes

Primary outcome: mean exact task success, where Harbor reward `1` means all
verifier tests pass and reward `0` means the task is unresolved.

Secondary outcomes:

- API-reported input, output, cached, and total tokens.
- Wall-clock duration.
- Agent and verifier exception rates.
- Success by benchmark, repository, and course-task category.
- Failure-mode overlap across repeated configurations.

Failures will be labeled from verifier output and trajectories using this frozen
taxonomy: incomplete edit, collateral edit, missed reference, misunderstood
requirement, test/runtime error, Git-state error, budget exhaustion, timeout,
provider error, and environment/verifier error. Infrastructure errors are reported
separately from agent failures.

For configurations with repeated runs, failure overlap is the pairwise Jaccard
similarity between their sets of failed tasks. Task-level bootstrap intervals are
used for pass-rate differences; repeated attempts are clustered by task.

## Decision rule

The primary target is achieved only if the combined condition improves held-out
SWE-bench resolved rate by at least 10 percentage points over homogeneous and its
median total tokens per task are at most 110% of homogeneous. All outcomes are
reported even if this target is missed.
