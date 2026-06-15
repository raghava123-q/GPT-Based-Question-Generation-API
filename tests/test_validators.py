"""
Validator Unit Tests
=====================
Tests for domain_validator.py: sanitization, domain validation,
difficulty validation, and edge cases.
"""

import pytest
from app.validators.domain_validator import (
    sanitize_input,
    validate_domain,
    validate_difficulty,
    get_supported_domains,
    get_supported_difficulties,
)
from app.schemas.question_schema import DomainEnum, DifficultyEnum
from app.core.exceptions import InvalidDomainError, InvalidDifficultyError


# ══════════════════════════════════════════════════════════════════
# Input Sanitization Tests
# ══════════════════════════════════════════════════════════════════

class TestSanitizeInput:
    """Tests for the sanitize_input function."""

    def test_strips_whitespace(self):
        assert sanitize_input("  Java  ") == "Java"

    def test_removes_html_tags(self):
        assert sanitize_input("<script>alert('xss')</script>Java") == "alertxssJava"

    def test_removes_special_characters(self):
        assert sanitize_input("Java$%^&") == "Java"

    def test_preserves_dots_and_hyphens(self):
        assert sanitize_input("Node.js") == "Node.js"

    def test_truncates_long_input(self):
        long_input = "A" * 100
        result = sanitize_input(long_input)
        assert len(result) <= 50

    def test_empty_string(self):
        assert sanitize_input("") == ""

    def test_none_like_empty(self):
        assert sanitize_input("   ") == ""

    def test_preserves_spaces_in_domain(self):
        assert sanitize_input("System Design") == "System Design"

    def test_mixed_dangerous_content(self):
        result = sanitize_input("<b>Machine</b> Learning!@#")
        assert "Machine" in result
        assert "Learning" in result
        assert "<b>" not in result


# ══════════════════════════════════════════════════════════════════
# Domain Validation Tests
# ══════════════════════════════════════════════════════════════════

class TestValidateDomain:
    """Tests for the validate_domain function."""

    def test_valid_domain_exact_case(self):
        assert validate_domain("Java") == DomainEnum.JAVA

    def test_valid_domain_lowercase(self):
        assert validate_domain("java") == DomainEnum.JAVA

    def test_valid_domain_uppercase(self):
        assert validate_domain("PYTHON") == DomainEnum.PYTHON

    def test_valid_domain_mixed_case(self):
        assert validate_domain("jAvAsCrIpT") == DomainEnum.JAVASCRIPT

    def test_valid_domain_with_whitespace(self):
        assert validate_domain("  Java  ") == DomainEnum.JAVA

    def test_valid_domain_node_js(self):
        assert validate_domain("Node.js") == DomainEnum.NODEJS

    def test_valid_domain_spring_boot(self):
        assert validate_domain("Spring Boot") == DomainEnum.SPRING_BOOT

    def test_valid_domain_machine_learning(self):
        assert validate_domain("Machine Learning") == DomainEnum.MACHINE_LEARNING

    def test_valid_domain_system_design(self):
        assert validate_domain("System Design") == DomainEnum.SYSTEM_DESIGN

    def test_valid_domain_data_structures(self):
        assert validate_domain("Data Structures") == DomainEnum.DATA_STRUCTURES

    def test_all_16_domains_valid(self):
        """Ensure all 16 supported domains validate correctly."""
        for domain in DomainEnum:
            result = validate_domain(domain.value)
            assert result == domain

    def test_unsupported_domain_raises(self):
        with pytest.raises(InvalidDomainError):
            validate_domain("Rust")

    def test_empty_string_raises(self):
        with pytest.raises(InvalidDomainError):
            validate_domain("")

    def test_whitespace_only_raises(self):
        with pytest.raises(InvalidDomainError):
            validate_domain("   ")

    def test_html_injection_raises(self):
        with pytest.raises(InvalidDomainError):
            validate_domain("<script>alert('xss')</script>")


# ══════════════════════════════════════════════════════════════════
# Difficulty Validation Tests
# ══════════════════════════════════════════════════════════════════

class TestValidateDifficulty:
    """Tests for the validate_difficulty function."""

    def test_valid_easy(self):
        assert validate_difficulty("Easy") == DifficultyEnum.EASY

    def test_valid_medium(self):
        assert validate_difficulty("Medium") == DifficultyEnum.MEDIUM

    def test_valid_hard(self):
        assert validate_difficulty("Hard") == DifficultyEnum.HARD

    def test_case_insensitive(self):
        assert validate_difficulty("easy") == DifficultyEnum.EASY
        assert validate_difficulty("MEDIUM") == DifficultyEnum.MEDIUM
        assert validate_difficulty("hArD") == DifficultyEnum.HARD

    def test_with_whitespace(self):
        assert validate_difficulty("  Medium  ") == DifficultyEnum.MEDIUM

    def test_invalid_difficulty_raises(self):
        with pytest.raises(InvalidDifficultyError):
            validate_difficulty("Expert")

    def test_empty_difficulty_raises(self):
        with pytest.raises(InvalidDifficultyError):
            validate_difficulty("")

    def test_numeric_difficulty_raises(self):
        with pytest.raises(InvalidDifficultyError):
            validate_difficulty("123")


# ══════════════════════════════════════════════════════════════════
# Helper Function Tests
# ══════════════════════════════════════════════════════════════════

class TestHelpers:
    """Tests for helper/utility functions."""

    def test_get_supported_domains_returns_16(self):
        domains = get_supported_domains()
        assert len(domains) == 16
        assert "Java" in domains
        assert "Python" in domains
        assert "System Design" in domains

    def test_get_supported_difficulties_returns_3(self):
        difficulties = get_supported_difficulties()
        assert len(difficulties) == 3
        assert "Easy" in difficulties
        assert "Medium" in difficulties
        assert "Hard" in difficulties
