/**
 * useQuestionGenerator — Custom hook encapsulating the question generation flow.
 * 
 * Handles: API calls, loading state, error state, and history tracking.
 */

import { useCallback } from 'react';
import { useInterview } from '../context/InterviewContext';
import { generateQuestion } from '../services/questionApi';
import { resetUsedQuestions } from '../services/fallbackQuestions';
import type { HistoryItem } from '../types/question';

export function useQuestionGenerator() {
  const { state, dispatch } = useInterview();

  const generate = useCallback(async () => {
    if (!state.domain) {
      dispatch({ type: 'SET_ERROR', payload: 'Please select a domain first.' });
      return;
    }
    if (!state.difficulty) {
      dispatch({ type: 'SET_ERROR', payload: 'Please select a difficulty level.' });
      return;
    }

    dispatch({ type: 'SET_LOADING', payload: true });

    try {
      const response = await generateQuestion({
        domain: state.domain,
        difficulty: state.difficulty,
      });

      if (!response.success) {
        dispatch({ type: 'SET_ERROR', payload: 'Failed to generate question. Please try again.' });
        return;
      }

      const historyItem: HistoryItem = {
        id: state.questionCount + 1,
        question: response.question,
        domain: response.domain,
        difficulty: response.difficulty,
        source: response.source,
        timestamp: response.generated_at,
      };

      dispatch({ type: 'ADD_QUESTION', payload: historyItem });
    } catch {
      dispatch({ type: 'SET_ERROR', payload: 'An unexpected error occurred. Please try again.' });
    }
  }, [state.domain, state.difficulty, state.questionCount, dispatch]);

  const reset = useCallback(() => {
    resetUsedQuestions();
    dispatch({ type: 'RESET_SESSION' });
  }, [dispatch]);

  return {
    ...state,
    generate,
    reset,
    setDomain: (domain: string) => dispatch({ type: 'SET_DOMAIN', payload: domain }),
    setDifficulty: (difficulty: string) => dispatch({ type: 'SET_DIFFICULTY', payload: difficulty }),
  };
}
