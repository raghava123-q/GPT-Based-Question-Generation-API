import { DOMAINS } from '../types/question';

interface Props {
  value: string;
  onChange: (domain: string) => void;
  disabled?: boolean;
}

const DOMAIN_ICONS: Record<string, string> = {
  Java: '☕', Python: '🐍', JavaScript: '⚡', React: '⚛️',
  'Node.js': '🟢', 'Spring Boot': '🌱', Database: '🗄️', SQL: '📊',
  'Machine Learning': '🤖', 'Deep Learning': '🧠', DevOps: '🔧',
  'System Design': '🏗️', 'Operating Systems': '💻', 'Computer Networks': '🌐',
  'Data Structures': '📐', Algorithms: '🧮',
};

export default function DomainSelector({ value, onChange, disabled }: Props) {
  return (
    <div className="selector-group">
      <label htmlFor="domain-select" className="selector-label">
        Domain
      </label>
      <div className="select-wrapper">
        <select
          id="domain-select"
          value={value}
          onChange={(e) => onChange(e.target.value)}
          disabled={disabled}
          className="select-input"
          aria-label="Select interview domain"
        >
          <option value="">Choose a domain...</option>
          {DOMAINS.map((domain) => (
            <option key={domain} value={domain}>
              {DOMAIN_ICONS[domain] || '📝'} {domain}
            </option>
          ))}
        </select>
        <span className="select-chevron">▾</span>
      </div>
    </div>
  );
}
