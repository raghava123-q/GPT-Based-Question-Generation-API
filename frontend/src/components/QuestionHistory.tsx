import type { HistoryItem } from '../types/question';

interface Props {
  history: HistoryItem[];
  currentId: number | null;
}

export default function QuestionHistory({ history, currentId }: Props) {
  if (history.length === 0) {
    return (
      <div className="history-panel">
        <h3 className="history-title">Question History</h3>
        <p className="history-empty">No questions generated yet. Select a domain and click "Generate Question" to start.</p>
      </div>
    );
  }

  return (
    <div className="history-panel">
      <h3 className="history-title">
        Question History
        <span className="history-count">{history.length}</span>
      </h3>
      <ul className="history-list">
        {[...history].reverse().map((item) => (
          <li
            key={item.id}
            className={`history-item ${item.id === currentId ? 'active' : ''}`}
          >
            <div className="history-item-header">
              <span className="history-item-number">Q#{item.id}</span>
              <span className={`history-item-difficulty difficulty-${item.difficulty.toLowerCase()}`}>
                {item.difficulty}
              </span>
            </div>
            <p className="history-item-text">{item.question}</p>
            <span className="history-item-domain">{item.domain}</span>
          </li>
        ))}
      </ul>
    </div>
  );
}
