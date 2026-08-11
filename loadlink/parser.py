"""Parsing helpers for the LoadLink work-in-progress prototype."""

from __future__ import annotations

import re
from typing import Any


_FIELD_PATTERNS = {
    "origin": r"^\s*origin\s*:\s*(?P<value>.+?)\s*$",
    "destination": r"^\s*destination\s*:\s*(?P<value>.+?)\s*$",
    "weight": r"^\s*weight\s*:\s*(?P<value>.+?)\s*$",
    "pickup_date": r"^\s*pickup\s*date\s*:\s*(?P<value>.+?)\s*$",
}


def _parse_weight(value: str | None) -> int | None:
    """Extract pounds from a simple weight line such as '18,500 lbs'."""
    if not value:
        return None
    match = re.search(r"([\d,]+)", value)
    return int(match.group(1).replace(",", "")) if match else None


def parse_load_tender(email_text: str) -> dict[str, Any]:
    """Extract a limited set of fields from a sample load-tender email.

    This illustrative parser recognizes labeled lines only. Missing or unfamiliar
    fields are returned as None rather than inferred.
    """
    extracted: dict[str, str | None] = {key: None for key in _FIELD_PATTERNS}
    for line in email_text.splitlines():
        for field, pattern in _FIELD_PATTERNS.items():
            match = re.match(pattern, line, flags=re.IGNORECASE)
            if match:
                extracted[field] = match.group("value").strip()

    return {
        "origin": extracted["origin"],
        "destination": extracted["destination"],
        "weight_lbs": _parse_weight(extracted["weight"]),
        "pickup_date": extracted["pickup_date"],
    }
