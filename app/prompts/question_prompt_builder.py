"""
Prompt Engineering Layer
========================
Builds structured prompts for the Gemini LLM to generate
high-quality interview questions across domains and difficulty levels.
"""

from app.schemas.question_schema import DomainEnum, DifficultyEnum


# ── System Prompt ────────────────────────────────────────────────

SYSTEM_PROMPT = """You are an expert technical interviewer with 15+ years of experience 
conducting interviews at top tech companies (Google, Amazon, Microsoft, Meta).

Your task is to generate a single, clear, and precise interview question.

Rules:
1. Generate ONLY ONE question — no numbering, no lists, no explanations.
2. The question must be appropriate for the specified domain and difficulty level.
3. Do NOT include the answer, hints, or follow-up questions.
4. The question should be open-ended enough for a verbal interview.
5. Respond with ONLY the question text — nothing else."""


# ── Difficulty Descriptions ──────────────────────────────────────

DIFFICULTY_DESCRIPTIONS: dict[DifficultyEnum, str] = {
    DifficultyEnum.EASY: (
        "Generate a basic conceptual question suitable for a junior developer "
        "or someone new to the field. Focus on fundamental concepts, definitions, "
        "and simple use cases."
    ),
    DifficultyEnum.MEDIUM: (
        "Generate an intermediate-level question that requires deeper understanding "
        "and practical experience. Focus on internal workings, trade-offs, "
        "comparisons, and real-world scenarios."
    ),
    DifficultyEnum.HARD: (
        "Generate an advanced question requiring expert-level knowledge and "
        "system design thinking. Focus on architecture decisions, edge cases, "
        "performance optimization, and complex problem-solving."
    ),
}


# ── Domain Context ───────────────────────────────────────────────

DOMAIN_CONTEXT: dict[DomainEnum, str] = {
    DomainEnum.JAVA: (
        "Java programming language — including JVM internals, OOP, concurrency, "
        "collections, streams, memory management, and design patterns."
    ),
    DomainEnum.PYTHON: (
        "Python programming language — including data structures, decorators, "
        "generators, async/await, memory management, and Pythonic patterns."
    ),
    DomainEnum.JAVASCRIPT: (
        "JavaScript language — including closures, prototypes, event loop, "
        "promises, async/await, ES6+ features, and browser APIs."
    ),
    DomainEnum.REACT: (
        "React.js library — including component lifecycle, hooks, state management, "
        "virtual DOM, performance optimization, and modern React patterns."
    ),
    DomainEnum.NODEJS: (
        "Node.js runtime — including event loop, streams, clustering, "
        "middleware patterns, package management, and server-side JavaScript."
    ),
    DomainEnum.SPRING_BOOT: (
        "Spring Boot framework — including dependency injection, auto-configuration, "
        "Spring MVC, Spring Security, JPA, and microservices architecture."
    ),
    DomainEnum.DATABASE: (
        "Database systems — including RDBMS vs NoSQL, indexing, transactions, "
        "ACID properties, normalization, sharding, and replication."
    ),
    DomainEnum.SQL: (
        "SQL query language — including joins, subqueries, window functions, "
        "query optimization, stored procedures, and database design."
    ),
    DomainEnum.MACHINE_LEARNING: (
        "Machine Learning — including supervised/unsupervised learning, model evaluation, "
        "feature engineering, regularization, ensemble methods, and ML pipelines."
    ),
    DomainEnum.DEEP_LEARNING: (
        "Deep Learning — including neural network architectures (CNN, RNN, Transformer), "
        "backpropagation, transfer learning, and training optimization."
    ),
    DomainEnum.DEVOPS: (
        "DevOps practices — including CI/CD pipelines, containerization (Docker), "
        "orchestration (Kubernetes), infrastructure as code, and monitoring."
    ),
    DomainEnum.SYSTEM_DESIGN: (
        "System Design — including distributed systems, scalability, load balancing, "
        "caching, message queues, microservices, and high availability."
    ),
    DomainEnum.OPERATING_SYSTEMS: (
        "Operating Systems — including process management, memory management, "
        "file systems, scheduling algorithms, and concurrency primitives."
    ),
    DomainEnum.COMPUTER_NETWORKS: (
        "Computer Networks — including TCP/IP, HTTP/HTTPS, DNS, routing, "
        "network security, and protocol design."
    ),
    DomainEnum.DATA_STRUCTURES: (
        "Data Structures — including arrays, linked lists, trees, graphs, "
        "hash tables, heaps, tries, and their time/space complexities."
    ),
    DomainEnum.ALGORITHMS: (
        "Algorithms — including sorting, searching, dynamic programming, "
        "graph algorithms, greedy algorithms, and complexity analysis."
    ),
}


# ── Prompt Builder ───────────────────────────────────────────────

class QuestionPromptBuilder:
    """
    Builds structured prompts for the Gemini LLM.
    
    Combines system-level instructions with domain-specific context
    and difficulty-calibrated generation instructions.
    """

    @staticmethod
    def build_prompt(domain: DomainEnum, difficulty: DifficultyEnum) -> str:
        """
        Build a complete prompt for question generation.
        
        Args:
            domain: The technical domain for the question
            difficulty: The desired difficulty level
        
        Returns:
            Formatted prompt string ready for LLM consumption
        """
        domain_context = DOMAIN_CONTEXT.get(
            domain,
            f"{domain.value} — general technical concepts and practical knowledge."
        )
        difficulty_instruction = DIFFICULTY_DESCRIPTIONS.get(
            difficulty,
            DIFFICULTY_DESCRIPTIONS[DifficultyEnum.MEDIUM]
        )

        prompt = (
            f"Domain: {domain.value}\n"
            f"Domain Context: {domain_context}\n\n"
            f"Difficulty Level: {difficulty.value}\n"
            f"Difficulty Instruction: {difficulty_instruction}\n\n"
            f"Generate exactly ONE interview question for the above domain "
            f"at the specified difficulty level. "
            f"Return ONLY the question text with no additional formatting."
        )

        return prompt

    @staticmethod
    def get_system_prompt() -> str:
        """Return the system-level prompt for the LLM."""
        return SYSTEM_PROMPT
