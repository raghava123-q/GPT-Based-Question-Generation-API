"""
Prompt Builder Unit Tests
==========================
Tests for question_prompt_builder.py: prompt construction,
domain context, difficulty instructions, and system prompt.
"""

import pytest
from app.prompts.question_prompt_builder import (
    QuestionPromptBuilder,
    SYSTEM_PROMPT,
    DIFFICULTY_DESCRIPTIONS,
    DOMAIN_CONTEXT,
)
from app.schemas.question_schema import DomainEnum, DifficultyEnum


class TestQuestionPromptBuilder:
    """Tests for the QuestionPromptBuilder class."""

    def setup_method(self):
        self.builder = QuestionPromptBuilder()

    # ── System Prompt ────────────────────────────────────────────

    def test_system_prompt_not_empty(self):
        prompt = self.builder.get_system_prompt()
        assert prompt and len(prompt) > 0

    def test_system_prompt_contains_key_instructions(self):
        prompt = self.builder.get_system_prompt()
        assert "ONE question" in prompt
        assert "ONLY" in prompt

    # ── Prompt Building ──────────────────────────────────────────

    def test_build_prompt_contains_domain(self):
        prompt = self.builder.build_prompt(DomainEnum.JAVA, DifficultyEnum.MEDIUM)
        assert "Java" in prompt

    def test_build_prompt_contains_difficulty(self):
        prompt = self.builder.build_prompt(DomainEnum.PYTHON, DifficultyEnum.HARD)
        assert "Hard" in prompt

    def test_build_prompt_easy_level(self):
        prompt = self.builder.build_prompt(DomainEnum.JAVA, DifficultyEnum.EASY)
        assert "basic" in prompt.lower() or "Easy" in prompt

    def test_build_prompt_hard_level(self):
        prompt = self.builder.build_prompt(DomainEnum.JAVA, DifficultyEnum.HARD)
        assert "advanced" in prompt.lower() or "Hard" in prompt

    def test_build_prompt_returns_string(self):
        prompt = self.builder.build_prompt(DomainEnum.REACT, DifficultyEnum.MEDIUM)
        assert isinstance(prompt, str)
        assert len(prompt) > 50  # Should be a substantial prompt

    # ── All Domains Covered ──────────────────────────────────────

    def test_all_domains_have_context(self):
        """Ensure every DomainEnum member has a context entry."""
        for domain in DomainEnum:
            assert domain in DOMAIN_CONTEXT, f"Missing context for {domain.value}"

    def test_all_difficulties_have_description(self):
        """Ensure every DifficultyEnum member has a description."""
        for difficulty in DifficultyEnum:
            assert difficulty in DIFFICULTY_DESCRIPTIONS, f"Missing description for {difficulty.value}"

    # ── Prompt Variation ─────────────────────────────────────────

    def test_different_domains_produce_different_prompts(self):
        prompt_java = self.builder.build_prompt(DomainEnum.JAVA, DifficultyEnum.MEDIUM)
        prompt_python = self.builder.build_prompt(DomainEnum.PYTHON, DifficultyEnum.MEDIUM)
        assert prompt_java != prompt_python

    def test_different_difficulties_produce_different_prompts(self):
        prompt_easy = self.builder.build_prompt(DomainEnum.JAVA, DifficultyEnum.EASY)
        prompt_hard = self.builder.build_prompt(DomainEnum.JAVA, DifficultyEnum.HARD)
        assert prompt_easy != prompt_hard

    # ── All Domain × Difficulty Combinations ─────────────────────

    @pytest.mark.parametrize("domain", list(DomainEnum))
    @pytest.mark.parametrize("difficulty", list(DifficultyEnum))
    def test_all_combinations_produce_valid_prompt(self, domain, difficulty):
        """Ensure every domain × difficulty combination produces a non-empty prompt."""
        prompt = self.builder.build_prompt(domain, difficulty)
        assert isinstance(prompt, str)
        assert len(prompt) > 0
        assert domain.value in prompt
        assert difficulty.value in prompt
