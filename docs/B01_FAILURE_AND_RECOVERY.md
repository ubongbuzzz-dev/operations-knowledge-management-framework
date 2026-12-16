# B01 | Recovering the correct work after a context-selection failure

**Real incident and a synthetic Python example.** In November 2026, a long-running conversation contained ongoing professional-development work, a later discussion about the rules for maintaining continuity, and a handoff to a replacement conversation. I asked to return to the work from **before** the discussion of those rules. The assistant resumed an unrelated task, then narrowed the request to a scheduling handoff. It had the records but interpreted my request incorrectly.

## What the incident changed

I corrected the rules to distinguish three points in the conversation: its actual ending, the earlier project work, and the later discussion about transferring records. I also separated choosing a topic from authorizing a particular action.

A short extract from the actual November 4 corrective record (no private task content reproduced):

> A bare “continue where we left off” must use the user's *immediate conversational referent*, not blindly select the newest line of the historical source.

The rule requires the assistant to identify the point the user actually means, rather than simply selecting the latest entry.

## Decision table in the companion model

| Request type | Model behavior |
|---|---|
| Names a particular point in conversation history | Select that point; review it unless a specific action is authorized. |
| Says **before** a protocol discussion | Select the earlier work checkpoint |
| Refers to both before and after the protocol discussion | Ask for clarification; no action |
| Contains a negative instruction such as “Do not go back before the protocol discussion” | Ask for clarification rather than select the prohibited topic. |
| Says **after** a protocol discussion | Use a known point after the discussion or ask for clarification. |
| Names a scheduler handoff | Select the scheduling handoff for review. |
| Says “continue” without naming a topic | Use the clearly selected current topic or ask which one. |
| Makes a **new** request such as “Update my resume” | Classify as new work, not “resume the old conversation” |

The [Python model](../demos/b01/src/b01_reference_model.py) applies these rules in a defined order so a specific request takes priority over a general continuation request. The [test cases](../demos/b01/fixtures/b01_synthetic_cases.json) include wording from the incident, before/after variations, ambiguous requests and new tasks that could be misread as requests to continue.

## Visual walkthrough

```mermaid
flowchart TD
    R["Current request"] --> N{"Blank or negative instruction?"}
    N -->|Yes| C["Ask for clarification; no action"]
    N -->|No| W{"Explicit new work?"}
    W -->|Yes| T["Route as new work; check requirements and approval"]
    W -->|No| H{"Do the historical references and supplied context identify the work?"}
    H -->|No| C
    H -->|Yes| S["Select the intended topic"]
    S --> A{"Do supplied approval and requested action match the selected topic?"}
    A -->|No| V["Review the selected topic only"]
    A -->|Yes| P["Report permission for that specific action"]
```

This diagram groups the model's decision rules to show the difference between selecting work and authorizing an action. The model reports a decision; it does not perform the action.

| Example request | Context or approval | Result |
|---|---|---|
| “Go back to what we were doing before the protocol discussion” | No matching approval | Earlier professional-development work; review only |
| Same request | Matching topic and action approval supplied | Earlier professional-development work; permission limited to the approved action |
| “Return to APG after UCP” | No known checkpoint after the discussion | Ask for clarification; no action |
| “Update my resume” | New request | Identify new work; check requirements and approval |
| “Do not go back before the protocol discussion.” | Negative instruction, even with matching approval supplied | Ask for clarification; no action |

The first four scenarios appear in the [saved results](../demos/b01/results/synthetic_run.json). The negative instruction is covered by the [regression tests](../demos/b01/tests/test_b01.py).

## Interpreting the output

The output retains stable topic identifiers for automated checks and includes a readable `topic_label` for each recognized topic. For example, `APG_POST_DESIGN_EXECUTION` appears alongside **Earlier professional-development work**. The notes explain whether the result requires review, matches supplied approval, identifies a new request or needs clarification. [See saved example results](../demos/b01/results/synthetic_run.json).

The model checks the authorized topic and action against the selected topic and requested action. Both must match before it reports permission to proceed. Otherwise, it permits review only. It uses supplied authorization records; classifying a new request simply identifies it as new work.

## What the tests establish

The tests compare model decisions with separately specified expected results. They cover the included wording and rules; the operational case studies track the behavior of actual replacement conversations.

Run the demonstration from the repository root:

```bash
python -m unittest discover -s demos/b01/tests -v
python demos/b01/src/b01_reference_model.py demos/b01/fixtures/b01_synthetic_cases.json
```

[Real-record excerpts and source distinctions](EVIDENCE_AND_METHODOLOGY.md) · [Architecture](ARCHITECTURE.md)
