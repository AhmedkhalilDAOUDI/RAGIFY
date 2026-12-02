export class ApiError extends Error {
  constructor(status, message, retryAfter = null) {
    super(message);
    this.name = 'ApiError';
    this.status = status;
    this.retryAfter = retryAfter;
  }
}

export function mapApiError(status, detail, retryAfter = null) {
  const fallback = {
    401: 'Your session has expired. Please sign in again.',
    403: 'This action is not allowed.',
    409: 'This mode is unavailable. Try Hybrid + reranking.',
    413: 'The file exceeds the server size limit.',
    429: 'Too many requests. Please wait and try again.',
  };
  const message = status >= 500 ? 'The service is temporarily unavailable.'
    : (typeof detail === 'string' && detail.trim()) || fallback[status] || 'The request could not be completed.';
  return new ApiError(status, message, retryAfter);
}

export async function errorFromResponse(response) {
  const payload = await response.json().catch(() => ({}));
  return mapApiError(response.status, payload.detail, response.headers.get('Retry-After'));
}

export async function apiRequest(path, { token, method = 'GET', body, fetchImpl = fetch, raw = false } = {}) {
  if (!path.startsWith('/api/')) throw new TypeError('API paths must be same-origin /api/ URLs.');
  const headers = { Accept: raw ? 'text/event-stream' : 'application/json' };
  if (token) headers.Authorization = `Bearer ${token}`;
  if (body !== undefined && !(body instanceof FormData)) headers['Content-Type'] = 'application/json';
  const response = await fetchImpl(path, {
    method,
    headers,
    body: body === undefined ? undefined : body instanceof FormData ? body : JSON.stringify(body),
    cache: 'no-store',
  });
  if (!response.ok) {
    throw await errorFromResponse(response);
  }
  return raw ? response : response.json();
}
