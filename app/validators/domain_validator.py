"""
Domain & Input Validation Module
=================================
Provides input validation, sanitization, and normalization
for incoming API request data.
"""

import re

from app.core.exceptions import InvalidDomainError, InvalidDifficultyError
from app.schemas.question_schema import (
    DomainEnum,
    DifficultyEnum,
    DOMAIN_LOOKUP,
    DIFFICULTY_LOOKUP,
)


# ── Constants ────────────────────────────────────────────────────

MAX_INPUT_LENGTH = 50

# Pattern to strip HTML/script tags for input sanitization
HTML_TAG_PATTERN = re.compile(r"<[^>]+>")

# Pattern to allow only safe characters (alphanumeric, spaces, dots, hyphens)
SAFE_CHARS_PATTERN = re.compile(r"[^a-zA-Z0-9\s.\-]")


# ── Sanitization ────────────────────────────────────────────────

def sanitize_input(value: str) -> str:
    """
    Sanitize user input by removing potentially dangerous content.
    
    Steps:
        1. Strip leading/trailing whitespace
        2. Remove HTML/script tags
        3. Remove non-safe characters
        4. Truncate to max length
    
    Args:
        value: Raw user input string
    
    Returns:
        Sanitized string safe for processing
    """
    if not value:
        return ""

    # Strip whitespace
    cleaned = value.strip()

    # Remove HTML tags
    cleaned = HTML_TAG_PATTERN.sub("", cleaned)

    # Remove non-safe characters
    cleaned = SAFE_CHARS_PATTERN.sub("", cleaned)

    # Enforce max length
    cleaned = cleaned[:MAX_INPUT_LENGTH]

    return cleaned.strip()


# ── Domain Validation ───────────────────────────────────────────

def validate_domain(domain: str) -> DomainEnum:
    """
    Validate and normalize a domain string to a DomainEnum member.
    
    Performs case-insensitive matching with whitespace trimming.
    
    Args:
        domain: Raw domain string from the request
    
    Returns:
        Matching DomainEnum member
    
    Raises:
        InvalidDomainError: If the domain is not in the supported list
    """
    sanitized = sanitize_input(domain)

    if not sanitized:
        raise InvalidDomainError(domain)

    # Case-insensitive lookup
    normalized = sanitized.lower()
    matched = DOMAIN_LOOKUP.get(normalized)

    if matched is None:
        raise InvalidDomainError(domain)

    return matched


# ── Difficulty Validation ───────────────────────────────────────

def validate_difficulty(difficulty: str) -> DifficultyEnum:
    """
    Validate and normalize a difficulty string to a DifficultyEnum member.
    
    Performs case-insensitive matching with whitespace trimming.
    
    Args:
        difficulty: Raw difficulty string from the request
    
    Returns:
        Matching DifficultyEnum member
    
    Raises:
        InvalidDifficultyError: If the difficulty is not valid
    """
    sanitized = sanitize_input(difficulty)

    if not sanitized:
        raise InvalidDifficultyError(difficulty)

    # Case-insensitive lookup
    normalized = sanitized.lower()
    matched = DIFFICULTY_LOOKUP.get(normalized)

    if matched is None:
        raise InvalidDifficultyError(difficulty)

    return matched


def get_supported_domains() -> list[str]:
    """Return a list of all supported domain names."""
    return [d.value for d in DomainEnum]


def get_supported_difficulties() -> list[str]:
    """Return a list of all supported difficulty levels."""
    return [d.value for d in DifficultyEnum]
