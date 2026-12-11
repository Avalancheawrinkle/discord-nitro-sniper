"""Redact Discord Nitro gift codes in text."""

import re


_GIFT_LINK = re.compile(
    r"(?<![A-Za-z0-9.-])(?:discord\.gift/|discord\.com/gifts/)([A-Za-z0-9_-]+)",
    re.IGNORECASE,
)


def redact_gift_links(text: str) -> str:
    """Replace supported Discord gift codes with [REDACTED]."""
    return _GIFT_LINK.sub(lambda match: match.group(0)[:-len(match.group(1))] + "[REDACTED]", text)
