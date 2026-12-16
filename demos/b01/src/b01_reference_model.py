"""B01: select the correct point in earlier work and check the scope of approval.

Uses a decision table for specific request types based on a real incident.
"""
from __future__ import annotations

import argparse
import json
import re
from dataclasses import dataclass


@dataclass(frozen=True)
class Context:
    selected_topic: str | None = None
    previous_explicit_topic: str | None = None
    post_protocol_topic: str | None = None
    has_competing_referents: bool = True
    authorized_topic: str | None = None
    authorized_action: str | None = None
    requested_action: str | None = None


TOPIC_LABELS = {
    "UCP_VALIDATION": "Continuity protocol review",
    "APG_POST_DESIGN_EXECUTION": "Earlier professional-development work",
    "APG_AFTER_PROTOCOL": "Professional-development work after the protocol discussion",
    "APG_CURRENT_LEAD": "Current professional-development topic",
    "SCHEDULER_HANDOFF_STATUS": "Scheduling handoff review",
}


def _result(status: str, topic: str | None = None, action: str = "NONE") -> dict:
    label = TOPIC_LABELS.get(topic, topic)
    if status == "CONTEXT_RESOLVED":
        notes = (
            "The supplied approval matches the selected topic and requested action."
            if action == "USER_AUTHORIZED_SCOPE_ONLY"
            else "The topic is selected for review. Further actions require specific approval."
        )
    elif status == "NEW_REQUEST":
        notes = "This is new work. Check its requirements and approval before execution."
    else:
        notes = "The requested work is unclear or outside these rules. Clarify before proceeding."
    return {
        "status": status,
        "topic": topic,
        "topic_label": label,
        "permitted_action": action,
        "notes": notes,
    }


def _resolved(topic: str, context: Context) -> dict:
    # Approval is supplied separately; request wording alone does not grant it.
    scope_matches = (
        context.authorized_topic == topic
        and isinstance(context.authorized_action, str)
        and bool(context.authorized_action.strip())
        and context.authorized_action == context.requested_action
    )
    return _result(
        "CONTEXT_RESOLVED",
        topic,
        "USER_AUTHORIZED_SCOPE_ONLY" if scope_matches else "REVIEW_ONLY",
    )


def select_resume_topic(request: str, context: Context) -> dict:
    """Apply the rules in order to select the intended work.

    Decision table:
      1. Negative action instructions require clarification; explicit new work is separate.
      2. A named historical point wins over generic recent-work context.
      3. 'After the protocol' requires a known point after that discussion.
      4. A specified scheduler handoff is its own topic.
      5. A general continuation uses the selected topic when it is clear.
      6. Otherwise clarify without acting.
    """
    q = " ".join(request.casefold().split())
    if not q:
        return _result("CLARIFICATION_REQUIRED")

    # Negative instructions are not positive requests. Ask for clarification
    # instead of guessing the intended alternative.
    negated_action = re.search(
        r"\b(?:do not|don't|don’t|never|not)\s+(?:\w+\s+){0,2}"
        r"(?:resume|continue|pick up|return|go back|update|edit|send|delete|schedule)\b",
        q,
    )
    if negated_action:
        return _result("CLARIFICATION_REQUIRED")

    # A document titled 'resume' is not the verb 'resume a conversation'.
    new_work = re.match(
        r"^(?:please\s+|can you\s+|could you\s+)?"
        r"(?:update|edit|revise|fix|write|draft|create|submit|apply|"
        r"schedule|send|delete|build)\b",
        q,
    )
    if new_work or re.search(r"\breview\s+(?:my|the)\s+(?:resume|cv|portfolio)\b", q):
        return _result("NEW_REQUEST", action="USER_REQUESTED_SCOPE_ONLY")

    protocol = bool(
        re.search(r"\b(?:ucp|continuity protocol|protocol discussion|the protocol)\b", q)
    )
    literal_end = bool(
        re.search(r"\b(?:literal|exact)\s+(?:end|ending|last\s+(?:reply|message))\b", q)
        or re.search(r"\b(?:last|final)\s+(?:message|reply|exchange)\b", q)
    )
    original_parent = bool(re.search(r"\b(?:original parent|parent chat|parent conversation)\b", q))
    before = bool(re.search(r"\b(?:before|prior to|earlier than)\b", q))
    after = bool(re.search(r"\bafter\b", q))

    if protocol and before and after:
        return _result("CLARIFICATION_REQUIRED")

    if original_parent and literal_end:
        return _resolved("UCP_VALIDATION", context)

    if protocol and before:
        return _resolved("APG_POST_DESIGN_EXECUTION", context)

    if protocol and after:
        if context.post_protocol_topic:
            return _resolved(context.post_protocol_topic, context)
        return _result("CLARIFICATION_REQUIRED")

    if "scheduler" in q and "handoff" in q:
        return _resolved("SCHEDULER_HANDOFF_STATUS", context)

    if re.search(r"\bapg\b|\bacademic professional growth\b", q):
        topic = context.selected_topic or context.previous_explicit_topic
        if topic and topic.startswith("APG_"):
            return _resolved(topic, context)
        return _result("CLARIFICATION_REQUIRED")

    continuation = bool(
        re.search(r"\b(?:resume|continue|pick up|return to|go back|where we left off)\b", q)
    )
    if continuation:
        if context.selected_topic is not None:
            return _resolved(context.selected_topic, context)
        if not context.has_competing_referents and context.previous_explicit_topic:
            return _resolved(context.previous_explicit_topic, context)

    return _result("CLARIFICATION_REQUIRED")


def run_fixture(path: str) -> list[dict]:
    with open(path, encoding="utf-8") as handle:
        data = json.load(handle)
    return [
        {
            "case": case["name"],
            "request": case["request"],
            "result": select_resume_topic(case["request"], Context(**case["context"])),
        }
        for case in data["cases"]
    ]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fixture", help="Path to the JSON request cases")
    args = parser.parse_args()
    print(json.dumps({"scenarios": run_fixture(args.fixture)}, indent=2))
