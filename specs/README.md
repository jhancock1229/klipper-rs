# Specs

One folder per work item, named `NNN-slug`: the issue number padded to three
digits, then a short slug. Example: `012-export-csv`.

| File | Written by | Holds |
| --- | --- | --- |
| `spec.md` | Spec writer | Problem, who it is for, numbered acceptance criteria, non-goals, open questions |
| `plan.md` | Planner | Design, data contracts, risks, flags |
| `tasks.md` | Planner | Ordered tasks, each tied to criteria and a check |
| `verdict.md` | Evaluator | Pass or fail per scenario, with evidence |
| `review.md` | Reviewer | Findings on the diff, blocking or not |
| `findings.md` | Evaluator | Only after a failed verdict: what the Builder must fix |

The exact sections of each file are set by the role prompts in the factory's
`agents/`. The scenarios a work item is judged against are not in this repo.

The Builder does not edit this folder.
