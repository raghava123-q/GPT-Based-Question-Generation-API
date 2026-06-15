import { DIFFICULTIES } from '../types/question';

interface Props {
  value: string;
  onChange: (difficulty: string) => void;
  disabled?: boolean;
}

const DIFFICULTY_COLORS: Record<string, string> = {
  Easy: 'var(--color-easy)',
  Medium: 'var(--color-medium)',
  Hard: 'var(--color-hard)',
};

export default function DifficultySelector({ value, onChange, disabled }: Props) {
  return (
    <div className="selector-group">
      <label className="selector-label">Difficulty</label>
      <div className="difficulty-buttons">
        {DIFFICULTIES.map((diff) => (
          <button
            key={diff}
            type="button"
            className={`difficulty-btn ${value === diff ? 'active' : ''}`}
            onClick={() => onChange(diff)}
            disabled={disabled}
            style={{
              '--btn-color': DIFFICULTY_COLORS[diff],
            } as React.CSSProperties}
            aria-pressed={value === diff}
            aria-label={`${diff} difficulty`}
          >
            {diff}
          </button>
        ))}
      </div>
    </div>
  );
}
