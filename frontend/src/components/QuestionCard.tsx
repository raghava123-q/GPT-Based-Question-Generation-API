import type { HistoryItem } from '../types/question';
import QuestionSourceBadge from './QuestionSourceBadge';

interface Props {
  question: HistoryItem;
}

export default function QuestionCard({ question }: Props) {
  return (
    <div className="question-card fade-in">
      <div className="question-header">
        <span className="question-number">Question #{question.id}</span>
        <QuestionSourceBadge source={question.source} />
      </div>

      <p className="question-text">{question.question}</p>

      <div className="question-meta">
        <span className="meta-tag domain-tag">{question.domain}</span>
        <span className={`meta-tag difficulty-tag difficulty-${question.difficulty.toLowerCase()}`}>
          {question.difficulty}
        </span>
      </div>
    </div>
  );
}
