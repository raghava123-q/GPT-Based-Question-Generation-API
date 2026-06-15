import { useQuestionGenerator } from '../hooks/useQuestionGenerator';
import DomainSelector from '../components/DomainSelector';
import DifficultySelector from '../components/DifficultySelector';
import QuestionCard from '../components/QuestionCard';
import QuestionHistory from '../components/QuestionHistory';
import LoadingSpinner from '../components/LoadingSpinner';
import ErrorMessage from '../components/ErrorMessage';
import ThemeToggle from '../components/ThemeToggle';

export default function InterviewPage() {
  const {
    domain, difficulty, currentQuestion, questionCount,
    history, isLoading, error,
    generate, reset, setDomain, setDifficulty,
  } = useQuestionGenerator();

  const hasStarted = questionCount > 0;

  return (
    <div className="interview-layout">
      {/* ── Sidebar ── */}
      <aside className="sidebar">
        <QuestionHistory
          history={history}
          currentId={currentQuestion?.id ?? null}
        />
      </aside>

      {/* ── Main Content ── */}
      <main className="main-content">
        {/* Header */}
        <header className="app-header">
          <div className="header-left">
            <h1 className="app-title">
              <span className="title-icon">🎯</span>
              AI Interview Questions
            </h1>
            <p className="app-subtitle">Generate technical interview questions powered by AI</p>
          </div>
          <div className="header-right">
            {hasStarted && (
              <button className="btn btn-ghost" onClick={reset} aria-label="Reset session">
                🔄 New Session
              </button>
            )}
            <ThemeToggle />
          </div>
        </header>

        {/* Controls */}
        <section className="controls-panel glass-panel">
          <div className="controls-grid">
            <DomainSelector
              value={domain}
              onChange={setDomain}
              disabled={isLoading}
            />
            <DifficultySelector
              value={difficulty}
              onChange={setDifficulty}
              disabled={isLoading}
            />
          </div>
          <div className="controls-actions">
            <button
              className="btn btn-primary btn-generate"
              onClick={generate}
              disabled={isLoading || !domain}
              aria-label={hasStarted ? 'Generate next question' : 'Generate question'}
            >
              {isLoading ? (
                <>⏳ Generating...</>
              ) : hasStarted ? (
                <>➡️ Next Question</>
              ) : (
                <>🚀 Generate Question</>
              )}
            </button>
            {hasStarted && (
              <span className="question-counter">
                {questionCount} question{questionCount !== 1 ? 's' : ''} generated
              </span>
            )}
          </div>
        </section>

        {/* Error */}
        {error && (
          <ErrorMessage
            message={error}
            onDismiss={() => setDomain(domain)} /* triggers error clear */
          />
        )}

        {/* Loading */}
        {isLoading && <LoadingSpinner />}

        {/* Question Display */}
        {!isLoading && currentQuestion && (
          <section className="question-section">
            <QuestionCard question={currentQuestion} />
          </section>
        )}

        {/* Empty State */}
        {!isLoading && !currentQuestion && !error && (
          <section className="empty-state glass-panel">
            <div className="empty-icon">💡</div>
            <h2 className="empty-title">Ready to Practice?</h2>
            <p className="empty-text">
              Select a technical domain and difficulty level, then click
              "Generate Question" to start your interview practice session.
            </p>
            <div className="empty-domains">
              {['Java', 'Python', 'React', 'System Design'].map((d) => (
                <button
                  key={d}
                  className="quick-domain-btn"
                  onClick={() => { setDomain(d); }}
                >
                  {d}
                </button>
              ))}
            </div>
          </section>
        )}
      </main>
    </div>
  );
}
