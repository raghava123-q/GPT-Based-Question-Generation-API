"""
Question Generator Service Layer
=================================
Orchestrates the question generation pipeline:
  PromptBuilder → GeminiProvider → Response Parsing → Fallback

Includes retry logic, timeout handling, and curated fallback questions.
"""

import asyncio
import random
from datetime import datetime, timezone

import google.generativeai as genai

from app.core.config import get_settings
from app.core.exceptions import (
    AIServiceError,
    AITimeoutError,
    EmptyResponseError,
)
from app.core.logging import get_logger
from app.data import FALLBACK_QUESTIONS
from app.prompts.question_prompt_builder import QuestionPromptBuilder
from app.schemas.question_schema import (
    DomainEnum,
    DifficultyEnum,
    QuestionResponse,
)

logger = get_logger(__name__)




# ══════════════════════════════════════════════════════════════════
# Gemini Question Provider
# ══════════════════════════════════════════════════════════════════

class GeminiQuestionProvider:
    """
    Handles communication with the Google Gemini API.
    
    Features:
    - Async question generation with timeout
    - Exponential backoff retry strategy
    - Response parsing and validation
    - Graceful error handling
    """

    def __init__(self):
        self.settings = get_settings()
        self._model = None

        if self.settings.is_gemini_configured:
            genai.configure(api_key=self.settings.GEMINI_API_KEY)
            self._model = genai.GenerativeModel(
                model_name=self.settings.GEMINI_MODEL,
                system_instruction=QuestionPromptBuilder.get_system_prompt(),
            )
            logger.info("Gemini provider initialized with model: %s", self.settings.GEMINI_MODEL)
        else:
            logger.warning(
                "Gemini API key not configured. Running in fallback-only mode."
            )

    @property
    def is_available(self) -> bool:
        """Check if the Gemini provider is properly configured."""
        return self._model is not None

    async def generate_question(self, domain: DomainEnum, difficulty: DifficultyEnum) -> str:
        """
        Generate a question using the Gemini API with retry logic.
        
        Args:
            domain: Technical domain for the question
            difficulty: Difficulty level
        
        Returns:
            Generated question string
        
        Raises:
            AITimeoutError: If all retry attempts time out
            AIServiceError: If the API returns an error
            EmptyResponseError: If the API returns empty content
        """
        if not self.is_available:
            raise AIServiceError("Gemini provider is not configured.")

        prompt = QuestionPromptBuilder.build_prompt(domain, difficulty)
        last_exception: Exception | None = None

        for attempt in range(1, self.settings.MAX_RETRIES + 1):
            try:
                logger.info(
                    "Gemini API call attempt %d/%d for domain=%s, difficulty=%s",
                    attempt, self.settings.MAX_RETRIES, domain.value, difficulty.value
                )

                # Run the synchronous Gemini SDK call in a thread pool
                # with an asyncio timeout wrapper
                response = await asyncio.wait_for(
                    asyncio.to_thread(self._call_gemini, prompt),
                    timeout=self.settings.API_TIMEOUT_SECONDS,
                )

                # Parse and validate the response
                question = self._parse_response(response)
                if not question:
                    raise EmptyResponseError()

                logger.info("Successfully generated question on attempt %d", attempt)
                return question

            except asyncio.TimeoutError:
                last_exception = AITimeoutError()
                logger.warning("Gemini API timed out on attempt %d/%d", attempt, self.settings.MAX_RETRIES)

            except EmptyResponseError as e:
                last_exception = e
                logger.warning("Empty response on attempt %d/%d", attempt, self.settings.MAX_RETRIES)

            except Exception as e:
                last_exception = AIServiceError(f"Gemini API error: {str(e)}")
                logger.error("Gemini API error on attempt %d/%d: %s", attempt, self.settings.MAX_RETRIES, str(e))

            # Exponential backoff before next retry
            if attempt < self.settings.MAX_RETRIES:
                delay = self.settings.RETRY_BASE_DELAY * (2 ** (attempt - 1))
                logger.info("Retrying in %.1f seconds...", delay)
                await asyncio.sleep(delay)

        # All retries exhausted
        logger.error("All %d retry attempts exhausted for Gemini API.", self.settings.MAX_RETRIES)
        raise last_exception or AIServiceError("All retry attempts failed.")

    def _call_gemini(self, prompt: str):
        """
        Synchronous Gemini API call (run in thread pool by caller).
        
        Args:
            prompt: The formatted prompt string
        
        Returns:
            Gemini API response object
        """
        return self._model.generate_content(prompt)

    @staticmethod
    def _parse_response(response) -> str:
        """
        Parse and clean the Gemini API response.
        
        Args:
            response: Raw Gemini API response
        
        Returns:
            Cleaned question text string
        """
        try:
            if response and response.text:
                # Clean the response: strip whitespace, remove quotes
                question = response.text.strip()
                question = question.strip('"').strip("'")

                # Remove any numbering prefix (e.g., "1. " or "Q: ")
                if question and question[0].isdigit() and ". " in question[:4]:
                    question = question.split(". ", 1)[1]
                if question.upper().startswith("Q:"):
                    question = question[2:].strip()

                return question
        except (AttributeError, IndexError, ValueError):
            pass

        return ""


# ══════════════════════════════════════════════════════════════════
# Question Generator Service (Orchestrator)
# ══════════════════════════════════════════════════════════════════

class QuestionGeneratorService:
    """
    Main service orchestrating the question generation pipeline.
    
    Flow:
    1. Build prompt using PromptBuilder
    2. Call GeminiProvider for AI-generated question
    3. On failure → fall back to curated template questions
    4. Return structured QuestionResponse
    """

    def __init__(self):
        self.provider = GeminiQuestionProvider()
        self.prompt_builder = QuestionPromptBuilder()
        logger.info(
            "QuestionGeneratorService initialized. Gemini available: %s",
            self.provider.is_available
        )

    async def generate_question(
        self,
        domain: DomainEnum,
        difficulty: DifficultyEnum
    ) -> QuestionResponse:
        """
        Generate an interview question for the given domain and difficulty.
        
        Attempts AI generation first, falls back to templates on failure.
        
        Args:
            domain: Validated domain enum
            difficulty: Validated difficulty enum
        
        Returns:
            QuestionResponse with the generated question and source indicator
        """
        question_text: str | None = None
        source = "fallback"

        # Attempt 1: AI-generated question via Gemini
        if self.provider.is_available:
            try:
                question_text = await self.provider.generate_question(domain, difficulty)
                source = "gemini"
                logger.info("AI-generated question for %s/%s", domain.value, difficulty.value)
            except Exception as e:
                logger.warning(
                    "AI generation failed for %s/%s, falling back to templates. Error: %s",
                    domain.value, difficulty.value, str(e)
                )

        # Attempt 2: Fallback to curated template questions
        if not question_text:
            question_text = self._get_fallback_question(domain, difficulty)
            source = "fallback"
            logger.info(
                "Using fallback question for %s/%s",
                domain.value, difficulty.value
            )

        return QuestionResponse(
            success=True,
            question=question_text,
            domain=domain.value,
            difficulty=difficulty.value,
            source=source,
            generated_at=datetime.now(timezone.utc),
        )

    @staticmethod
    def _get_fallback_question(domain: DomainEnum, difficulty: DifficultyEnum) -> str:
        """
        Get a random curated question from the fallback templates.
        
        Args:
            domain: The domain to get a question for
            difficulty: The difficulty level
        
        Returns:
            A curated question string
        """
        domain_questions = FALLBACK_QUESTIONS.get(domain.value, {})
        difficulty_questions = domain_questions.get(difficulty.value, [])

        if difficulty_questions:
            return random.choice(difficulty_questions)

        # Ultimate fallback if no template exists
        return (
            f"Explain a key concept in {domain.value} that a "
            f"{difficulty.value.lower()}-level candidate should know."
        )

    @staticmethod
    def get_all_fallback_questions(domain: DomainEnum, difficulty: DifficultyEnum) -> list[str]:
        """
        Get all fallback questions for a domain+difficulty.
        
        Used by the GET /fallback endpoint.
        """
        domain_questions = FALLBACK_QUESTIONS.get(domain.value, {})
        return domain_questions.get(difficulty.value, [])
