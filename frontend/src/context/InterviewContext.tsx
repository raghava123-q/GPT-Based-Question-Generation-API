/**
 * Interview Context — React Context + useReducer for state management.
 * 
 * Decision: Context over Redux because the state shape is simple
 * and there are no middleware requirements (API calls live in the hook).
 */

import { createContext, useContext, useReducer, type ReactNode } from 'react';
import type { InterviewState, InterviewAction } from '../types/question';

const initialState: InterviewState = {
  domain: '',
  difficulty: 'Medium',
  currentQuestion: null,
  questionCount: 0,
  history: [],
  isLoading: false,
  error: null,
};

function interviewReducer(state: InterviewState, action: InterviewAction): InterviewState {
  switch (action.type) {
    case 'SET_DOMAIN':
      return { ...state, domain: action.payload, error: null };
    case 'SET_DIFFICULTY':
      return { ...state, difficulty: action.payload, error: null };
    case 'SET_LOADING':
      return { ...state, isLoading: action.payload, error: action.payload ? null : state.error };
    case 'SET_ERROR':
      return { ...state, error: action.payload, isLoading: false };
    case 'ADD_QUESTION':
      return {
        ...state,
        currentQuestion: action.payload,
        questionCount: action.payload.id,
        history: [...state.history, action.payload],
        isLoading: false,
        error: null,
      };
    case 'RESET_SESSION':
      return { ...initialState };
    default:
      return state;
  }
}

interface InterviewContextType {
  state: InterviewState;
  dispatch: React.Dispatch<InterviewAction>;
}

const InterviewContext = createContext<InterviewContextType | undefined>(undefined);

export function InterviewProvider({ children }: { children: ReactNode }) {
  const [state, dispatch] = useReducer(interviewReducer, initialState);

  return (
    <InterviewContext.Provider value={{ state, dispatch }}>
      {children}
    </InterviewContext.Provider>
  );
}

export function useInterview() {
  const context = useContext(InterviewContext);
  if (!context) {
    throw new Error('useInterview must be used within an InterviewProvider');
  }
  return context;
}
