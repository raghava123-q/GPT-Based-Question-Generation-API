/**
 * API Service — HTTP client for the Question Generation API.
 * Falls back to client-side question bank on network failure.
 */

import type { QuestionRequest, QuestionResponse, DomainsResponse } from '../types/question';
import { getClientFallbackQuestion } from './fallbackQuestions';

const API_BASE = '/api/v1/questions';
const TIMEOUT_MS = 15000;

/**
 * Generate a question via the backend API.
 * On any failure, returns a client-side fallback question.
 */
export async function generateQuestion(req: QuestionRequest): Promise<QuestionResponse> {
  try {
    const controller = new AbortController();
    const timeoutId = setTimeout(() => controller.abort(), TIMEOUT_MS);

    const response = await fetch(`${API_BASE}/generate`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(req),
      signal: controller.signal,
    });

    clearTimeout(timeoutId);

    if (!response.ok) {
      const errorData = await response.json().catch(() => ({}));
      throw new Error(errorData.error || `Server error: ${response.status}`);
    }

    return await response.json();
  } catch (error) {
    // Network failure, timeout, or server error → client-side fallback
    console.warn('API call failed, using client fallback:', error);
    return getClientFallbackQuestion(req.domain, req.difficulty);
  }
}

/**
 * Fetch the list of supported domains and difficulties.
 */
export async function fetchDomains(): Promise<DomainsResponse | null> {
  try {
    const response = await fetch(`${API_BASE}/domains`);
    if (response.ok) {
      return await response.json();
    }
  } catch {
    console.warn('Failed to fetch domains from API');
  }
  return null;
}
