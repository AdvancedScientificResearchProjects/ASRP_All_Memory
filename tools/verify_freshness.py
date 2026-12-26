# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""Offline ADR-0010 review dates, evaluated at an explicit snapshot date."""
import re
from datetime import date, timedelta


def iso_day(value):
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(value)):
        return None
    try:
        return date.fromisoformat(str(value))
    except ValueError:
        return None


def verified_at(fact):
    return iso_day(fact.get("last_verified_at", fact.get("checked")))


REVIEW_DAYS = {"status": 180, "publication": 365, "historical": None}
STATUS_KEY = re.compile(r"(?:^|[-.])(?:status|stage|milestone|phase|progress|readiness)(?:$|[-.])")


def review_metadata(fact, entity, as_of):
    """Return JSON-ready fields. Undated and unclassified records are unverifiable."""
    verified = verified_at(fact)
    policy = fact.get("review_policy")
    if policy is None:
        if entity.get("kind") in {"event", "era"}:
            policy = "historical"
        elif STATUS_KEY.search(fact["id"].partition(".")[2]) or (
            entity.get("kind") in {"project", "patent-application"} and
            re.search(r"\b((?:is|remains|(?:has )?entered|(?:has )?reached|(?:has )?moved (?:into|to)) (?:currently )?(?:in |at )?(?:the )?(?:pilot|prototype|development|testing|concept|planning|production|preparation)|(?:current|pilot|prototype|testing|development|production|trial|initial|final) (?:status|stage|phase)|at (?:the )?\w+ stage|pending|withdrawn|granted)\b",
                      str(fact.get("claim", "")), re.I)
        ):
            policy = "status"
        elif entity.get("kind") == "work" and (entity.get("ids") or {}).get("doi"):
            policy = "publication"
    due = None
    status = "unverifiable"
    if verified and verified <= as_of and policy in REVIEW_DAYS:
        days = REVIEW_DAYS[policy]
        due = verified + timedelta(days=days) if days else None
        status = "overdue" if due and due < as_of else "due" if due == as_of else "current"
    return {"last_verified_at": verified.isoformat() if verified else None,
            "next_review_at": due.isoformat() if due else None, "review_status": status}
