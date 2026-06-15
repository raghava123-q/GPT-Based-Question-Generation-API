/**
 * TypeScript interfaces for the Question Generation Platform.
 */

export interface QuestionRequest {
  domain: string;
  difficulty: string;
}

export interface QuestionResponse {
  success: boolean;
  question: string;
  domain: string;
  difficulty: string;
  source: 'gemini' | 'fallback';
  generated_at: string;
}

export interface ErrorResponse {
  success: false;
  error: string;
  error_code: string;
}

export interface DomainsResponse {
  domains: string[];
  difficulties: string[];
}

export interface FallbackResponse {
  success: boolean;
  domain: string;
  difficulty: string;
  questions: string[];
  count: number;
}

/** A question in the session history */
export interface HistoryItem {
  id: number;
  question: string;
  domain: string;
  difficulty: string;
  source: 'gemini' | 'fallback' | 'client-fallback';
  timestamp: string;
}

/** Interview session state */
export interface InterviewState {
  domain: string;
  difficulty: string;
  currentQuestion: HistoryItem | null;
  questionCount: number;
  history: HistoryItem[];
  isLoading: boolean;
  error: string | null;
}

export type InterviewAction =
  | { type: 'SET_DOMAIN'; payload: string }
  | { type: 'SET_DIFFICULTY'; payload: string }
  | { type: 'SET_LOADING'; payload: boolean }
  | { type: 'SET_ERROR'; payload: string | null }
  | { type: 'ADD_QUESTION'; payload: HistoryItem }
  | { type: 'RESET_SESSION' };

export const DOMAINS = [
  'Java', 'Python', 'JavaScript', 'React', 'Node.js',
  'Spring Boot', 'Database', 'SQL', 'Machine Learning',
  'Deep Learning', 'DevOps', 'System Design',
  'Operating Systems', 'Computer Networks',
  'Data Structures', 'Algorithms',
] as const;

export const DIFFICULTIES = ['Easy', 'Medium', 'Hard'] as const;
